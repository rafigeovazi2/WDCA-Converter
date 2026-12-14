"""
template_parser.py - Parser template EBAS NASA-Ames + fuzzy mapping variabel
============================================================================
Membaca struktur template .nas yang diunggah staf, lalu mengusulkan pemetaan
(setiap variabel template -> kolom database) secara otomatis:

1. Variabel yang cocok dengan registry (DATA_SOURCES di converter_core)
   langsung dipetakan (auto).
2. Variabel yang belum dikenal dicocokkan memakai fuzzy matching
   (difflib.SequenceMatcher + token overlap + tabel sinonim), lalu
   ditampilkan ke staf untuk dikonfirmasi di halaman web.

Tidak ada struktur output yang di-hardcode; semuanya diturunkan dari template.
"""

import difflib
import re


# =============================================================================
# PARSER TEMPLATE
# =============================================================================
class TemplateError(Exception):
    """Template tidak valid / tidak didukung."""
    pass


def _split_line1(line):
    tokens = line.split()
    if len(tokens) < 2:
        raise TemplateError("Baris 1 template tidak valid (harus 'NLHEAD FFI').")
    try:
        return int(tokens[0]), int(tokens[1])
    except ValueError:
        raise TemplateError("NLHEAD/FFI template bukan angka.")


def parse_template(lines):
    """Parse template .nas menjadi struktur terstruktur.

    Returns dict:
        nlhead, ffi, oname, org, sname, mname, ivol_nvol, date_line, dx, xname,
        nv, vscal (list str), vmiss (list str), vnames (list str),
        nscoml (str), nncoml (int), metadata (list str), column_header (str),
        metadata_column (int posisi kolom nilai metadata)
    """
    # Bersihkan line ending + BOM (unggahan dari Excel/Word bisa bawa BOM)
    lines = [l.rstrip("\r\n").lstrip("\ufeff") for l in lines]
    lines = [l for l in lines if l.strip() != "" or True]  # jangan buang baris kosong struktural
    if len(lines) < 20:
        raise TemplateError("Template terlalu pendek, bukan berkas NASA-Ames valid.")

    nlhead, ffi = _split_line1(lines[0])
    if ffi != 1001:
        raise TemplateError(f"FFI template adalah {ffi}, hanya FFI 1001 yang didukung.")
    if nlhead > len(lines):
        raise TemplateError(
            f"NLHEAD ({nlhead}) melebihi jumlah baris berkas ({len(lines)})."
        )

    nv = int(lines[9].strip())

    vscal = lines[10].split()
    vmiss = lines[11].split()  # baris 12 (index 11)
    if len(vscal) != nv:
        raise TemplateError(
            f"Jumlah token VSCAL ({len(vscal)}) tidak sama dengan NV ({nv})."
        )
    if len(vmiss) != nv:
        raise TemplateError(
            f"Jumlah token VMISS ({len(vmiss)}) tidak sama dengan NV ({nv})."
        )

    vnames = [lines[12 + i] for i in range(nv)]  # baris 13..12+NV

    nscoml_line = lines[12 + nv]
    nncoml = int(lines[13 + nv].strip())

    metadata_start = 14 + nv
    metadata_end = metadata_start + nncoml
    if metadata_end - 1 >= len(lines):
        raise TemplateError("Blok metadata template melebihi isi berkas.")
    metadata = lines[metadata_start:metadata_end - 1]  # terakhir = judul kolom
    column_header = lines[metadata_end - 1]

    # Posisi kolom nilai metadata diambil dari baris metadata pertama
    # (mis. "Data definition:                         EBAS_1.1" -> nilai mulai
    # setelah spasi padding). Dipakai untuk menyusun ulang metadata dengan
    # perataan yang sama seperti template.
    metadata_column = 41
    for ln in metadata:
        ci = ln.find(":")
        if ci >= 0:
            rest = ln[ci + 1:]
            stripped = rest.lstrip(" ")
            if stripped:
                metadata_column = ci + 1 + (len(rest) - len(stripped))
                break

    return {
        "nlhead": nlhead,
        "ffi": ffi,
        "oname": lines[1],
        "org": lines[2],
        "sname": lines[3],
        "mname": lines[4],
        "ivol_nvol": lines[5],
        "date_line": lines[6],
        "dx": lines[7],
        "xname": lines[8],
        "nv": nv,
        "vscal": vscal,
        "vmiss": vmiss,
        "vnames": vnames,
        "nscoml": nscoml_line,
        "nncoml": nncoml,
        "metadata": metadata,
        "column_header": column_header,
        "metadata_column": metadata_column,
    }


def parse_metadata_line(line):
    """Pecah baris metadata 'Key: Value' menjadi (key, value)."""
    ci = line.find(":")
    if ci < 0:
        return None, None
    return line[:ci].strip(), line[ci + 1:].strip()


def build_metadata_line(key, value, column):
    """Susun baris metadata dengan nilai mulai pada posisi kolom tertentu."""
    prefix = f"{key}:"
    pad = max(column - len(prefix), 1)
    return f"{prefix}{' ' * pad}{value}"


