"""
converter_core.py - Modul inti konversi data SQLite -> format EBAS NASA-Ames
=============================================================================
Membaca data langsung dari database SQLite (gawdata_full.db) dan menghasilkan
berkas NASA-Ames 1001 (.nas) siap upload ke WDCA.

Tabel database yang didukung:
  - tblpm10  : PM10 (resolusi 1 jam)
  - tblpm25  : PM2.5 (resolusi 1 jam)
  - tblo3_iq : Ozon (resolusi 1 menit, diagregasi ke 1 jam)

Struktur output mengikuti template resmi WDCA:
  - Template_PM.nas   (untuk PM10 dan PM2.5)
  - Template_Ozone.nas (untuk Ozon)
"""

import sqlite3
import math
from datetime import datetime, timedelta


# =============================================================================
# KONFIGURASI METADATA STASIUN
# =============================================================================
STATION = {
    "station_code": "ID1013R",
    "platform_code": "ID1013S",
    "lab_code": "ID01L",
    "oname": "Asnia, Mareta; Rinaldi, Rinaldi",
    "org": (
        "ID01L, Badan Meteorologi Klimatologi dan Geofisika, BMKG, "
        "Stasiun Pemantau Atmosfer Global Bukit Kototabang, "
        "Jl Raya Bukittinggi-Medan Km 17 Palupuh, PO BOX 11, "
        "26100, Bukittinggi, Indonesia"
    ),
    "sname": "Mahdi, Reza",
    "originator": (
        "Mahdi, Reza, reza_elka@yahoo.com, "
        "Badan Meteorologi Klimatologi dan Geofisika, BMKG, "
        "Stasiun Pemantau Atmosfer Global Bukit Kototabang, "
        "Jl Raya Bukittinggi-Medan Km 17 Palupuh, PO BOX 11, "
        "26100, Bukittinggi, Indonesia"
    ),
    "submitter": (
        "Mahdi, Reza, reza_elka@yahoo.com, "
        "Badan Meteorologi Klimatologi dan Geofisika, BMKG, "
        "Stasiun Pemantau Atmosfer Global Bukit Kototabang, "
        "Jl Raya Bukittinggi-Medan Km 17 Palupuh, PO BOX 11, "
        "26100, Bukittinggi, Indonesia"
    ),
    "instrument_serial": "70810508",
    "station_wdca_id": "GAWAID__BKT",
    "station_gaw_name": "Bukit Kototabang",
    "station_gaw_id": "BKT",
    "station_state": "West Sumatera",
    "latitude": "-0.20194",
    "longitude": "100.3181",
    "altitude": "864.0m",
}


# =============================================================================
# KONFIGURASI PER PARAMETER
# =============================================================================
PARAM_CONFIG = {
    "pm10": {
        "label": "PM10",
        "table": "tblpm10",
        "value_col": "PM10",
        "flag_col": "PM10flag",
        "alarm_col": "Alarms",
        "component": "pm10_mass",
        "unit": "ug/m3",
        "matrix": "pm10",
        "inst_type": "beta_gauge_particulate_sampler",
        "inst_mfr": "MetOne",
        "inst_model": "BAM1020",
        "method_ref": "ID01L_pm10_lvs",
        "method_ref_2": "ID01L_BGPS_lvs",  # PM10 punya dual method
        "inlet_type": "Cyclone",
        "inlet_desc": "PM10 at ambient humidity inlet,deliverd with sampler,flow 16.7lpm",
        "humidity_control": "Other (see metadata)",
        "humidity_control_desc": "filter kept at ambient conditions together with sampling head.",
        "value_missing_code": "9999",
        "needs_aggregation": False,
        "zero_neg_code": "Zero/negative possible",
    },
    "pm25": {
        "label": "PM2.5",
        "table": "tblpm25",
        "value_col": "PM25",
        "flag_col": "PM25flag",
        "alarm_col": "Alarms",
        "component": "pm25_mass",
        "unit": "ug/m3",
        "matrix": "pm25",
        "inst_type": "beta_gauge_particulate_sampler",
        "inst_mfr": "MetOne",
        "inst_model": "BAM1020",
        "method_ref": "ID01L_pm25_lvs",
        "method_ref_2": "ID01L_BGPS_lvs",  # PM2.5 juga dual method (sama seperti PM10)
        "inlet_type": "Cyclone",
        "inlet_desc": "PM2.5 at ambient humidity inlet,deliverd with sampler,flow 16.7lpm",
        "humidity_control": "Other (see metadata)",
        "humidity_control_desc": "filter kept at ambient conditions together with sampling head.",
        "value_missing_code": "9999",
        "needs_aggregation": False,
        "zero_neg_code": "Zero/negative possible",
    },
    "o3": {
        "label": "Ozon (O3)",
        "table": "tblo3_iq",
        "value_col": "O3",
        "flag_col": "O3flag",
        "alarm_col": "Alarms",
        "component": "ozone",
        "unit": "nmol/mol",
        "matrix": "air",
        "inst_type": "uv_abs",
        "inst_mfr": "Teledyne",
        "inst_model": "400A",
        "method_ref": "ID01L_uv_ab",
        "method_ref_2": None,  # Ozon hanya 1 method
        "inlet_type": "Hat or hood",
        "inlet_desc": "Ambient air inlet for ozone analyzer",
        "humidity_control": "None",
        "humidity_control_desc": "",
        "value_missing_code": "9999.9",
        "needs_aggregation": True,  # data per menit -> diagregasi ke per jam
        "zero_neg_code": "Zero/negative possible",
    },
}

