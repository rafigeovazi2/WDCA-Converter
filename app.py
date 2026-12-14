"""
app.py - Website Konversi Database GAW -> Format EBAS (WDCA)
=============================================================
Website internal untuk mengkonversi data dari database SQLite
(gawdata_full.db) ke format NASA-Ames (.nas) siap upload ke WDCA.

Dua mode operasi:
1. Mode cepat   : pilih parameter + tahun, sistem memakai struktur bawaan.
2. Mode template: unggah template .nas resmi terbaru dari WDCA, sistem
   mem-parse strukturnya, memetakan variabel template ke kolom database
   (fuzzy matching + konfirmasi staf), lalu menghasilkan berkas yang
   mengikuti template apa pun bentuknya.

CARA MENJALANKAN
----------------
1. pip install flask
2. python app.py
3. Buka http://127.0.0.1:5000
"""

import os
import json
import uuid
from datetime import datetime
from flask import (Flask, request, render_template, send_file, flash,
                   redirect, url_for, session)

import converter_core
import template_parser

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DB_PATH = os.path.join(BASE_DIR, "gawdata_full.db")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
SESSION_DIR = os.path.join(OUTPUT_DIR, "_sessions")
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(SESSION_DIR, exist_ok=True)

app = Flask(__name__)
app.secret_key = "miaw67"
# Batas unggahan (template .nas puluhan KB; 16 MB sudah longgar)
app.config["MAX_CONTENT_LENGTH"] = 16 * 1024 * 1024


def _save_session(payload):
    """Simpan state konversi template ke berkas JSON, kembalikan token."""
    # Bersihkan sesi lama (>24 jam) supaya folder tidak menumpuk
    now = datetime.now().timestamp()
    for fn in os.listdir(SESSION_DIR):
        p = os.path.join(SESSION_DIR, fn)
        try:
            if now - os.path.getmtime(p) > 86400:
                os.remove(p)
        except OSError:
            pass
    token = uuid.uuid4().hex[:16]
    path = os.path.join(SESSION_DIR, f"{token}.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False)
    return token


def _load_session(token):
    # Token divalidasi: hanya hex agar tidak bisa path traversal
    if not token or not all(c in "0123456789abcdef" for c in token):
        return None
    path = os.path.join(SESSION_DIR, f"{token}.json")
    if not os.path.isfile(path):
        return None
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def _delete_session(token):
    if not token or not all(c in "0123456789abcdef" for c in token):
        return
    path = os.path.join(SESSION_DIR, f"{token}.json")
    if os.path.isfile(path):
        os.remove(path)


@app.route("/", methods=["GET"])
def index():
    db_exists = os.path.isfile(DB_PATH)
    available_years = {}
    if db_exists:
        try:
            available_years = converter_core.get_available_years(DB_PATH)
        except Exception as e:
            flash(f"Gagal membaca database: {e}")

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

    template_file = request.files.get("template_file")

    # ---------- Mode cepat (tanpa template) ----------
    if not template_file or template_file.filename == "":
        try:
            result = converter_core.convert(DB_PATH, param_key, year)
        except Exception as e:
            flash(f"Gagal memproses: {e}")
            return redirect(url_for("index"))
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

    # ---------- Mode template ----------
    try:
        lines = template_file.read().decode("utf-8-sig").splitlines()
        parsed = template_parser.parse_template(lines)
    except Exception as e:
        flash(f"Template tidak valid: {e}")
        return redirect(url_for("index"))

    proposal = template_parser.propose_mapping(parsed, converter_core.DATA_SOURCES)

    token = _save_session({"template_lines": lines, "year": year})
    session["tpl_token"] = token

    return render_template(
        "confirm.html",
        proposal=proposal,
        sources=converter_core.DATA_SOURCES,
        year=year,
        token=token,
        template_name=template_file.filename,
        parsed=parsed,
    )


@app.route("/finalize", methods=["POST"])
def finalize():
    token = request.form.get("token", "")
    data = _load_session(token) if token else None
    if data is None:
        flash("Sesi konversi kedaluwarsa, silakan ulangi.")
        return redirect(url_for("index"))

    year = data["year"]
    lines = data["template_lines"]

    # Kumpulkan pilihan mapping dari formulir konfirmasi
    mapping = {}
    for key, value in request.form.items():
        if key.startswith("var_"):
            try:
                idx = int(key[4:])
            except ValueError:
                continue
            mapping[idx] = value if value else ""

    try:
        result = converter_core.build_from_template(
            DB_PATH, lines, mapping, year)
    except Exception as e:
        _delete_session(token)
        flash(f"Gagal memproses: {e}")
        return redirect(url_for("index"))

    out_path = os.path.join(OUTPUT_DIR, result["filename"])
    with open(out_path, "w", newline="") as f:
        f.write(result["content"])

    _delete_session(token)

    return render_template(
        "result.html",
        parameter="Mode Template",
        year=year,
        stats=result["stats"],
        download_name=result["filename"],
    )


@app.route("/download/<filename>")
def download(filename):
    # Cegah path traversal: hanya berkas .nas di dalam OUTPUT_DIR
    if "/" in filename or "\\" in filename or ".." in filename:
        flash("Nama berkas tidak valid.")
        return redirect(url_for("index"))
    path = os.path.realpath(os.path.join(OUTPUT_DIR, filename))
    if not path.startswith(os.path.realpath(OUTPUT_DIR) + os.sep):
        flash("Nama berkas tidak valid.")
        return redirect(url_for("index"))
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
