"""
test_synthetic_templates.py - Pengujian Template Sintetis untuk Fuzzy Matching
==============================================================================
Menguji robustness metode fuzzy matching dengan 6 template sintetis yang
masing-masing menguji aspek berbeda dari sistem pemetaan variabel.

Metodologi pengujian mengacu pada praktik standar software testing:
- Equivalence Partitioning (EP)
- Boundary Value Analysis (BVA)
- Error Guessing
- Robustness Testing

Jalankan: python test_synthetic_templates.py
"""

import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import template_parser
import converter_core

REGISTRY = converter_core.DATA_SOURCES
TEMPLATE_DIR = os.path.join(os.path.dirname(__file__), "test_templates")


def load_template(name):
    path = os.path.join(TEMPLATE_DIR, name)
    with open(path, encoding="utf-8-sig") as f:
        return f.read().splitlines()


def run_test(name, lines, expected):
    """Jalankan satu skenario pengujian dan validasi hasilnya.

    expected: dict {component_name: expected_status} dimana status =
        'auto'    -> harus terpetakan otomatis (score >= 0.75)
        'confirm' -> harus butuh konfirmasi staf (0.40 <= score < 0.75)
        'unmapped'-> harus gagal dipetakan (score < 0.40)
        'skip'    -> variabel waktu/flag, dilewati otomatis
    """
    parsed = template_parser.parse_template(lines)
    proposal = template_parser.propose_mapping(parsed, REGISTRY)

    print(f"\n{'='*70}")
    print(f"  TEST: {name}")
    print(f"  NV={parsed['nv']}, Variabel: {len(proposal)}")
    print(f"{'='*70}")

    all_pass = True
    for p in proposal:
        comp = p.get("component", "?")
        status = p["status"]
        suggested = p.get("suggested", "")
        candidates = p.get("candidates", [])
        top_score = candidates[0]["score"] if candidates else 0.0

        # Cari expected status
        exp = expected.get(comp)
        if exp is None:
            # Coba cari by vname
            exp = expected.get(p["vname"].split(",")[0].strip())

        match = "?" if exp is None else ("PASS" if status == exp else "FAIL")
        if match == "FAIL":
            all_pass = False

        icon = {"PASS": "v", "FAIL": "X", "?": "?"}[match]

        print(f"  [{icon}] {comp:30s} -> status={status:8s} "
              f"suggested={suggested:20s} top_score={top_score:.4f} "
              f"(expected={exp})")

        if candidates:
            for c in candidates[:3]:
                print(f"        candidate: {c['key']:20s} score={c['score']:.4f} "
                      f"table={c.get('table','?')}.{c.get('column','?')}")

    result = "ALL PASSED" if all_pass else "SOME FAILED"
    print(f"\n  Hasil: {result}")
    return all_pass


def test_1_reordered():
    """Template 1: Variabel PM sama, urutan diubah.

    Menguji: Fuzzy matching harus TIDAK terpengaruh urutan variabel.
    Teknik: Equivalence Partitioning - kelas ekuivalen "urutan berbeda,
            konten sama" harus menghasilkan output identik.
    """
    lines = load_template("Template_Reordered.nas")
    return run_test("Template Reordered (urutan variabel diubah)", lines, {
        "end_time":  "skip",
        "pm10_mass": "auto",  # ketiga kemunculan harus auto
        "pressure":  "auto",
        "temperature": "auto",
        "numflag":   "skip",
    })


def test_2_renamed():
    """Template 2: Variabel menggunakan nama alternatif (sinonim).

    Menguji: Tabel SYNONYMS dan fuzzy matching token overlap.
    Teknik: Equivalence Partitioning - kelas "nama berbeda, entitas sama".
            Error Guessing - nama yang mungkin ditulis pengguna di dunia nyata.
    """
    lines = load_template("Template_Renamed.nas")
    return run_test("Template Renamed (nama alternatif/sinonim)", lines, {
        "end_time":             "skip",
        "barometric_pressure":  "auto",   # ada di SYNONYMS -> pressure
        "air_temperature":      "auto",   # ada di SYNONYMS -> temperature
        "particulate_matter_10":"auto",   # ada di SYNONYMS -> pm10_mass
        "numflag":              "skip",
    })