# Flag EBAS standar
FLAG_VALID = "0.000"
FLAG_MISSING = "0.999"
FLAG_INVALID = "0.111"

# Kode alarm yang dikenali dari instrumen
KNOWN_ALARM_CODES = {
    "OK": "valid",
    "ALARM": "invalid_or_missing",
}


# =============================================================================
# FUNGSI UTILITAS
# =============================================================================
def to_float_or_none(v):
    """Konversi nilai ke float, kembalikan None jika tidak valid."""
    if v is None:
        return None
    if isinstance(v, str) and v.strip().lower() in ("", "none", "nan", "null"):
        return None
    try:
        f = float(v)
        if math.isnan(f):
            return None
        return f
    except (ValueError, TypeError):
        return None


def connect_db(db_path):
    """Buka koneksi read-only ke database SQLite."""
    return sqlite3.connect(f"file:{db_path}?mode=ro", uri=True)


def get_available_years(db_path):
    """Ambil daftar tahun yang tersedia di tiap tabel."""
    conn = connect_db(db_path)
    cur = conn.cursor()
    result = {}
    for key, cfg in PARAM_CONFIG.items():
        try:
            cur.execute(
                f'SELECT DISTINCT SUBSTR(dtm, 1, 4) as yr '
                f'FROM "{cfg["table"]}" ORDER BY yr'
            )
            result[key] = [r[0] for r in cur.fetchall() if r[0]]
        except Exception:
            result[key] = []
    conn.close()
    return result


# =============================================================================
# PENGAMBILAN DATA
# =============================================================================
def fetch_hourly_rows(conn, table, value_col, flag_col, alarm_col, start_date, end_date):
    """Ambil data per jam langsung (untuk PM10 / PM25).

    flag_col boleh None bila tabel tidak punya kolom flag khusus
    (mis. kolom meteorologi); alarm tetap diambil bila tersedia.
    """
    cur = conn.cursor()
    if flag_col:
        select_part = f'SELECT dtm, "{value_col}", "{flag_col}", "{alarm_col}" '
        select_part += f'FROM "{table}" '
    else:
        select_part = f'SELECT dtm, "{value_col}", "{alarm_col}" '
        select_part += f'FROM "{table}" '
    query = (
        select_part +
        'WHERE dtm >= ? AND dtm <= ? '
        'ORDER BY dtm'
    )
    cur.execute(query, [start_date, end_date + " 23:59:59"])
    rows = []
    for tup in cur.fetchall():
        if flag_col:
            dtm_str, value, flag_raw, alarm_raw = tup
        else:
            dtm_str, value, alarm_raw = tup
            flag_raw = None
        try:
            dt = datetime.strptime(dtm_str[:19], "%Y-%m-%d %H:%M:%S")
        except (ValueError, TypeError):
            continue
        rows.append({
            "datetime": dt,
            "value": to_float_or_none(value),
            "internal_flag": flag_raw,
            "alarm": alarm_raw,
        })
    return rows


