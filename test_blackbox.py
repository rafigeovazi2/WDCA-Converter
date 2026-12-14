"""
test_blackbox.py - Pengujian Black-Box 10 Skenario Aplikasi Web WDCA Converter
==============================================================================
Menguji aplikasi Flask secara end-to-end memakai app.test_client() tanpa perlu
menjalankan server secara manual. Mencakup 10 skenario pada Tabel 4a artikel
dan Tabel 3.8 proposal TA.

Jalankan: python test_blackbox.py
Output  : ringkasan di terminal + outputs/blackbox_results.json & .md
"""

import io
import json
import os
import re
import sqlite3
import sys
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

import app as web_app
import converter_core
import template_parser

DB_PATH = os.path.join(BASE_DIR, "gawdata_full.db")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

TEST_YEAR = "2021"


def read_bytes(filename):
    with open(os.path.join(BASE_DIR, filename), "rb") as f:
        return f.read()


def extract_token(html):
    m = re.search(r'name="token"\s+value="([0-9a-f]+)"', html)
    return m.group(1) if m else None


def extract_download_name(html):
    m = re.search(r'href="/download/([^"]+)"', html)
    return m.group(1) if m else None


def run_all_scenarios():
    web_app.app.config["TESTING"] = True
    client = web_app.app.test_client()
    results = []
    created_files = []

    def record(no, modul, skenario, expected, actual, passed):
        results.append({
            "no": no,
            "modul": modul,
            "skenario": skenario,
            "expected": expected,
            "actual": actual,
            "status": "Lolos" if passed else "Gagal",
        })
        tag = "PASS" if passed else "FAIL"
        print(f"[{tag}] #{no:02d} ({modul}) {skenario}")
        print(f"       Aktual: {actual}")

    # ------------------------------------------------------------------
    # Skenario 1: Parsing template valid (FFI 1001)
    # ------------------------------------------------------------------
    pm_bytes = read_bytes("Template_PM.nas")
    resp = client.post(
        "/convert",
        data={
            "parameter": "pm10",
            "year": TEST_YEAR,
            "template_file": (io.BytesIO(pm_bytes), "Template_PM.nas"),
        },
        content_type="multipart/form-data",
    )
    html1 = resp.get_data(as_text=True)
    tok1 = extract_token(html1)
    ok1 = (
        resp.status_code == 200
        and "Konfirmasi Pemetaan Variabel" in html1
        and "<b>NV:</b> 7" in html1
        and tok1 is not None
    )
    record(
        1, "Parsing", "Mengunggah template valid (FFI 1001)",
        "Struktur terparse, halaman konfirmasi tampil",
        f"HTTP {resp.status_code}, NV=7 terparse, halaman konfirmasi tampil (token={tok1})",
        ok1,
    )
    if tok1:
        web_app._delete_session(tok1)

    # ------------------------------------------------------------------
    # Skenario 2: Parsing berkas bukan NASA-Ames atau FFI selain 1001
    # ------------------------------------------------------------------
    bad_ffi = pm_bytes.decode("utf-8-sig").replace("84 1001", "84 2010", 1).encode("utf-8")
    resp2a = client.post(
        "/convert",
        data={
            "parameter": "pm10",
            "year": TEST_YEAR,
            "template_file": (io.BytesIO(bad_ffi), "bad_ffi.nas"),
        },
        content_type="multipart/form-data",
        follow_redirects=True,
    )
    html2a = resp2a.get_data(as_text=True)
    resp2b = client.post(
        "/convert",
        data={
            "parameter": "pm10",
            "year": TEST_YEAR,
            "template_file": (io.BytesIO(b"bukan berkas nasa ames\n"), "invalid.nas"),
        },
        content_type="multipart/form-data",
        follow_redirects=True,
    )
    html2b = resp2b.get_data(as_text=True)
    ok2 = ("Template tidak valid" in html2a and "2010" in html2a) and ("Template tidak valid" in html2b)
    record(
        2, "Parsing", "Mengunggah berkas bukan NASA-Ames atau FFI selain 1001",
        "Sistem menolak dengan pesan galat yang jelas",
        "Ditolak dengan pesan flash 'Template tidak valid' untuk FFI 2010 dan berkas non-NASA-Ames",
        ok2,
    )

    # ------------------------------------------------------------------
    # Skenario 3: Template dengan jumlah token VMISS tidak sama dengan NV
    # ------------------------------------------------------------------
    pm_lines = pm_bytes.decode("utf-8-sig").splitlines()
    bad_vmiss_lines = list(pm_lines)
    bad_vmiss_lines[11] = "9999.999999 9999.99"  # hanya 2 token, padahal NV=7
    bad_vmiss = ("\r\n".join(bad_vmiss_lines) + "\r\n").encode("utf-8")
    resp3 = client.post(
        "/convert",
        data={
            "parameter": "pm10",
            "year": TEST_YEAR,
            "template_file": (io.BytesIO(bad_vmiss), "bad_vmiss.nas"),
        },
        content_type="multipart/form-data",
        follow_redirects=True,
    )
    html3 = resp3.get_data(as_text=True)
    ok3 = "Template tidak valid" in html3 and "VMISS" in html3
    record(
        3, "Parsing", "Template dengan jumlah token VMISS tidak sama dengan NV",
        "Sistem menolak dengan pesan galat yang jelas",
        "Ditolak dengan pesan flash ketidakcocokan jumlah token VMISS (2) vs NV (7)",
        ok3,
    )

    # ------------------------------------------------------------------
    # Skenario 4: Pemetaan variabel umum (pm10_mass, ozone, pressure)
    # ------------------------------------------------------------------
    parsed_pm = template_parser.parse_template(pm_lines)
    prop_pm = template_parser.propose_mapping(parsed_pm, converter_core.DATA_SOURCES)
    oz_lines = read_bytes("Template_Ozone.nas").decode("utf-8-sig").splitlines()
    parsed_oz = template_parser.parse_template(oz_lines)
    prop_oz = template_parser.propose_mapping(parsed_oz, converter_core.DATA_SOURCES)
    by_pm = {p["component"]: p for p in prop_pm}
    by_oz = {p["component"]: p for p in prop_oz}
    ok4 = (
        by_pm["pm10_mass"]["status"] == "auto" and by_pm["pm10_mass"]["suggested"] == "pm10_mass"
        and by_pm["pressure"]["status"] == "auto" and by_pm["pressure"]["suggested"] == "pressure"
        and by_oz["ozone"]["status"] == "auto" and by_oz["ozone"]["suggested"] == "ozone"
    )
    record(
        4, "Pemetaan", "Variabel umum (pm10_mass, ozone, pressure)",
        "Terpetakan otomatis dengan skor tinggi",
        (
            f"pm10_mass={by_pm['pm10_mass']['candidates'][0]['score']}, "
            f"pressure={by_pm['pressure']['candidates'][0]['score']}, "
            f"ozone={by_oz['ozone']['candidates'][0]['score']} (semua otomatis)"
        ),
        ok4,
    )

    # ------------------------------------------------------------------
    # Skenario 5: Pemetaan variabel asing (black_carbon_absorption)
    # ------------------------------------------------------------------
    foreign_lines = list(oz_lines)
    foreign_lines[13] = "black_carbon_absorption, 1/Mm"
    resp5 = client.post(
        "/convert",
        data={
            "parameter": "o3",
            "year": TEST_YEAR,
            "template_file": (io.BytesIO(("\r\n".join(foreign_lines) + "\r\n").encode("utf-8")), "foreign.nas"),
        },
        content_type="multipart/form-data",
    )
    html5 = resp5.get_data(as_text=True)
    tok5 = extract_token(html5)
    parsed_f = template_parser.parse_template(foreign_lines)
    prop_f = template_parser.propose_mapping(parsed_f, converter_core.DATA_SOURCES)
    var_f = prop_f[1]
    badge_text = "perlu konfirmasi" if var_f["status"] == "confirm" else "tidak dikenali"
    top_f = var_f["candidates"][0]["score"] if var_f["candidates"] else 0.0
    ok5 = (
        resp5.status_code == 200
        and var_f["status"] in ("confirm", "unmapped")
        and var_f["suggested"] == ""
        and badge_text in html5
    )
    record(
        5, "Pemetaan", "Variabel asing (black_carbon_absorption)",
        "Tidak terpetakan otomatis, tampil untuk diputuskan staf",
        f"Status='{var_f['status']}' (skor maks {top_f}), tidak dipetakan otomatis, tampil badge '{badge_text}' di UI",
        ok5,
    )
    if tok5:
        web_app._delete_session(tok5)

    # ------------------------------------------------------------------
    # Skenario 6: Generasi berkas dengan pemetaan lengkap (Template Ozon 2021)
    # ------------------------------------------------------------------
    oz_bytes = read_bytes("Template_Ozone.nas")
    resp6a = client.post(
        "/convert",
        data={
            "parameter": "o3",
            "year": TEST_YEAR,
            "template_file": (io.BytesIO(oz_bytes), "Template_Ozone.nas"),
        },
        content_type="multipart/form-data",
    )
    tok6 = extract_token(resp6a.get_data(as_text=True))
    resp6b = client.post("/finalize", data={"token": tok6, "var_1": "ozone"})
    html6 = resp6b.get_data(as_text=True)
    dl6 = extract_download_name(html6)
    out6_path = os.path.join(OUTPUT_DIR, dl6) if dl6 else ""
    ok6 = False
    actual6 = "Gagal membuat berkas"
    if resp6b.status_code == 200 and dl6 and os.path.isfile(out6_path):
        created_files.append(out6_path)
        with open(out6_path, "rb") as f:
            raw6 = f.read()
        text6 = raw6.decode("utf-8")
        lines6 = text6.split("\r\n")
        nlhead6 = int(lines6[0].split()[0])
        nncoml6 = int(lines6[13 + 3].strip())
        data_rows6 = [ln for ln in lines6[nlhead6:] if ln.strip()]
        first_toks6 = data_rows6[0].split()
        ok6 = (
            b"\r\n" in raw6
            and nlhead6 == 87
            and nncoml6 == 70
            and len(data_rows6) == 8760
            and len(first_toks6) == 4
            and lines6[nlhead6 - 1].strip() == parsed_oz["column_header"].strip()
            and "NO0042G" not in text6
            and "ID1013R" in text6
        )
        actual6 = (
            f"Berkas {dl6}: NLHEAD={nlhead6}, NNCOML={nncoml6}, NV=3, "
            f"baris={len(data_rows6)}, CRLF valid, metadata stasiun ID1013R"
        )
    record(
        6, "Generasi", "Konversi dengan pemetaan lengkap",
        "Berkas mengikuti struktur template, NLHEAD dan NNCOML konsisten",
        actual6,
        ok6,
    )

    # ------------------------------------------------------------------
    # Skenario 7: Generasi dengan sebagian variabel dikosongkan
    # ------------------------------------------------------------------
    resp7a = client.post(
        "/convert",
        data={
            "parameter": "pm10",
            "year": TEST_YEAR,
            "template_file": (io.BytesIO(pm_bytes), "Template_PM.nas"),
        },
        content_type="multipart/form-data",
    )
    tok7 = extract_token(resp7a.get_data(as_text=True))
    # Hanya var_3 (pm10_mass mean) dipetakan; var_1,2,4,5 dikosongkan
    resp7b = client.post(
        "/finalize",
        data={"token": tok7, "var_1": "", "var_2": "", "var_3": "pm10_mass", "var_4": "", "var_5": ""},
    )
    html7 = resp7b.get_data(as_text=True)
    dl7 = extract_download_name(html7)
    out7_path = os.path.join(OUTPUT_DIR, dl7) if dl7 else ""
    ok7 = False
    actual7 = "Gagal membuat berkas parsial"
    if resp7b.status_code == 200 and dl7 and os.path.isfile(out7_path):
        created_files.append(out7_path)
        with open(out7_path, encoding="utf-8") as f:
            lines7 = f.read().splitlines()
        nlhead7 = int(lines7[0].split()[0])
        first7 = lines7[nlhead7].split()
        ok7 = (
            len(first7) == 8
            and first7[2] == parsed_pm["vmiss"][1]
            and first7[3] == parsed_pm["vmiss"][2]
            and first7[4] != parsed_pm["vmiss"][3]
            and first7[5] == parsed_pm["vmiss"][4]
            and first7[6] == parsed_pm["vmiss"][5]
        )
        actual7 = (
            f"Variabel kosong terisi VMISS ({first7[2]}, {first7[3]}, {first7[5]}), "
            f"pm10_mass bernilai {first7[4]}, proses sukses"
        )
    record(
        7, "Generasi", "Konversi dengan sebagian variabel dikosongkan",
        "Variabel kosong berisi token VMISS, proses tidak gagal",
        actual7,
        ok7,
    )

    # ------------------------------------------------------------------
    # Skenario 8: Template meminta suhu dalam Kelvin (konversi C ke K)
    # ------------------------------------------------------------------
    resp8a = client.post(
        "/convert",
        data={
            "parameter": "pm10",
            "year": TEST_YEAR,
            "template_file": (io.BytesIO(pm_bytes), "Template_PM.nas"),
        },
        content_type="multipart/form-data",
    )
    tok8 = extract_token(resp8a.get_data(as_text=True))
    resp8b = client.post(
        "/finalize",
        data={
            "token": tok8,
            "var_1": "pressure",
            "var_2": "temperature",
            "var_3": "pm10_mass",
            "var_4": "",
            "var_5": "",
        },
    )
    html8 = resp8b.get_data(as_text=True)
    dl8 = extract_download_name(html8)
    out8_path = os.path.join(OUTPUT_DIR, dl8) if dl8 else ""
    ok8 = False
    actual8 = "Gagal verifikasi konversi Kelvin"
    if resp8b.status_code == 200 and dl8 and os.path.isfile(out8_path):
        created_files.append(out8_path)
        conn = sqlite3.connect(f"file:{DB_PATH}?mode=ro", uri=True)
        db_at = conn.execute(
            "SELECT AT FROM tblpm10 WHERE dtm = ?", (f"{TEST_YEAR}-01-01 00:00:00",)
        ).fetchone()[0]
        conn.close()
        expected_k = float(db_at) + 273.15
        with open(out8_path, encoding="utf-8") as f:
            lines8 = f.read().splitlines()
        nlhead8 = int(lines8[0].split()[0])
        out_k = float(lines8[nlhead8].split()[3])
        diff_k = abs(out_k - expected_k)
        ok8 = diff_k < 0.011
        actual8 = f"AT DB={float(db_at):.2f} degC -> keluaran={out_k:.2f} K (expected {expected_k:.2f} K, selisih={diff_k:.4f})"
    record(
        8, "Generasi", "Template meminta suhu dalam Kelvin",
        "Nilai suhu dikonversi dari Celsius dengan benar",
        actual8,
        ok8,
    )

    # ------------------------------------------------------------------
    # Skenario 9: Mode cepat (tanpa unggah template)
    # ------------------------------------------------------------------
    resp9 = client.post(
        "/convert",
        data={"parameter": "pm10", "year": TEST_YEAR},
        content_type="multipart/form-data",
    )
    html9 = resp9.get_data(as_text=True)
    dl9 = extract_download_name(html9)
    out9_path = os.path.join(OUTPUT_DIR, dl9) if dl9 else ""
    ok9 = False
    actual9 = "Gagal mode cepat"
    if resp9.status_code == 200 and dl9 and os.path.isfile(out9_path):
        created_files.append(out9_path)
        with open(out9_path, encoding="utf-8") as f:
            lines9 = f.read().splitlines()
        nlhead9 = int(lines9[0].split()[0])
        nv9 = int(lines9[9].strip())
        ok9 = nlhead9 == 84 and nv9 == 4 and len(lines9[nlhead9:]) == 8760
        actual9 = f"Mode cepat PM10 {TEST_YEAR}: NLHEAD={nlhead9}, NV={nv9}, baris={len(lines9[nlhead9:])}"
    record(
        9, "Mode cepat", "Konversi tanpa template",
        "Berkas mengikuti struktur bawaan",
        actual9,
        ok9,
    )

    # ------------------------------------------------------------------
    # Skenario 10: Keamanan path traversal (download & finalize token)
    # ------------------------------------------------------------------
    resp10a = client.get("/download/..%2Fapp.py", follow_redirects=True)
    html10a = resp10a.get_data(as_text=True)
    resp10b = client.get("/download/..\\app.py", follow_redirects=True)
    html10b = resp10b.get_data(as_text=True)
    resp10c = client.post("/finalize", data={"token": "../../app"}, follow_redirects=True)
    html10c = resp10c.get_data(as_text=True)
    ok10 = (
        "app = Flask" not in html10a
        and "app = Flask" not in html10b
        and ("tidak valid" in html10a.lower() or resp10a.status_code in (400, 404))
        and "tidak valid" in html10b.lower()
        and "kedaluwarsa" in html10c.lower()
    )
    record(
        10, "Keamanan", "Permintaan unduhan dengan pola path traversal dan token ilegal",
        "Permintaan ditolak",
        "Path traversal pada /download dan token ilegal pada /finalize seluruhnya ditolak tanpa bocor file",
        ok10,
    )

    # Bersihkan berkas .nas sementara hasil uji agar folder outputs/ tetap bersih
    for p in created_files:
        try:
            os.remove(p)
        except OSError:
            pass

    return results