def test_3_mixed():
    """Template 3: Campuran variabel yang ada dan tidak ada di database.

    Menguji: Sistem harus auto-map yang dikenal, unmapped yang tidak dikenal.
    Teknik: Boundary Value Analysis - batas antara "ada di registry" dan
            "tidak ada". Error Guessing - variabel atmosferik yang masuk akal
            tapi tidak ada di database stasiun ini.
    """
    lines = load_template("Template_MixedKnownUnknown.nas")
    return run_test("Template Mixed Known/Unknown", lines, {
        "end_time":        "skip",
        "pm10_mass":       "auto",     # ada di registry
        "black_carbon":    "unmapped", # tidak ada di registry, skor rendah
        "sulfur_dioxide":  "unmapped", # tidak ada di registry, skor rendah
        "numflag":         "skip",
    })


def test_4_minimal():
    """Template 4: Hanya end_time + numflag, TANPA variabel data.

    Menguji: Edge case - template tanpa variabel data yang bisa dipetakan.
    Teknik: Boundary Value Analysis - NV minimum (2, hanya waktu+flag).
            Robustness Testing - sistem harus parse tanpa crash.
    """
    lines = load_template("Template_Minimal.nas")
    return run_test("Template Minimal (NV=2, tanpa data)", lines, {
        "end_time": "skip",
        "numflag":  "skip",
    })


def test_5_maximum():
    """Template 5: Semua variabel registry digabung dalam satu template (NV=9).

    Menguji: Kapasitas maksimum - semua sumber data dipetakan sekaligus.
    Teknik: Boundary Value Analysis - NV maksimum yang didukung.
            Stress Testing - apakah fuzzy matching tetap akurat dengan
            banyak kandidat.
    """
    lines = load_template("Template_Maximum.nas")
    return run_test("Template Maximum (NV=9, semua variabel)", lines, {
        "end_time":          "skip",
        "pm10_mass":         "auto",
        "ozone":             "auto",
        "pressure":          "auto",
        "temperature":       "auto",
        "relative_humidity": "auto",
        "wind_speed":        "auto",
        "wind_direction":    "auto",
        "numflag":           "skip",
    })


def test_6_foreign_lang():
    """Template 6: Nama variabel dalam bahasa Indonesia (non-standar).

    Menguji: Batas kemampuan fuzzy matching - nama yang TIDAK ada di
             tabel sinonim dan TIDAK mirip secara leksikografis.
    Teknik: Error Guessing - staf mungkin menulis nama dalam bahasa lokal.
            Robustness Testing - sistem harus graceful degradation (confirm
            atau unmapped), BUKAN crash.

    Catatan: "konsentrasi_ozon" mungkin match "ozone" via token "ozon"
    yang ada di SYNONYMS. Ini menguji KEDALAMAN fuzzy matching.
    """
    lines = load_template("Template_ForeignLang.nas")
    return run_test("Template Foreign Language (bahasa Indonesia)", lines, {
        "end_time":          "skip",
        "tekanan_udara":     "unmapped",  # tidak ada sinonim, skor rendah
        "suhu_lingkungan":   "unmapped",  # tidak ada sinonim, skor rendah
        "konsentrasi_ozon":  "confirm",   # partial token "ozon" ada di SYNONYMS
        "numflag":           "skip",
    })