def fetch_and_aggregate_hourly(conn, table, value_col, flag_col, alarm_col, start_date, end_date):
    """Ambil data per menit lalu rata-ratakan ke per jam (untuk Ozon).

    flag_col boleh None bila tabel tidak punya kolom flag khusus.
    """
    cur = conn.cursor()
    if flag_col:
        select_part = f'SELECT dtm, "{value_col}", "{flag_col}", "{alarm_col}" '
    else:
        select_part = f'SELECT dtm, "{value_col}", "{alarm_col}" '
    query = (
        select_part +
        f'FROM "{table}" '
        'WHERE dtm >= ? AND dtm <= ? '
        'ORDER BY dtm'
    )
    cur.execute(query, [start_date, end_date + " 23:59:59"])

    buckets = {}  # hour_start -> list of (value, alarm)
    for tup in cur.fetchall():
        if flag_col:
            dtm_str, value, flag_raw, alarm_raw = tup
        else:
            dtm_str, value, alarm_raw = tup
            flag_raw = None
        try:
            dt = datetime.strptime(dtm_str[:19], "%Y-%m-%d %H:%M:%S")
        except (ValueError, TypeError):
            continue
        hour_start = dt.replace(minute=0, second=0, microsecond=0)
        buckets.setdefault(hour_start, []).append((to_float_or_none(value), alarm_raw))

    rows = []
    for hour_start in sorted(buckets.keys()):
        entries = buckets[hour_start]
        valid_values = [v for v, a in entries if v is not None]
        if valid_values:
            mean_value = sum(valid_values) / len(valid_values)
            alarm_summary = "OK"
        else:
            mean_value = None
            alarm_summary = entries[0][1] if entries else None
        rows.append({
            "datetime": hour_start,
            "value": mean_value,
            "internal_flag": None,
            "alarm": alarm_summary,
            "n_samples": len(entries),
            "n_valid_samples": len(valid_values),
        })
    return rows


def fill_hourly_gaps(rows, start=None, end=None):
    """Isi gap sehingga setiap jam punya baris (missing diisi None)."""
    if not rows and (start is None or end is None):
        return rows
    if start is None:
        start = rows[0]["datetime"]
    if end is None:
        end = rows[-1]["datetime"]

    by_hour = {r["datetime"]: r for r in rows}
    filled = []
    cur = start.replace(minute=0, second=0, microsecond=0)
    end = end.replace(minute=0, second=0, microsecond=0)
    while cur <= end:
        if cur in by_hour:
            filled.append(by_hour[cur])
        else:
            filled.append({
                "datetime": cur,
                "value": None,
                "internal_flag": None,
                "alarm": None,
            })
        cur += timedelta(hours=1)
    return filled


# =============================================================================
# PENENTUAN FLAG EBAS
# =============================================================================
def derive_ebas_flag(row, unknown_codes):
    """Terjemahkan alarm/flag internal instrumen -> kode flag EBAS."""
    value = row["value"]
    alarm = row.get("alarm")

    meaning = None
    if alarm is not None:
        meaning = KNOWN_ALARM_CODES.get(str(alarm).strip())
        if meaning is None:
            unknown_codes.add(str(alarm))

    if value is None:
        return FLAG_MISSING
    if meaning == "valid" or alarm is None:
        return FLAG_VALID
    return FLAG_INVALID


# =============================================================================
# PEMBUATAN METADATA BLOCK
# =============================================================================
def format_metadata_block(param_cfg, start_dt, revision_dt, filename):
    """Buat blok metadata NNCOML sesuai template resmi WDCA."""
    st = STATION
    pc = param_cfg

    m = {
        "Data definition": "EBAS_1.1",
        "Set type code": "TU",
        "Station code": st["station_code"],
        "Platform code": st["platform_code"],
        "Timezone": "UTC",
        "File creation": revision_dt.strftime("%Y%m%d%H%M%S"),
        "Startdate": start_dt.strftime("%Y%m%d%H%M%S"),
        "Revision date": revision_dt.strftime("%Y%m%d") + "000000",
        "Statistics": "arithmetic mean",
        "Component": pc["component"],
        "Unit": pc["unit"],
        "Matrix": pc["matrix"],
        "Period code": "1y",
        "Resolution code": "1h",
        "Sample duration": "1h",
        "Laboratory code": st["lab_code"],
        "Instrument type": pc["inst_type"],
        "Instrument manufacturer": pc["inst_mfr"],
        "Instrument model": pc["inst_model"],
        "Instrument name": f"{pc['inst_mfr']}_{pc['inst_model']}",
        "Instrument serial number": st["instrument_serial"],
        "Method ref": pc["method_ref"],
        "Orig. time res.": "1h",
        "File name": filename,
        "Station WDCA-ID": st["station_wdca_id"],
        "Station GAW-Name": st["station_gaw_name"],
        "Station GAW-ID": st["station_gaw_id"],
        "Station AIRS-ID": "",
        "Station other IDs": "",
        "Station state/province": st["station_state"],
        "Measurement latitude": st["latitude"],
        "Measurement longitude": st["longitude"],
        "Measurement altitude": st["altitude"],
        "Station land use": "Forest",
        "Station setting": "Mountain",
        "Station latitude": st["latitude"],
        "Station longitude": st["longitude"],
        "Station altitude": st["altitude"],
        "Station name": st["station_gaw_name"],
        "Station GAW type": "G",
        "Station WMO region": "5",
        "Originator": st["originator"],
        "Submitter": st["submitter"],
        "Data level": "2",
        "Version": "1",
        "Version description": "initial revision",
        "Measurement height": "5m",
        "Medium": "",
        "Inlet type": pc["inlet_type"],
        "Inlet description": pc["inlet_desc"],
        "Humidity/temperature control": pc["humidity_control"],
        "Humidity/temperature control description": pc["humidity_control_desc"],
        "Volume std. temperature": "instrument internal",
        "Volume std. pressure": "instrument internal",
        "Detection limit": "",
        "Detection limit expl.": "",
        "Measurement uncertainty": "",
        "Measurement uncertainty expl.": "",
        "Zero/negative values code": pc["zero_neg_code"],
        "Zero/negative values": "",
        "Standard method": "None",
        "Sample preparation": "Temperature and humidity equilibration",
        "Blank correction": "Not blank corrected",
        "Comment": "",
        "Acknowledgement": "Request acknowledgement details from data originator",
    }

    # Format: "Key:                          Value" (key+colon rata kiri, total 41 karakter)
    lines = []
    for k, v in m.items():
        key_with_colon = f"{k}:"
        padding = max(41 - len(key_with_colon), 1)
        lines.append(f"{key_with_colon}{' ' * padding}{v}")
    return lines