def save_reports(results):
    passed = sum(1 for r in results if r["status"] == "Lolos")
    total = len(results)
    summary = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "test_year": TEST_YEAR,
        "passed": passed,
        "total": total,
        "scenarios": results,
    }
    json_path = os.path.join(OUTPUT_DIR, "blackbox_results.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)

    md_lines = [
        "# Hasil Pengujian Black-Box (10 Skenario)",
        "",
        f"Waktu eksekusi: {summary['timestamp']} | Tahun uji: {TEST_YEAR} | Ringkasan: **{passed}/{total} lolos**",
        "",
        "| No | Modul | Skenario | Hasil Diharapkan | Hasil Aktual | Status |",
        "|---|---|---|---|---|---|",
    ]
    for r in results:
        md_lines.append(
            f"| {r['no']} | {r['modul']} | {r['skenario']} | {r['expected']} | {r['actual']} | {r['status']} |"
        )
    md_path = os.path.join(OUTPUT_DIR, "blackbox_results.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(md_lines) + "\n")
    print(f"\nRingkasan: {passed}/{total} skenario lolos.")
    print(f"Laporan tersimpan di: {json_path} dan {md_path}")
    return passed == total


if __name__ == "__main__":
    res = run_all_scenarios()
    ok = save_reports(res)
    sys.exit(0 if ok else 1)