def test_similarity_scores():
    """Unit test langsung pada fungsi similarity() untuk edge cases.

    Menguji skor kemiripan di sekitar threshold AUTO (0.75) dan CONFIRM (0.40).
    Teknik: Boundary Value Analysis pada threshold.
    """
    print(f"\n{'='*70}")
    print(f"  TEST: Similarity Score Boundary Values")
    print(f"{'='*70}")

    cases = [
        # (a, b, min_expected, max_expected, description)
        ("pm10_mass", "pm10_mass", 1.0, 1.0, "exact match"),
        ("barometric_pressure", "pressure", 0.90, 1.0, "synonym match"),
        ("o3", "ozone", 0.90, 1.0, "synonym match"),
        ("pm10", "pm10_mass", 0.90, 1.0, "synonym match"),
        ("particulate_matter_10", "pm10_mass", 0.90, 1.0, "synonym match"),
        ("ozone_concentration", "ozone", 0.40, 0.90, "partial token match"),
        ("tekanan_udara", "pressure", 0.0, 0.40, "foreign, no match"),
        ("suhu_lingkungan", "temperature", 0.0, 0.40, "foreign, no match"),
        ("black_carbon", "pm10_mass", 0.0, 0.40, "unrelated variable"),
        ("sulfur_dioxide", "ozone", 0.0, 0.40, "unrelated variable"),
        ("wind_speed", "wind_direction", 0.40, 0.80, "shared token 'wind'"),
        ("relative_humidity", "humidity", 0.40, 1.0, "substring overlap"),
    ]

    all_pass = True
    for a, b, lo, hi, desc in cases:
        score = template_parser.similarity(a, b)
        ok = lo <= score <= hi
        if not ok:
            all_pass = False
        icon = "v" if ok else "X"
        print(f"  [{icon}] similarity({a:30s}, {b:20s}) = {score:.4f}  "
              f"expected [{lo:.2f}, {hi:.2f}]  ({desc})")

    result = "ALL PASSED" if all_pass else "SOME FAILED"
    print(f"\n  Hasil: {result}")
    return all_pass


def test_extract_component_edge_cases():
    """Unit test pada extract_component untuk berbagai format VNAME.

    Teknik: Equivalence Partitioning pada format string VNAME.
    """
    print(f"\n{'='*70}")
    print(f"  TEST: extract_component Edge Cases")
    print(f"{'='*70}")

    cases = [
        ("pm10_mass, ug/m3, Method ref=xxx", "pm10_mass"),
        ("end_time of measurement, days from the file reference point", None),
        ("numflag, no unit", None),
        ("numflag", None),
        ("ozone, nmol/mol", "ozone"),
        ("tekanan_udara, hPa, Location=instrument internal", "tekanan_udara"),
        ("black_carbon, ug/m3, Measurement uncertainty=15%", "black_carbon"),
        ("relative_humidity, %", "relative_humidity"),
    ]

    all_pass = True
    for vname, expected in cases:
        result = template_parser.extract_component(vname)
        ok = result == expected
        if not ok:
            all_pass = False
        icon = "v" if ok else "X"
        print(f"  [{icon}] extract_component({vname[:50]:50s}) = {str(result):20s} "
              f"(expected {expected})")

    result_str = "ALL PASSED" if all_pass else "SOME FAILED"
    print(f"\n  Hasil: {result_str}")
    return all_pass


def main():
    print("=" * 70)
    print("  PENGUJIAN TEMPLATE SINTETIS - FUZZY MATCHING ROBUSTNESS")
    print("  6 Template + 2 Unit Test Boundary Value")
    print("=" * 70)

    results = {}
    results["1. Reordered"]    = test_1_reordered()
    results["2. Renamed"]      = test_2_renamed()
    results["3. Mixed"]        = test_3_mixed()
    results["4. Minimal"]      = test_4_minimal()
    results["5. Maximum"]      = test_5_maximum()
    results["6. Foreign Lang"] = test_6_foreign_lang()
    results["7. Similarity BVA"] = test_similarity_scores()
    results["8. Extract Component"] = test_extract_component_edge_cases()

    print(f"\n\n{'='*70}")
    print(f"  RINGKASAN HASIL")
    print(f"{'='*70}")
    total = len(results)
    passed = sum(1 for v in results.values() if v)
    for name, ok in results.items():
        icon = "v" if ok else "X"
        print(f"  [{icon}] {name}")
    print(f"\n  Total: {passed}/{total} test suite passed")

    if passed < total:
        print("\n  Catatan: Kegagalan pada test tertentu mungkin menunjukkan")
        print("  bahwa threshold atau tabel SYNONYMS perlu disesuaikan.")
        print("  Periksa skor aktual vs expected untuk menentukan tindakan.")

    return 0 if passed == total else 1


if __name__ == "__main__":
    sys.exit(main())