# =============================================================================
# BANGUN FILE NASA-AMES
# =============================================================================
def build_nas_content(param_key, rows):
    """Bangun isi file .nas sebagai string.

    Returns:
        dict dengan keys:
            - content: string isi file .nas lengkap
            - filename: nama file output sesuai konvensi WDCA
            - stats: dict statistik konversi
    """
    pc = PARAM_CONFIG[param_key]
    st = STATION
    has_dual_method = bool(pc.get("method_ref_2"))

    # NV: jumlah variabel dependen
    # PM: end_time, value(method1), value(method2), flag -> NV=4
    # O3: end_time, value, flag -> NV=3
    nv = 4 if has_dual_method else 3

    start_dt = rows[0]["datetime"]
    revision_dt = datetime.now()
    ref_point = datetime(start_dt.year, 1, 1)

    # Nama file sesuai konvensi WDCA
    filename = (
        f"{st['station_code']}."
        f"{start_dt.strftime('%Y%m%d%H%M%S')}."
        f"{revision_dt.strftime('%Y%m%d%H%M%S')}."
        f"{pc['inst_type']}.{pc['component']}.{pc['matrix']}."
        f"1y.1h."
        f"{st['lab_code']}_{pc['inst_mfr']}_{pc['inst_model']}."
        f"{pc['method_ref']}.lev2.nas"
    )

    # Baris definisi variabel (VNAME)
    vname_lines = ["end_time of measurement, days from the file reference point"]
    if has_dual_method:
        vname_lines.append(
            f"{pc['component']}, {pc['unit']}, Method ref={pc['method_ref_2']}"
        )
        vname_lines.append(
            f"{pc['component']}, {pc['unit']}, Method ref={pc['method_ref']}"
        )
    else:
        vname_lines.append(
            f"{pc['component']}, {pc['unit']}"
        )
    vname_lines.append("numflag, no unit")

    assert len(vname_lines) == nv

    # VSCAL (skala variabel)
    vscal = " ".join(["1"] * nv)

    # VMISS (kode missing value)
    if has_dual_method:
        vmiss = f"999.999999 {pc['value_missing_code']} {pc['value_missing_code']} 9.999"
    else:
        vmiss = f"999.999999 {pc['value_missing_code']} 9.999"

    assert len(vmiss.split()) == nv
    assert len(vscal.split()) == nv

    # Metadata block
    metadata_lines = format_metadata_block(pc, start_dt, revision_dt, filename)

    # Baris judul kolom data
    if has_dual_method:
        col_header = f"starttime endtime {pc['component']} {pc['component']} numflag"
    else:
        col_header = f"starttime endtime {pc['component']} numflag"

    # Fixed header (sebelum metadata)
    fixed_header = [
        None,  # placeholder untuk NLHEAD, diisi setelah tahu total
        st["oname"],
        st["org"],
        st["sname"],
        "GAW-WDCA",
        "1 1",
        f"{start_dt.strftime('%Y %m %d')} {revision_dt.strftime('%Y %m %d')}",
        "0.041667",
        "days from file reference point",
        str(nv),
        vscal,
        vmiss,
        *vname_lines,
        "0",  # NSCOML (special comments)
        str(len(metadata_lines) + 1),  # NNCOML (+1 untuk baris judul kolom)
    ]

    # NLHEAD dihitung otomatis
    nlhead = len(fixed_header) + len(metadata_lines) + 1  # +1 untuk baris judul kolom
    fixed_header[0] = f"{nlhead} 1001"

    # Proses data
    unknown_codes = set()
    data_lines = []
    n_valid = 0
    n_missing = 0
    n_invalid = 0

    for row in rows:
        dt = row["datetime"]
        s_days = (dt - ref_point).total_seconds() / 86400
        e_days = s_days + (3600 / 86400)
        flag = derive_ebas_flag(row, unknown_codes)
        value = row["value"]

        if flag == FLAG_MISSING:
            n_missing += 1
        elif flag == FLAG_INVALID:
            n_invalid += 1
        else:
            n_valid += 1

        if value is None:
            val_str = pc["value_missing_code"]
        else:
            val_str = f"{value:.4f}"

        if has_dual_method:
            data_lines.append(
                f"{s_days:.6f}  {e_days:.6f}  {val_str}  {val_str}  {flag}"
            )
        else:
            data_lines.append(
                f"{s_days:.6f}  {e_days:.6f}  {val_str}  {flag}"
            )

    # Gabungkan semua baris menjadi string
    all_lines = []
    for line in fixed_header:
        all_lines.append(line)
    for line in metadata_lines:
        all_lines.append(line)
    all_lines.append(col_header)
    for line in data_lines:
        all_lines.append(line)

    content = "\r\n".join(all_lines) + "\r\n"

    stats = {
        "filename": filename,
        "nlhead": nlhead,
        "nv": nv,
        "total_rows": len(rows),
        "valid": n_valid,
        "missing": n_missing,
        "invalid": n_invalid,
        "unknown_alarm_codes": sorted(unknown_codes) if unknown_codes else [],
        "start_date": rows[0]["datetime"].strftime("%Y-%m-%d %H:%M"),
        "end_date": rows[-1]["datetime"].strftime("%Y-%m-%d %H:%M"),
    }

    return {
        "content": content,
        "filename": filename,
        "stats": stats,
    }


