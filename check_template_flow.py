"""
check_template_flow.py - Self-check alur konversi template-driven (Opsi 2).
Jalankan: python check_template_flow.py
Semua asersi lolos = parser, fuzzy matching, dan generator berfungsi.
"""

import os
import sys

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

import converter_core
import template_parser

DB = os.path.join(BASE_DIR, "gawdata_full.db")


def read(path):
    with open(path, encoding="utf-8-sig") as f:
        return f.read().splitlines()


def main():
    # ---------- 1. Parse template ----------
    pm_lines = read(os.path.join(BASE_DIR, "Template_PM.nas"))
    oz_lines = read(os.path.join(BASE_DIR, "Template_Ozone.nas"))

    pm = template_parser.parse_template(pm_lines)
    oz = template_parser.parse_template(oz_lines)

    assert pm["nv"] == 7, f"PM NV harus 7, dapat {pm['nv']}"
    assert oz["nv"] == 3, f"Ozon NV harus 3, dapat {oz['nv']}"
    assert len(pm["vmiss"]) == 7 and len(pm["vnames"]) == 7
    assert len(oz["vmiss"]) == 3 and len(oz["vnames"]) == 3
    assert pm["nlhead"] == 14 + pm["nv"] + pm["nncoml"]
    assert oz["nlhead"] == 14 + oz["nv"] + oz["nncoml"]
    # Baris terakhir header harus judul kolom
    assert "numflag" in pm["column_header"]
    assert "o3" in oz["column_header"]
    print("[1] Parse template PM (NV=7) dan Ozon (NV=3): OK")

    # ---------- 2. Fuzzy matching ----------
    proposal_pm = template_parser.propose_mapping(pm, converter_core.DATA_SOURCES)
    by_comp = {p["component"]: p for p in proposal_pm}

    assert by_comp["end_time"]["kind"] == "time"
    assert by_comp["numflag"]["kind"] == "flag"
    # pm10_mass (3x, termasuk percentile) auto ke sumber pm10_mass
    assert by_comp["pm10_mass"]["status"] == "auto"
    assert by_comp["pm10_mass"]["suggested"] == "pm10_mass"
    # pressure -> pressure (label "Barometric pressure")
    assert by_comp["pressure"]["status"] == "auto"
    assert by_comp["pressure"]["suggested"] == "pressure"
    # temperature -> temperature
    assert by_comp["temperature"]["status"] == "auto"
    print("[2] Fuzzy mapping PM: pm10_mass/pressure/temperature otomatis: OK")

    proposal_oz = template_parser.propose_mapping(oz, converter_core.DATA_SOURCES)
    oz_map = {p["component"]: p for p in proposal_oz}
    assert oz_map["ozone"]["status"] == "auto"
    assert oz_map["ozone"]["suggested"] == "ozone"
    print("[2] Fuzzy mapping Ozon: ozone otomatis: OK")

    # Komponen asing harus tidak dikenali, bukan ditebak
    fake = dict(pm)
    fake["vnames"] = ["end_time of measurement, days",
                      "black_carbon_absorption, 1/Mm",
                      "numflag, no unit"]
    fake["nv"] = 3
    p_fake = template_parser.propose_mapping(fake, converter_core.DATA_SOURCES)
    assert p_fake[1]["status"] in ("confirm", "unmapped"), \
        f"Komponen asing seharusnya tidak auto, dapat {p_fake[1]['status']}"
    print(f"[2] Komponen asing ('black_carbon_absorption') status "
          f"'{p_fake[1]['status']}': OK")

    # ---------- 3. Konversi ozon memakai template unggahan ----------
    mapping = {1: "ozone"}  # vname 1 = ozone -> sumber ozone
    result = converter_core.build_from_template(DB, oz_lines, mapping, 2026)
    st = result["stats"]

    lines = result["content"].split("\r\n")
    nlhead = int(lines[0].split()[0])
    assert nlhead == st["nlhead"], "NLHEAD stat tidak cocok isi berkas"
    assert lines[nlhead - 1].strip() == oz["column_header"].strip(), \
        f"Baris ke-{nlhead} harus judul kolom, dapat: {lines[nlhead - 1]!r}"
    first_data = lines[nlhead].split()
    assert len(first_data) == 1 + oz["nv"], \
        f"Baris data harus {1 + oz['nv']} token, dapat {len(first_data)}"
    assert st["valid"] + st["missing"] + st["invalid"] == st["total_rows"]
    # Nilai harus dari DB (bandingkan dengan mode bawaan pada jam pertama);
    # format desimal boleh beda (mengikuti VMISS template), nilainya harus sama
    legacy = converter_core.convert(DB, "o3", 2026)
    legacy_first = legacy["content"].split("\r\n")[legacy["stats"]["nlhead"]]
    assert abs(float(first_data[2]) - float(legacy_first.split()[2])) < 0.05, \
        f"Nilai ozon berbeda: {first_data[2]} vs {legacy_first.split()[2]}"
    # Metadata station harus milik stasiun, bukan contoh template
    joined = result["content"]
    assert "ID1013R" in joined and "NO0042G" not in joined
    assert "Zeppelin" not in joined
    assert "Bukit Kototabang" in joined
    print(f"[3] Konversi ozon via template: NLHEAD={nlhead}, "
          f"rows={st['total_rows']}, nilai cocok dengan mode bawaan: OK")

    # ---------- 4. Variabel tak terpetakan -> VMISS ----------
    # Template PM: 0=end_time, 1=pressure, 2=temperature, 3=pm10_mass,
    # 4/5=percentile, 6=numflag. Hanya pm10_mass yang dipetakan.
    mapping_partial = {3: "pm10_mass"}
    result2 = converter_core.build_from_template(DB, pm_lines, mapping_partial, 2026)
    lines2 = result2["content"].split("\r\n")
    nlhead2 = int(lines2[0].split()[0])
    first2 = lines2[nlhead2].split()
    assert len(first2) == 1 + pm["nv"], \
        f"Baris data harus {1 + pm['nv']} token, dapat {len(first2)}"
    assert first2[2] == pm["vmiss"][1], \
        f"pressure harus berisi VMISS {pm['vmiss'][1]}, dapat {first2[2]}"
    assert first2[3] == pm["vmiss"][2], \
        f"temperature harus berisi VMISS {pm['vmiss'][2]}, dapat {first2[3]}"
    assert first2[4] != pm["vmiss"][3], "pm10_mass harus berisi nilai riil"
    print(f"[4] Variabel tanpa sumber diisi VMISS "
          f"({first2[2]}, {first2[3]}), pm10 bernilai riil: OK")

    # ---------- 5. Mode bawaan tetap berfungsi ----------
    pm10 = converter_core.convert(DB, "pm10", 2026)
    assert pm10["stats"]["nlhead"] == 84
    assert pm10["stats"]["nv"] == 4
    print(f"[5] Mode cepat PM10: NLHEAD={pm10['stats']['nlhead']}, "
          f"NV={pm10['stats']['nv']}: OK")

    print("\nSEMUA PENGECEKAN LOLOS")


if __name__ == "__main__":
    main()
