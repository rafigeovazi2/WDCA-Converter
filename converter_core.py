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
import os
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
    """Ambil data per jam langsung (untuk PM10 / PM25)."""
    cur = conn.cursor()
    query = (
        f'SELECT dtm, "{value_col}", "{flag_col}", "{alarm_col}" '
        f'FROM "{table}" '
        f'WHERE dtm >= ? AND dtm <= ? '
        f'ORDER BY dtm'
    )
    cur.execute(query, [start_date, end_date + " 23:59:59"])
    rows = []
    for dtm_str, value, flag_raw, alarm_raw in cur.fetchall():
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
    """Ambil data per menit lalu rata-ratakan ke per jam (untuk Ozon)."""
    cur = conn.cursor()
    query = (
        f'SELECT dtm, "{value_col}", "{flag_col}", "{alarm_col}" '
        f'FROM "{table}" '
        f'WHERE dtm >= ? AND dtm <= ? '
        f'ORDER BY dtm'
    )
    cur.execute(query, [start_date, end_date + " 23:59:59"])

    buckets = {}  # hour_start -> list of (value, alarm)
    for dtm_str, value, flag_raw, alarm_raw in cur.fetchall():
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

    # Isi gap supaya setiap jam lengkap
    rows = fill_hourly_gaps(rows)

    # Bangun file .nas
    result = build_nas_content(param_key, rows)

    return result