# =============================================================================
# FUNGSI UTAMA KONVERSI
# =============================================================================
def convert(db_path, param_key, year):
    """Konversi data dari database ke format EBAS NASA-Ames.

    Args:
        db_path: path ke file database SQLite
        param_key: 'pm10', 'pm25', atau 'o3'
        year: tahun yang akan diproses (string atau int)

    Returns:
        dict dengan keys: content, filename, stats
    """
    year = str(year)
    pc = PARAM_CONFIG[param_key]
    start_date = f"{year}-01-01"
    end_date = f"{year}-12-31"

    conn = connect_db(db_path)
    try:
        # Ambil data sesuai tipe parameter
        if pc["needs_aggregation"]:
            rows = fetch_and_aggregate_hourly(
                conn, pc["table"], pc["value_col"],
                pc["flag_col"], pc["alarm_col"],
                start_date, end_date
            )
        else:
            rows = fetch_hourly_rows(
                conn, pc["table"], pc["value_col"],
                pc["flag_col"], pc["alarm_col"],
                start_date, end_date
            )
    finally:
        conn.close()

    if not rows:
        raise ValueError(
            f"Tidak ada data {pc['label']} ditemukan untuk tahun {year}. "
            f"Pastikan database memiliki data pada rentang tersebut."
        )

    # Isi gap untuk SELURUH tahun (metadata Period code: 1y menuntut
    # rentang Jan-Des lengkap, bukan hanya rentang data yang tersedia)
    rows = fill_hourly_gaps(
        rows,
        start=datetime(int(year), 1, 1),
        end=datetime(int(year), 12, 31, 23, 0, 0),
    )

    # Bangun file .nas
    result = build_nas_content(param_key, rows)

    return result


# =============================================================================
# MESIN TEMPLATE-DRIVEN (Opsi 2)
# =============================================================================
# Registry sumber data: kunci kanonik -> cara mengambil data dari database.
# Pemetaan variabel template dilakukan terhadap registry ini.
# pm10/pm25/o3 mewarisi metadata instrumen dari PARAM_CONFIG.
DATA_SOURCES = {
    "pm10_mass": {**PARAM_CONFIG["pm10"], "column": "PM10",
                  "label": "PM10 mass concentration"},
    "pm25_mass": {**PARAM_CONFIG["pm25"], "column": "PM25",
                  "label": "PM2.5 mass concentration"},
    "ozone": {**PARAM_CONFIG["o3"], "column": "O3", "label": "Ozone"},
    "pressure": {
        "table": "tblpm10", "column": "BP", "unit": "hPa",
        "label": "Barometric pressure", "aggregation": False,
    },
    "temperature": {
        "table": "tblpm10", "column": "AT", "unit": "degC",
        "label": "Ambient temperature", "aggregation": False,
    },
    "relative_humidity": {
        "table": "tblpm10", "column": "RH", "unit": "%",
        "label": "Relative humidity", "aggregation": False,
    },
    "wind_speed": {
        "table": "tblpm10", "column": "WS", "unit": "m/s",
        "label": "Wind speed", "aggregation": False,
    },
    "wind_direction": {
        "table": "tblpm10", "column": "WD", "unit": "degrees",
        "label": "Wind direction", "aggregation": False,
    },
}