# =============================================================================
# FUZZY MATCHING
# =============================================================================
# Sinonim/alias umum: nama komponen template -> nama kanonik registry
SYNONYMS = {
    "o3": "ozone",
    "ozon": "ozone",
    "surface_ozone": "ozone",
    "ozone_mass_concentration": "ozone",
    "ozone_volume_mixing_ratio": "ozone",
    "pm10": "pm10_mass",
    "particulate_matter_10": "pm10_mass",
    "pm10_mass_concentration": "pm10_mass",
    "pm25": "pm25_mass",
    "pm2_5": "pm25_mass",
    "pm2_5_mass": "pm25_mass",
    "pm25_mass_concentration": "pm25_mass",
    "rh": "relative_humidity",
    "humidity": "relative_humidity",
    "bp": "pressure",
    "barometric_pressure": "pressure",
    "at": "temperature",
    "air_temperature": "temperature",
    "ambient_temperature": "temperature",
    "ws": "wind_speed",
    "wind_speed_resultant": "wind_speed",
    "wd": "wind_direction",
    "wind_direction_from_north": "wind_direction",
}


def normalize(name):
    s = name.strip().lower()
    s = re.sub(r"[^a-z0-9]+", "_", s)
    return s.strip("_")


def similarity(a, b):
    """Skor kemiripan 0..1 antara dua nama komponen."""
    a, b = normalize(a), normalize(b)
    if not a or not b:
        return 0.0
    if a == b:
        return 1.0
    a, b = SYNONYMS.get(a, a), SYNONYMS.get(b, b)
    if a == b:
        return 0.95
    seq = difflib.SequenceMatcher(None, a, b).ratio()
    ta, tb = set(a.split("_")), set(b.split("_"))
    jaccard = len(ta & tb) / max(len(ta | tb), 1)
    return max(seq, jaccard)


def extract_component(vname_line):
    """Ambil nama komponen dari baris VNAME.

    'pm10_mass, ug/m3, Method ref=...' -> 'pm10_mass'
    'end_time of measurement, ...'     -> None (variabel khusus)
    'numflag, no unit'                 -> None (variabel khusus)
    """
    comp = vname_line.split(",")[0].strip()
    low = comp.lower()
    if low.startswith("end_time") or low.startswith("numflag") or low.startswith("starttime"):
        return None
    return comp


def extract_unit(vname_line):
    """Ambil satuan dari baris VNAME (token kedua setelah koma), jika ada."""
    parts = vname_line.split(",")
    if len(parts) >= 2:
        return parts[1].strip()
    return ""


def score_candidates(component, unit, registry):
    """Beri skor semua entri registry terhadap komponen template.

    Returns list of (source_key, score) terurut menurun.
    """
    scored = []
    unit_norm = normalize(unit)
    for key, src in registry.items():
        s = similarity(component, key)
        # juga bandingkan dengan label manusiawi
        if src.get("label"):
            s = max(s, similarity(component, src["label"]) * 0.97)
        # bonus bila satuan cocok
        src_unit = normalize(src.get("unit", ""))
        if unit_norm and src_unit and unit_norm == src_unit:
            s = min(1.0, s + 0.05)
        scored.append((key, round(s, 4)))
    scored.sort(key=lambda x: x[1], reverse=True)
    return scored


# =============================================================================
# USULAN PEMETAAN
# =============================================================================
AUTO_THRESHOLD = 0.75      # >= ini dipetakan otomatis (tetap bisa diubah staf)
CONFIRM_THRESHOLD = 0.40   # >= ini ditampilkan sebagai kandidat, < ini dianggap tak cocok


def propose_mapping(parsed, registry):
    """Susun usulan pemetaan untuk setiap variabel template.

    Returns list of dict (urut sesuai indeks variabel):
        index, vname, component, kind ('time'|'flag'|'data'),
        status ('auto'|'confirm'|'unmapped'|'skip'),
        candidates (list of {key, table, column, score}),
        suggested (source_key atau '')
    """
    proposal = []
    for i, vname in enumerate(parsed["vnames"]):
        comp = extract_component(vname)
        low = vname.lower()
        if comp is None and low.startswith("end_time"):
            proposal.append({
                "index": i, "vname": vname, "component": "end_time",
                "kind": "time", "status": "skip",
                "candidates": [], "suggested": "",
            })
            continue
        if comp is None and low.startswith("numflag"):
            proposal.append({
                "index": i, "vname": vname, "component": "numflag",
                "kind": "flag", "status": "skip",
                "candidates": [], "suggested": "",
            })
            continue
        if comp is None:
            # varian khusus lain (mis. starttime) diperlakukan sebagai
            # variabel waktu bawaan sistem, bukan data
            proposal.append({
                "index": i, "vname": vname, "component": "time",
                "kind": "time", "status": "skip",
                "candidates": [], "suggested": "",
            })
            continue

        unit = extract_unit(vname)
        scored = score_candidates(comp, unit, registry)
        best_key, best_score = scored[0] if scored else ("", 0.0)

        candidates = [
            {"key": k, "table": registry[k]["table"], "column": registry[k]["column"],
             "score": s}
            for k, s in scored[:4] if s >= CONFIRM_THRESHOLD
        ]

        if best_score >= AUTO_THRESHOLD:
            status, suggested = "auto", best_key
        elif best_score >= CONFIRM_THRESHOLD:
            status, suggested = "confirm", ""
        else:
            status, suggested = "unmapped", ""

        proposal.append({
            "index": i, "vname": vname, "component": comp, "unit": unit,
            "kind": "data", "status": status, "candidates": candidates,
            "suggested": suggested,
        })
    return proposal
