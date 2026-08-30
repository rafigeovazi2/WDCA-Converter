"""
app.py - Website Konversi Database GAW -> Format EBAS (WDCA)
=============================================================
Website internal untuk mengotomatisasi konversi data dari database SQLite
(gawdata_full.db) ke format NASA-Ames (.nas) siap upload ke WDCA.

Didukung 3 parameter:
  - PM10  (dari tabel tblpm10, resolusi 1 jam)
  - PM2.5 (dari tabel tblpm25, resolusi 1 jam)
  - Ozon  (dari tabel tblo3_iq, resolusi 1 menit -> diagregasi 1 jam)

CARA MENJALANKAN
----------------
1. Install dependency (sekali saja):
       pip install flask

2. Jalankan:
       python app.py

3. Buka di browser:
       http://127.0.0.1:5000

4. Untuk akses dari komputer lain di LAN:
       http://<IP-komputer-ini>:5000
"""

import os
from datetime import datetime
from flask import Flask, request, render_template, send_file, flash, redirect, url_for

import converter_core

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "gawdata_full.db")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

app = Flask(__name__)
app.secret_key = "miaw67"


@app.route("/", methods=["GET"])
def index():
    # Cek apakah database ada
    db_exists = os.path.isfile(DB_PATH)

    # Ambil daftar tahun yang tersedia di database
    available_years = {}
    if db_exists:
        try:
            available_years = converter_core.get_available_years(DB_PATH)
        except Exception as e:
            flash(f"Gagal membaca database: {e}")

    # Kumpulkan semua tahun unik dari semua parameter
    all_years = set()
    for years in available_years.values():
        all_years.update(years)
    all_years = sorted(all_years)

    return render_template(
        "index.html",
        parameters=converter_core.PARAM_CONFIG,
        db_exists=db_exists,
        db_path=DB_PATH,
        available_years=available_years,
        all_years=all_years,
    )


@app.route("/convert", methods=["POST"])
def convert():
    param_key = request.form.get("parameter", "pm10")
    year = request.form.get("year", "")

    if not year:
        flash("Tahun belum dipilih.")
        return redirect(url_for("index"))

    if param_key not in converter_core.PARAM_CONFIG:
        flash(f"Parameter '{param_key}' tidak dikenali.")
        return redirect(url_for("index"))

    if not os.path.isfile(DB_PATH):
        flash(f"Database tidak ditemukan: {DB_PATH}")
        return redirect(url_for("index"))

    try:
        result = converter_core.convert(DB_PATH, param_key, year)
    except Exception as e:
        flash(f"Gagal memproses: {e}")
        return redirect(url_for("index"))

    # Simpan file output
    out_path = os.path.join(OUTPUT_DIR, result["filename"])
    with open(out_path, "w", newline="") as f:
        f.write(result["content"])

    return render_template(
        "result.html",
        parameter=converter_core.PARAM_CONFIG[param_key]["label"],
        year=year,
        stats=result["stats"],
        download_name=result["filename"],
    )


@app.route("/download/<filename>")
def download(filename):
    path = os.path.join(OUTPUT_DIR, filename)
    if not os.path.isfile(path):
        flash("File tidak ditemukan.")
        return redirect(url_for("index"))
    return send_file(path, as_attachment=True)


if __name__ == "__main__":
    print("=" * 60)
    print("  WDCA Converter - Stasiun GAW Bukit Kototabang")
    print("=" * 60)
    print(f"  Database : {DB_PATH}")
    print(f"  Output   : {OUTPUT_DIR}")
    print(f"  Buka     : http://127.0.0.1:5000")
    print("=" * 60)
    app.run(host="0.0.0.0", port=5000, debug=True)