# Konversi satuan yang diketahui: (source_key, satuan template ternormalisasi)
# -> fungsi transformasi. DB menyimpan suhu dalam derajat Celsius.
UNIT_CONVERSIONS = {
    ("temperature", "k"): lambda v: v + 273.15,
    ("temperature", "kelvin"): lambda v: v + 273.15,
}

# Kunci metadata yang nilai contoh template-nya harus dikosongkan
# (mencegah data contoh stasiun lain bocor ke berkas keluaran).
METADATA_BLANK_KEYS = {
    "Station AIRS-ID", "Station other IDs",
    "Calibration scale", "Calibration standard ID", "Secondary standard ID",
    "QA1 measure ID", "QA1 date", "Comment",
}


def _decimals_from_vmiss(vmiss_token):
    """Tentukan jumlah desimal output dari token VMISS (min 2, maks 6)."""
    frac = vmiss_token.split(".")[-1] if "." in vmiss_token else ""
    d = len(frac)
    if d < 2:
        d = 2
    return min(d, 6)


def _format_value(value, vmiss_token):
    """Format nilai data, atau kembalikan token VMISS apa adanya bila kosong."""
    if value is None:
        return vmiss_token
    return f"{value:.{_decimals_from_vmiss(vmiss_token)}f}"


def _fetch_series(conn, src, start_date, end_date):
    """Ambil satu sumber data, gap-fill tahunan, kembalikan dict jam -> row."""
    table, col = src["table"], src["column"]
    agg = src.get("needs_aggregation", src.get("aggregation", False))
    # Kolom alarm opsional: sumber meteorologi tidak punya kolom flag sendiri
    alarm_col = src.get("alarm_col", "Alarms")
    yr = int(start_date[:4])
    if agg:
        rows = fetch_and_aggregate_hourly(
            conn, table, col, None, alarm_col, start_date, end_date)
    else:
        rows = fetch_hourly_rows(
            conn, table, col, None, alarm_col, start_date, end_date)
    # Gap fill untuk seluruh tahun agar Period code: 1y konsisten
    rows = fill_hourly_gaps(
        rows,
        start=datetime(yr, 1, 1),
        end=datetime(yr, 12, 31, 23, 0, 0),
    )
    return {r["datetime"]: r for r in rows}


def build_from_template(db_path, template_lines, mapping, year):
    """Bangun berkas .nas mengikuti struktur template yang diunggah staf.

    Args:
        template_lines: isi template (list of str) hasil unggahan
        mapping: dict {index_variabel: source_key DATA_SOURCES atau ''}
                 '' berarti variabel diisi kode missing (VMISS)
        year: tahun data yang diproses

    Struktur header, VNAME, VMISS, metadata, dan judul kolom semuanya
    diambil dari template; NLHEAD/NNCOML dihitung ulang otomatis.
    """
    import template_parser

    year = str(year)
    start_date = f"{year}-01-01"
    end_date = f"{year}-12-31"

    parsed = template_parser.parse_template(template_lines)
    nv = parsed["nv"]

    # Resolusi mapping + kumpulkan sumber yang perlu diambil
    resolved = {}          # index -> source key ('' bila missing)
    needed = {}            # source_key -> src config
    for i, vname in enumerate(parsed["vnames"]):
        low = vname.lower()
        if low.startswith("end_time") or low.startswith("numflag"):
            continue
        key = mapping.get(i, "")
        resolved[i] = key
        if key:
            needed[key] = DATA_SOURCES[key]

    if not needed:
        raise ValueError(
            "Tidak ada variabel template yang dipetakan ke sumber data. "
            "Konfirmasi pemetaan terlebih dahulu."
        )

    conn = connect_db(db_path)
    try:
        series = {k: _fetch_series(conn, src, start_date, end_date)
                  for k, src in needed.items()}
    finally:
        conn.close()

    # Sumber utama: sumber data dari variabel data pertama yang terpetakan
    primary_idx = next(i for i in range(nv) if resolved.get(i))
    primary_key = resolved[primary_idx]
    primary_src = needed[primary_key]
    primary_comp = template_parser.extract_component(parsed["vnames"][primary_idx])
    primary_unit = template_parser.extract_unit(parsed["vnames"][primary_idx])

    # Grid waktu gabungan (per jam) dari semua sumber
    all_hours = set()
    for d in series.values():
        all_hours.update(d.keys())
    if not all_hours:
        raise ValueError(
            f"Tidak ada data pada tahun {year} untuk sumber yang dipetakan."
        )
    grid = fill_hourly_gaps(
        [{"datetime": h} for h in sorted(all_hours)])
    grid_hours = [r["datetime"] for r in grid]
    start_dt, revision_dt = grid_hours[0], datetime.now()
    ref_point = datetime(start_dt.year, 1, 1)

    # Konversi satuan bila template memintanya
    conversions = {}
    for key in needed:
        unit_tpl = None
        for i, k in resolved.items():
            if k == key:
                unit_tpl = template_parser.extract_unit(parsed["vnames"][i])
                break
        conv = UNIT_CONVERSIONS.get((key, template_parser.normalize(unit_tpl or "")))
        if conv:
            conversions[key] = conv

    # ---------- metadata ----------
    # Nilai komputasi & stasiun menggantikan nilai contoh template;
    # kunci yang tidak dikenal mempertahankan isi template.
    # Bila sumber utama tidak memuat metadata instrumen (mis. variabel
    # meteorologi), pakai sumber terpetakan lain yang memilikinya.
    instrument_src = primary_src
    if not primary_src.get("inst_type"):
        for src in needed.values():
            if src.get("inst_type"):
                instrument_src = src
                break
    filename = (
        f"{STATION['station_code']}."
        f"{start_dt.strftime('%Y%m%d%H%M%S')}."
        f"{revision_dt.strftime('%Y%m%d%H%M%S')}."
        f"{instrument_src.get('inst_type', 'unknown_instrument')}."
        f"{primary_comp}.{primary_src.get('matrix', 'unknown')}."
        f"1y.1h."
        f"{STATION['lab_code']}_{instrument_src.get('inst_mfr', '')}_{instrument_src.get('inst_model', '')}."
        f"{instrument_src.get('method_ref', 'unknown_method')}.lev2.nas"
    )

    instr = {k: str(v) for k, v in instrument_src.items()}
    fills = {
        "Station code": STATION["station_code"],
        "Platform code": STATION["platform_code"],
        "Laboratory code": STATION["lab_code"],
        "Station name": STATION["station_gaw_name"],
        "Station GAW-Name": STATION["station_gaw_name"],
        "Station GAW-ID": STATION["station_gaw_id"],
        "Station WDCA-ID": STATION["station_wdca_id"],
        "Station state/province": STATION["station_state"],
        "Station latitude": STATION["latitude"],
        "Station longitude": STATION["longitude"],
        "Station altitude": STATION["altitude"],
        "Measurement latitude": STATION["latitude"],
        "Measurement longitude": STATION["longitude"],
        "Measurement altitude": STATION["altitude"],
        "Measurement height": "5m",
        "Station land use": "Forest",
        "Station setting": "Mountain",
        "Station GAW type": "G",
        "Station WMO region": "5",
        "Originator": STATION["originator"],
        "Submitter": STATION["submitter"],
        "File creation": revision_dt.strftime("%Y%m%d%H%M%S"),
        "Startdate": start_dt.strftime("%Y%m%d%H%M%S"),
        "Revision date": revision_dt.strftime("%Y%m%d") + "000000",
        "File name": filename,
        "Component": primary_comp,
        "Unit": primary_unit,
        "Matrix": primary_src.get("matrix", ""),
        "Timezone": "UTC",
        "Statistics": "arithmetic mean",
        "Period code": "1y",
        "Resolution code": "1h",
        "Sample duration": "1h",
        "Orig. time res.": "1mn" if primary_src.get("needs_aggregation",
                                                    primary_src.get("aggregation")) else "1h",
        "Data level": "2",
        "Version": "1",
        "Version description": "initial revision",
        "Acknowledgement": "Request acknowledgement details from data originator",
        "Set type code": "TU",
    }
    if instr.get("inst_type"):
        fills["Instrument type"] = instr["inst_type"]
    if instr.get("inst_mfr"):
        fills["Instrument manufacturer"] = instr["inst_mfr"]
    if instr.get("inst_model"):
        fills["Instrument model"] = instr["inst_model"]
    if instr.get("inst_mfr") and instr.get("inst_model"):
        fills["Instrument name"] = f"{instr['inst_mfr']}_{instr['inst_model']}"
    # Serial number milik stasiun (STATION), bukan per sumber data
    fills["Instrument serial number"] = STATION["instrument_serial"]
    if instr.get("method_ref"):
        fills["Method ref"] = instr["method_ref"]
    if instr.get("inlet_type"):
        fills["Inlet type"] = instr["inlet_type"]
    if instr.get("inlet_desc"):
        fills["Inlet description"] = instr["inlet_desc"]

    col = parsed["metadata_column"]
    new_metadata = []
    seen_dupes = set()
    kept_template_values = []
    for raw in parsed["metadata"]:
        key, tpl_value = template_parser.parse_metadata_line(raw)
        if key is None:
            new_metadata.append(raw)
            continue
        if key in seen_dupes:
            # kemunculan berikutnya (mis. Originator ke-2) dikosongkan
            new_metadata.append(template_parser.build_metadata_line(key, "", col))
            continue
        seen_dupes.add(key)
        if key in fills:
            new_metadata.append(
                template_parser.build_metadata_line(key, str(fills[key]), col))
        elif key in METADATA_BLANK_KEYS:
            new_metadata.append(template_parser.build_metadata_line(key, "", col))
        else:
            kept_template_values.append(key)
            new_metadata.append(raw)

    # ---------- header tetap ----------
    date_line = (
        f"{start_dt.strftime('%Y %m %d')} {revision_dt.strftime('%Y %m %d')}"
    )
    fixed_header = [
        None,  # NLHEAD, diisi setelah total diketahui
        STATION["oname"],
        STATION["org"],
        STATION["sname"],
        parsed["mname"],
        parsed["ivol_nvol"],
        date_line,
        "0.041667",  # data sudah di-gap-fill per jam -> DX tetap
        parsed["xname"],
        str(nv),
        " ".join(parsed["vscal"]),
        " ".join(parsed["vmiss"]),
        *parsed["vnames"],
        parsed["nscoml"],
        str(len(new_metadata) + 1),  # NNCOML, +1 baris judul kolom
    ]
    nlhead = len(fixed_header) + len(new_metadata) + 1
    fixed_header[0] = f"{nlhead} 1001"

    # ---------- data ----------
    unknown_codes = set()
    data_lines = []
    n_valid = n_missing = n_invalid = 0

    for h in grid_hours:
        s_days = (h - ref_point).total_seconds() / 86400
        e_days = s_days + 3600 / 86400
        # Kolom pertama = starttime (variabel bebas), sisanya NV variabel
        # dependen sesuai urutan VNAME (end_time, nilai, numflag).
        tokens = [f"{s_days:.6f}"]

        primary_row = series[primary_key].get(h)
        if primary_row is None:
            flag = FLAG_MISSING
            n_missing += 1
        else:
            flag = derive_ebas_flag(primary_row, unknown_codes)
            if flag == FLAG_MISSING:
                n_missing += 1
            elif flag == FLAG_INVALID:
                n_invalid += 1
            else:
                n_valid += 1

        for i in range(nv):
            vname = parsed["vnames"][i]
            low = vname.lower()
            vmiss_tok = parsed["vmiss"][i]
            if low.startswith("end_time"):
                tokens.append(f"{e_days:.6f}")
                continue
            if low.startswith("numflag"):
                tokens.append(f"{float(flag):.3f}")
                continue
            key = resolved.get(i, "")
            if not key:
                tokens.append(vmiss_tok)
                continue
            row = series[key].get(h)
            value = row["value"] if row else None
            conv = conversions.get(key)
            if value is not None and conv:
                value = conv(value)
            tokens.append(_format_value(value, vmiss_tok))

        data_lines.append(" ".join(tokens))

    all_lines = fixed_header + new_metadata + [parsed["column_header"]] + data_lines
    content = "\r\n".join(all_lines) + "\r\n"

    # Verifikasi internal: baris ke-NLHEAD harus judul kolom
    if all_lines[nlhead - 1] != parsed["column_header"]:
        raise AssertionError("NLHEAD tidak sinkron dengan posisi judul kolom.")

    mapping_summary = [
        {"index": i, "vname": parsed["vnames"][i],
         "component": template_parser.extract_component(parsed["vnames"][i]) or
                      ("end_time" if parsed["vnames"][i].lower().startswith("end_time")
                       else "numflag"),
         "source": resolved.get(i, "")}
        for i in range(nv)
    ]

    stats = {
        "filename": filename,
        "nlhead": nlhead,
        "nv": nv,
        "template": "ya (mengikuti template unggahan)",
        "total_rows": len(grid_hours),
        "valid": n_valid,
        "missing": n_missing,
        "invalid": n_invalid,
        "unknown_alarm_codes": sorted(unknown_codes) if unknown_codes else [],
        "start_date": start_dt.strftime("%Y-%m-%d %H:%M"),
        "end_date": grid_hours[-1].strftime("%Y-%m-%d %H:%M"),
        "mapping": mapping_summary,
        "kept_template_metadata": kept_template_values,
    }

    return {"content": content, "filename": filename, "stats": stats}
