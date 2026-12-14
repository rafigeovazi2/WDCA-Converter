"""
experiment_mapping.py - Eksperimen Kuantitatif Pemetaan Variabel Fuzzy Matching
===============================================================================
Menjalankan evaluasi lengkap untuk artikel dan laporan tugas akhir:
  1. Sweep ambang T_auto (0.40 .. 0.95, langkah 0.05; T_confirm = 0.40)
     pada dataset internal (2 template resmi + 6 sintetis) dan benchmark
     eksternal (111 item dari EBAS, CF Standard Names v96, US EPA AQS).
  2. Studi ablasi 6 varian: exact_only, exact_syn (baseline), sm_only,
     jaccard_only, max_sm_j_nosyn, dan full (diverifikasi identik dengan
     template_parser.score_candidates).
  3. Interval kepercayaan 95% (Wilson untuk Presisi/Recall; Bootstrap
     1000 resample seed=42 untuk F1), beban konfirmasi, candidate-hit rate
     zona confirm, dan False Positive Rate (FPR) pada kasus negatif.
  4. Pengukuran waktu pemetaan, waktu konversi tahun 2021, verifikasi
     kesetaraan mode template vs mode cepat, dan pencatatan lingkungan
     (versi Python, Flask, SHA-256 template resmi).
  5. Ekspor tabel Markdown + JSON + 3 grafik PNG (jika matplotlib ada)
     ke folder outputs/.

Jalankan:
  python experiment_mapping.py              (lengkap termasuk konversi DB 2021)
  python experiment_mapping.py --skip-db    (hanya eksperimen pemetaan, cepat)
"""

import argparse
import csv
import difflib
import hashlib
import importlib.metadata
import json
import math
import os
import platform
import random
import statistics
import sys
import time
from datetime import datetime

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, BASE_DIR)

import converter_core
import template_parser

REGISTRY = converter_core.DATA_SOURCES
DB_PATH = os.path.join(BASE_DIR, "gawdata_full.db")
BENCHMARK_CSV = os.path.join(BASE_DIR, "benchmark_external.csv")
OUTPUT_DIR = os.path.join(BASE_DIR, "outputs")
os.makedirs(OUTPUT_DIR, exist_ok=True)

THRESHOLDS = [round(0.40 + 0.05 * i, 2) for i in range(12)]  # 0.40 .. 0.95
T_CONFIRM = 0.40


# =============================================================================
# 1. PEMUATAN DATASET INTERNAL & EKSTERNAL
# =============================================================================
# Kunci jawaban komponen internal (komponen -> kunci registry atau None).
# Catatan transparansi: pada Template_PM & Template_Reordered & Template_Renamed,
# dua kolom persentil (15.87 dan 84.13) memakai komponen 'pm10_mass' dengan
# kualifier 'Statistics=percentile:...'. Evaluasi internal dilaporkan dalam
# dua sudut pandang: (a) component-level (menguji pemetaan nama komponen saja)
# dan (b) strict-semantic (menganggap kolom persentil tidak punya sumber mean).
INTERNAL_COMPONENT_GOLD = {
    "pm10_mass": "pm10_mass",
    "particulate_matter_10": "pm10_mass",
    "pm25_mass": "pm25_mass",
    "ozone": "ozone",
    "konsentrasi_ozon": "ozone",
    "pressure": "pressure",
    "barometric_pressure": "pressure",
    "tekanan_udara": "pressure",
    "temperature": "temperature",
    "air_temperature": "temperature",
    "suhu_lingkungan": "temperature",
    "relative_humidity": "relative_humidity",
    "wind_speed": "wind_speed",
    "wind_direction": "wind_direction",
    "black_carbon": None,
    "sulfur_dioxide": None,
}


def load_internal_datasets():
    """Muat seluruh variabel data dari 2 template resmi dan 6 template sintetis."""
    official_files = [
        ("official", os.path.join(BASE_DIR, "Template_PM.nas")),
        ("official", os.path.join(BASE_DIR, "Template_Ozone.nas")),
    ]
    synth_dir = os.path.join(BASE_DIR, "test_templates")
    synth_files = [
        ("synthetic", os.path.join(synth_dir, fn))
        for fn in sorted(os.listdir(synth_dir))
        if fn.endswith(".nas")
    ]

    items = []
    for group, path in official_files + synth_files:
        fname = os.path.basename(path)
        with open(path, encoding="utf-8-sig") as f:
            lines = f.read().splitlines()
        parsed = template_parser.parse_template(lines)
        for idx, vname in enumerate(parsed["vnames"]):
            comp = template_parser.extract_component(vname)
            if comp is None:
                continue
            unit = template_parser.extract_unit(vname)
            comp_gold = INTERNAL_COMPONENT_GOLD[comp]
            is_percentile = "percentile" in vname.lower()
            strict_gold = None if is_percentile else comp_gold
            norm = template_parser.normalize(comp)
            in_dict = (norm in REGISTRY) or (norm in template_parser.SYNONYMS)
            items.append({
                "group": group,
                "source": fname,
                "ref_id": f"{fname}:var_{idx}",
                "raw_name": comp,
                "raw_unit": unit,
                "vname": vname,
                "gold_key": comp_gold,
                "strict_gold_key": strict_gold,
                "is_percentile": is_percentile,
                "in_dict": in_dict,
            })
    return items


def load_external_benchmark(csv_path=BENCHMARK_CSV):
    """Muat 111 item benchmark eksternal (EBAS, CF v96, EPA AQS) dari CSV."""
    items = []
    with open(csv_path, encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        for row in reader:
            gold = row["gold_key"].strip() or None
            norm = template_parser.normalize(row["raw_name"])
            in_dict = (norm in REGISTRY) or (norm in template_parser.SYNONYMS)
            items.append({
                "group": "external",
                "source": row["source"].strip(),
                "ref_id": row["ref_id"].strip(),
                "raw_name": row["raw_name"].strip(),
                "raw_unit": row["raw_unit"].strip(),
                "gold_key": gold,
                "strict_gold_key": gold,
                "is_percentile": False,
                "in_dict": in_dict,
            })
    return items


# =============================================================================
# 2. VARIAN SCORER UNTUK STUDI ABLASI
# =============================================================================
def _pair_sim(a, b, mode):
    """Hitung kemiripan pasangan (a, b) sesuai mode ablasi."""
    na, nb = template_parser.normalize(a), template_parser.normalize(b)
    if not na or not nb:
        return 0.0
    if na == nb:
        return 1.0

    if mode == "exact_only":
        return 0.0

    use_syn = mode in ("exact_syn", "full")
    if use_syn:
        sa = template_parser.SYNONYMS.get(na, na)
        sb = template_parser.SYNONYMS.get(nb, nb)
        if sa == sb:
            return 0.95
        na, nb = sa, sb

    if mode == "exact_syn":
        return 0.0

    seq = difflib.SequenceMatcher(None, na, nb).ratio()
    ta, tb = set(na.split("_")), set(nb.split("_"))
    jaccard = len(ta & tb) / max(len(ta | tb), 1)

    if mode == "sm_only":
        return seq
    if mode == "jaccard_only":
        return jaccard
    return max(seq, jaccard)


def score_variant(component, unit, registry, mode):
    """Skor seluruh kunci registry untuk satu komponen pada mode tertentu."""
    if mode == "full":
        # Panggil fungsi produksi secara langsung dan verifikasi kesesuaian
        prod = template_parser.score_candidates(component, unit, registry)
        reimpl = _score_custom(component, unit, registry, "full", use_label=True, use_unit=True)
        assert prod == reimpl, f"Ketidaksesuaian scorer full pada {component}: {prod} vs {reimpl}"
        return prod
    if mode in ("exact_only", "exact_syn"):
        return _score_custom(component, unit, registry, mode, use_label=False, use_unit=False)
    return _score_custom(component, unit, registry, mode, use_label=True, use_unit=True)


def _score_custom(component, unit, registry, mode, use_label=True, use_unit=True):
    scored = []
    unit_norm = template_parser.normalize(unit)
    for key, src in registry.items():
        s = _pair_sim(component, key, mode)
        if use_label and src.get("label"):
            s = max(s, _pair_sim(component, src["label"], mode) * 0.97)
        if use_unit:
            src_unit = template_parser.normalize(src.get("unit", ""))
            if unit_norm and src_unit and unit_norm == src_unit:
                s = min(1.0, s + 0.05)
        scored.append((key, round(s, 4)))
    scored.sort(key=lambda x: x[1], reverse=True)
    return scored


# =============================================================================
# 3. METRIK EVALUASI & INTERVAL KEPERCAYAAN
# =============================================================================
def wilson_ci(k, n, z=1.959963984540054):
    """Interval kepercayaan 95% Wilson untuk proporsi k/n."""
    if n == 0:
        return None, None
    p = k / n
    denom = 1.0 + z * z / n
    center = (p + z * z / (2.0 * n)) / denom
    half = (z * math.sqrt((p * (1.0 - p) + z * z / (4.0 * n)) / n)) / denom
    return round(max(0.0, center - half), 4), round(min(1.0, center + half), 4)


def eval_scored_items(scored_rows, t_auto, t_confirm=T_CONFIRM, gold_field="gold_key"):
    """Hitung TP, FP, FN, TN, Presisi, Recall, F1, beban konfirmasi, FPR, hit-rate."""
    tp = fp = fn = tn = 0
    n_auto = n_confirm = n_unmapped = 0
    pos_non_auto = 0
    pos_non_auto_hit = 0
    neg_total = 0
    neg_auto_fp = 0

    for row in scored_rows:
        gold = row[gold_field]
        best_key, best_score = row["scored"][0]
        top4_keys = [k for k, s in row["scored"][:4] if s >= t_confirm]

        if best_score >= t_auto:
            status = "auto"
            n_auto += 1
        elif best_score >= t_confirm:
            status = "confirm"
            n_confirm += 1
        else:
            status = "unmapped"
            n_unmapped += 1

        if gold is not None:
            if status == "auto":
                if best_key == gold:
                    tp += 1
                else:
                    fp += 1
                    fn += 1  # gagal memetakan ke kunci benar & salah petakan ke kunci lain
            else:
                fn += 1
                pos_non_auto += 1
                if gold in top4_keys:
                    pos_non_auto_hit += 1
        else:
            neg_total += 1
            if status == "auto":
                fp += 1
                neg_auto_fp += 1
            else:
                tn += 1

    n = len(scored_rows)
    precision = tp / (tp + fp) if (tp + fp) > 0 else None
    recall = tp / (tp + fn) if (tp + fn) > 0 else None
    if precision is not None and recall is not None and (precision + recall) > 0:
        f1 = 2 * precision * recall / (precision + recall)
    else:
        f1 = 0.0

    confirm_load = (n_confirm + n_unmapped) / n if n > 0 else 0.0
    confirm_zone_share = n_confirm / n if n > 0 else 0.0
    fpr = neg_auto_fp / neg_total if neg_total > 0 else 0.0
    cand_hit = pos_non_auto_hit / pos_non_auto if pos_non_auto > 0 else None

    p_lo, p_hi = wilson_ci(tp, tp + fp) if (tp + fp) > 0 else (None, None)
    r_lo, r_hi = wilson_ci(tp, tp + fn) if (tp + fn) > 0 else (None, None)

    return {
        "t_auto": t_auto,
        "n": n,
        "tp": tp,
        "fp": fp,
        "fn": fn,
        "tn": tn,
        "n_auto": n_auto,
        "n_confirm": n_confirm,
        "n_unmapped": n_unmapped,
        "precision": round(precision, 4) if precision is not None else None,
        "precision_ci95": [p_lo, p_hi],
        "recall": round(recall, 4) if recall is not None else None,
        "recall_ci95": [r_lo, r_hi],
        "f1": round(f1, 4),
        "confirm_load": round(confirm_load, 4),
        "confirm_zone_share": round(confirm_zone_share, 4),
        "fpr_negatives": round(fpr, 4),
        "candidate_hit_rate": round(cand_hit, 4) if cand_hit is not None else None,
        "pos_non_auto": pos_non_auto,
        "pos_non_auto_hit": pos_non_auto_hit,
    }


def bootstrap_f1_ci(scored_rows, t_auto, n_boot=1000, seed=42, gold_field="gold_key"):
    """Bootstrap 95% CI (persentil 2.5 - 97.5) untuk F1."""
    rng = random.Random(seed)
    n = len(scored_rows)
    if n == 0:
        return [None, None]
    f1s = []
    for _ in range(n_boot):
        sample = [scored_rows[rng.randrange(n)] for _ in range(n)]
        m = eval_scored_items(sample, t_auto, gold_field=gold_field)
        f1s.append(m["f1"])
    f1s.sort()
    lo = f1s[int(0.025 * n_boot)]
    hi = f1s[int(0.975 * n_boot)]
    return [round(lo, 4), round(hi, 4)]


def select_optimal_threshold(sweep_rows, min_precision=0.95):
    """Pilih ambang dengan Presisi >= 0.95 dan beban konfirmasi terendah.

    Tie-breaker: pilih t_auto tertinggi (paling konservatif).
    """
    eligible = [
        r for r in sweep_rows
        if r["precision"] is not None and r["precision"] >= min_precision
    ]
    if not eligible:
        return None
    min_load = min(r["confirm_load"] for r in eligible)
    tied = [r for r in eligible if r["confirm_load"] == min_load]
    return max(tied, key=lambda r: r["t_auto"])


def precompute_scores(items, mode):
    out = []
    for it in items:
        sc = score_variant(it["raw_name"], it["raw_unit"], REGISTRY, mode)
        out.append({**it, "scored": sc})
    return out


# =============================================================================
# 4. PENGUKURAN WAKTU & KONVERSI AKTUAL 2021
# =============================================================================
def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def benchmark_mapping_latency(n_runs=10):
    """Median waktu propose_mapping per template (milidetik)."""
    files = [
        os.path.join(BASE_DIR, "Template_PM.nas"),
        os.path.join(BASE_DIR, "Template_Ozone.nas"),
    ] + [
        os.path.join(BASE_DIR, "test_templates", fn)
        for fn in sorted(os.listdir(os.path.join(BASE_DIR, "test_templates")))
        if fn.endswith(".nas")
    ]
    timings = {}
    for path in files:
        with open(path, encoding="utf-8-sig") as f:
            lines = f.read().splitlines()
        parsed = template_parser.parse_template(lines)
        runs_ms = []
        for _ in range(n_runs):
            t0 = time.perf_counter()
            template_parser.propose_mapping(parsed, REGISTRY)
            runs_ms.append((time.perf_counter() - t0) * 1000.0)
        timings[os.path.basename(path)] = {
            "nv": parsed["nv"],
            "median_ms": round(statistics.median(runs_ms), 3),
            "min_ms": round(min(runs_ms), 3),
            "max_ms": round(max(runs_ms), 3),
        }
    return timings


def benchmark_db_conversions(year=2021, n_runs=3):
    """Ukur waktu & statistik konversi 2021 (Ozon + PM10) serta kesetaraan."""
    if not os.path.isfile(DB_PATH):
        return None
    with open(os.path.join(BASE_DIR, "Template_Ozone.nas"), encoding="utf-8-sig") as f:
        oz_lines = f.read().splitlines()
    with open(os.path.join(BASE_DIR, "Template_PM.nas"), encoding="utf-8-sig") as f:
        pm_lines = f.read().splitlines()

    oz_times, pm_times = [], []
    oz_res = pm_res = None
    for _ in range(n_runs):
        t0 = time.perf_counter()
        oz_res = converter_core.build_from_template(DB_PATH, oz_lines, {1: "ozone"}, year)
        oz_times.append(time.perf_counter() - t0)

        t0 = time.perf_counter()
        pm_res = converter_core.build_from_template(
            DB_PATH, pm_lines,
            {1: "pressure", 2: "temperature", 3: "pm10_mass", 4: "pm10_mass", 5: "pm10_mass"},
            year,
        )
        pm_times.append(time.perf_counter() - t0)

    # Verifikasi kesetaraan Ozon 2021: mode template vs mode cepat
    leg = converter_core.convert(DB_PATH, "o3", year)
    tpl_rows = {
        ln.split()[0]: ln.split()
        for ln in oz_res["content"].split("\r\n")[oz_res["stats"]["nlhead"]:]
        if ln.strip()
    }
    leg_rows = {
        ln.split()[0]: ln.split()
        for ln in leg["content"].split("\r\n")[leg["stats"]["nlhead"]:]
        if ln.strip()
    }
    common = sorted(set(tpl_rows) & set(leg_rows))
    max_diff = 0.0
    flag_mismatch = 0
    for k in common:
        a, b = tpl_rows[k], leg_rows[k]
        if a[3] != b[3]:
            flag_mismatch += 1
        if a[3] == "0.000":
            max_diff = max(max_diff, abs(float(a[2]) - float(b[2])))

    # Cek identiknya kolom persentil pada PM 2021
    pm_data = [ln for ln in pm_res["content"].split("\r\n")[pm_res["stats"]["nlhead"]:] if ln.strip()]
    pm_pct_same = sum(1 for ln in pm_data if ln.split()[4] == ln.split()[5] == ln.split()[6])

    return {
        "year": year,
        "n_runs": n_runs,
        "ozone_2021": {
            "median_sec": round(statistics.median(oz_times), 3),
            "stats": oz_res["stats"],
            "kept_metadata_count": len(oz_res["stats"]["kept_template_metadata"]),
            "equivalence_vs_legacy": {
                "common_rows": len(common),
                "max_abs_diff": round(max_diff, 6),
                "flag_mismatch": flag_mismatch,
            },
        },
        "pm_2021": {
            "median_sec": round(statistics.median(pm_times), 3),
            "stats": pm_res["stats"],
            "kept_metadata_count": len(pm_res["stats"]["kept_template_metadata"]),
            "rows_mean_eq_p15_eq_p84": pm_pct_same,
        },
    }


# =============================================================================
# 5. GRAFIK (OPSIONAL BILA MATPLOTLIB TERPASANG)
# =============================================================================
def generate_plots(ext_full_sweep, ext_ood_sweep, int_full_sweep, ablation_at_075, ext_scored_full):
    try:
        import matplotlib
        matplotlib.use("Agg")
        import matplotlib.pyplot as plt
    except ImportError:
        print("[INFO] matplotlib tidak terpasang; grafik dilewati (pip install matplotlib untuk membuat PNG).")
        return []

    created = []

    # Grafik 1: Kurva Presisi, Recall, F1 & Beban Konfirmasi vs T_auto (Eksternal All & OOD)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(11, 4.4), sharey=True)
    xs = [r["t_auto"] for r in ext_full_sweep]
    for ax, sweep, title in [
        (ax1, ext_full_sweep, "Benchmark Eksternal Lengkap (n=111)"),
        (ax2, ext_ood_sweep, "Eksternal Out-of-Dictionary (n=89)"),
    ]:
        ax.plot(xs, [r["precision"] if r["precision"] is not None else float("nan") for r in sweep], "o-", label="Presisi")
        ax.plot(xs, [r["recall"] if r["recall"] is not None else float("nan") for r in sweep], "s-", label="Recall")
        ax.plot(xs, [r["f1"] for r in sweep], "^-", label="F1-score")
        ax.plot(xs, [r["confirm_load"] for r in sweep], "d--", label="Beban Konfirmasi")
        ax.axvline(0.75, color="gray", linestyle=":", linewidth=1.2, label="T_auto=0.75")
        ax.set_title(title, fontsize=10)
        ax.set_xlabel("Ambang Otomatis (T_auto)")
        ax.grid(True, alpha=0.3)
        ax.set_ylim(-0.02, 1.05)
    ax1.set_ylabel("Nilai Metrik")
    ax2.legend(loc="best", fontsize=8)
    fig.tight_layout()
    p1 = os.path.join(OUTPUT_DIR, "fig_threshold_curve.png")
    fig.savefig(p1, dpi=200)
    plt.close(fig)
    created.append(p1)

    # Grafik 2: Perbandingan Ablasi pada T_auto = 0.75 (Eksternal All)
    labels = [r["mode"] for r in ablation_at_075]
    precs = [r["precision"] or 0.0 for r in ablation_at_075]
    recs = [r["recall"] or 0.0 for r in ablation_at_075]
    f1s = [r["f1"] for r in ablation_at_075]
    x = list(range(len(labels)))
    w = 0.26
    fig, ax = plt.subplots(figsize=(9, 4.4))
    ax.bar([i - w for i in x], precs, width=w, label="Presisi")
    ax.bar(x, recs, width=w, label="Recall")
    ax.bar([i + w for i in x], f1s, width=w, label="F1-score")
    ax.set_xticks(x)
    ax.set_xticklabels(labels, rotation=15, ha="right")
    ax.set_ylabel("Skor")
    ax.set_ylim(0, 1.08)
    ax.set_title("Studi Ablasi pada Benchmark Eksternal (T_auto = 0.75)")
    ax.grid(True, axis="y", alpha=0.3)
    ax.legend()
    fig.tight_layout()
    p2 = os.path.join(OUTPUT_DIR, "fig_ablation_bar.png")
    fig.savefig(p2, dpi=200)
    plt.close(fig)
    created.append(p2)

    # Grafik 3: Histogram Distribusi Skor Tertinggi (Positif vs Negatif, Eksternal)
    pos_scores = [r["scored"][0][1] for r in ext_scored_full if r["gold_key"] is not None]
    neg_scores = [r["scored"][0][1] for r in ext_scored_full if r["gold_key"] is None]
    fig, ax = plt.subplots(figsize=(7.5, 4.2))
    bins = [i * 0.05 for i in range(21)]
    ax.hist(pos_scores, bins=bins, alpha=0.65, label=f"Positif (n={len(pos_scores)})")
    ax.hist(neg_scores, bins=bins, alpha=0.65, label=f"Negatif (n={len(neg_scores)})")
    ax.axvline(T_CONFIRM, color="orange", linestyle="--", linewidth=1.5, label="T_confirm=0.40")
    ax.axvline(0.75, color="red", linestyle="--", linewidth=1.5, label="T_auto=0.75")
    ax.set_xlabel("Skor Kemiripan Tertinggi")
    ax.set_ylabel("Jumlah Variabel")
    ax.set_title("Distribusi Skor Kemiripan Positif vs Negatif (Benchmark Eksternal)")
    ax.grid(True, alpha=0.3)
    ax.legend()
    fig.tight_layout()
    p3 = os.path.join(OUTPUT_DIR, "fig_score_histogram.png")
    fig.savefig(p3, dpi=200)
    plt.close(fig)
    created.append(p3)

    return created


# =============================================================================
# 6. LAPORAN MARKDOWN SIAP SALIN KE ARTIKEL
# =============================================================================
def fmt(v):
    if v is None:
        return "-"
    return f"{v:.4f}".replace(".", ",")


def write_markdown_report(payload):
    lines = [
        "# Laporan Hasil Eksperimen Pemetaan Variabel (WDCA Converter)",
        "",
        f"Waktu eksekusi: {payload['timestamp']}",
        f"Lingkungan: Python {payload['env']['python']} | Flask {payload['env']['flask']} | OS {payload['env']['os']}",
        f"SHA-256 `Template_PM.nas`: `{payload['env']['sha256_template_pm']}`",
        f"SHA-256 `Template_Ozone.nas`: `{payload['env']['sha256_template_ozone']}`",
        "",
        "## 1. Ringkasan Dataset",
        "",
        f"- **Internal (8 template = 2 resmi + 6 sintetis):** {payload['datasets']['internal_total']} baris variabel data "
        f"(resmi={payload['datasets']['internal_official']}, sintetis={payload['datasets']['internal_synthetic']}).",
        f"- **Eksternal (`benchmark_external.csv`):** {payload['datasets']['external_total']} item terverifikasi "
        f"(pos_in={payload['datasets']['external_pos_in']}, pos_out={payload['datasets']['external_pos_out']}, "
        f"neg={payload['datasets']['external_neg']}; OOD={payload['datasets']['external_ood']}).",
        "",
    ]

    def add_sweep_table(title, rows, baseline):
        lines.append(f"## {title}")
        lines.append("")
        lines.append("| T_auto | TP | FP | FN | TN | Presisi | Recall | F1 | Beban Konfirmasi | FPR Neg | Hit-Rate Zona Confirm |")
        lines.append("|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
        for r in rows:
            lines.append(
                f"| {r['t_auto']:.2f} | {r['tp']} | {r['fp']} | {r['fn']} | {r['tn']} | "
                f"{fmt(r['precision'])} | {fmt(r['recall'])} | {fmt(r['f1'])} | "
                f"{fmt(r['confirm_load'])} | {fmt(r['fpr_negatives'])} | {fmt(r['candidate_hit_rate'])} |"
            )
        if baseline:
            b = baseline
            lines.append(
                f"| Baseline (eksak+sinonim) | {b['tp']} | {b['fp']} | {b['fn']} | {b['tn']} | "
                f"{fmt(b['precision'])} | {fmt(b['recall'])} | {fmt(b['f1'])} | "
                f"{fmt(b['confirm_load'])} | {fmt(b['fpr_negatives'])} | {fmt(b['candidate_hit_rate'])} |"
            )
        lines.append("")

    add_sweep_table(
        "2. Sweep Ambang — Internal (Komponen, 8 Template, n=29)",
        payload["sweeps"]["internal_component"],
        payload["baselines"]["internal_component"],
    )
    add_sweep_table(
        "3. Sweep Ambang — Internal (Strict Semantik Persentil = Negatif, n=29)",
        payload["sweeps"]["internal_strict"],
        payload["baselines"]["internal_strict"],
    )
    add_sweep_table(
        "4. Sweep Ambang — Eksternal Lengkap (EBAS + CF + EPA, n=111)",
        payload["sweeps"]["external_all"],
        payload["baselines"]["external_all"],
    )
    add_sweep_table(
        "5. Sweep Ambang — Eksternal Out-of-Dictionary (n=89)",
        payload["sweeps"]["external_ood"],
        payload["baselines"]["external_ood"],
    )

    lines.append("## 6. Studi Ablasi (T_auto = 0.75)")
    lines.append("")
    lines.append("| Varian | Dataset | TP | FP | FN | Presisi | Recall | F1 | Beban Konfirmasi | FPR Neg |")
    lines.append("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|")
    for ds_key, label in [("internal_component", "Internal"), ("external_all", "Eksternal All"), ("external_ood", "Eksternal OOD")]:
        for r in payload["ablation_075"][ds_key]:
            lines.append(
                f"| `{r['mode']}` | {label} | {r['tp']} | {r['fp']} | {r['fn']} | "
                f"{fmt(r['precision'])} | {fmt(r['recall'])} | {fmt(r['f1'])} | "
                f"{fmt(r['confirm_load'])} | {fmt(r['fpr_negatives'])} |"
            )
    lines.append("")

    lines.append("## 7. Pemilihan Ambang Optimal & Interval Kepercayaan 95%")
    lines.append("")
    for name, info in payload["optimal_selection"].items():
        lines.append(f"- **{name}:** {json.dumps(info, ensure_ascii=False)}")
    lines.append("")

    lines.append("## 8. Daftar False Positive pada Eksternal (Full, T_auto = 0.75)")
    lines.append("")
    lines.append("| Sumber | Nama | Satuan | Gold | Prediksi | Skor |")
    lines.append("|---|---|---|---|---|---:|")
    for e in payload["external_fp_at_075"]:
        lines.append(
            f"| {e['source']} | `{e['raw_name']}` | {e['raw_unit']} | {e['gold_key'] or 'NONE'} | `{e['pred_key']}` | {fmt(e['score'])} |"
        )
    lines.append("")

    lines.append("## 9. Waktu Pemetaan per Template (Median 10 Run)")
    lines.append("")
    lines.append("| Template | NV | Median (ms) | Min (ms) | Max (ms) |")
    lines.append("|---|---:|---:|---:|---:|")
    for fn, tm in payload["mapping_latency"].items():
        lines.append(f"| `{fn}` | {tm['nv']} | {tm['median_ms']} | {tm['min_ms']} | {tm['max_ms']} |")
    lines.append("")

    if payload.get("db_conversion_2021"):
        db = payload["db_conversion_2021"]
        oz = db["ozone_2021"]
        pm = db["pm_2021"]
        lines.append("## 10. Konversi Aktual Tahun 2021")
        lines.append("")
        lines.append(
            f"- **Ozon 2021 (Template_Ozone.nas):** NLHEAD={oz['stats']['nlhead']}, NV={oz['stats']['nv']}, "
            f"total={oz['stats']['total_rows']}, valid={oz['stats']['valid']}, missing={oz['stats']['missing']}, "
            f"invalid={oz['stats']['invalid']}, metadata dipertahankan={oz['kept_metadata_count']}, "
            f"median waktu={oz['median_sec']} dtk, max_diff vs legacy={oz['equivalence_vs_legacy']['max_abs_diff']} "
            f"(flag mismatch={oz['equivalence_vs_legacy']['flag_mismatch']})."
        )
        lines.append(
            f"- **PM10 2021 (Template_PM.nas):** NLHEAD={pm['stats']['nlhead']}, NV={pm['stats']['nv']}, "
            f"total={pm['stats']['total_rows']}, valid={pm['stats']['valid']}, missing={pm['stats']['missing']}, "
            f"invalid={pm['stats']['invalid']}, metadata dipertahankan={pm['kept_metadata_count']}, "
            f"median waktu={pm['median_sec']} dtk, baris mean==p15==p84={pm['rows_mean_eq_p15_eq_p84']}."
        )
        lines.append("")

    md_path = os.path.join(OUTPUT_DIR, "experiment_report.md")
    with open(md_path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return md_path


def main():
    parser = argparse.ArgumentParser(description="Eksperimen akurasi pemetaan WDCA Converter")
    parser.add_argument("--skip-db", action="store_true", help="Lewati benchmark konversi SQLite 2021")
    args = parser.parse_args()

    internal = load_internal_datasets()
    external = load_external_benchmark()
    external_ood = [x for x in external if not (x["gold_key"] is not None and x["in_dict"])]
    internal_official = [x for x in internal if x["group"] == "official"]
    internal_synth = [x for x in internal if x["group"] == "synthetic"]

    print(f"Internal : {len(internal)} item (resmi={len(internal_official)}, sintetis={len(internal_synth)})")
    print(
        f"Eksternal: {len(external)} item "
        f"(pos_in={sum(1 for x in external if x['gold_key'] and x['in_dict'])}, "
        f"pos_out={sum(1 for x in external if x['gold_key'] and not x['in_dict'])}, "
        f"neg={sum(1 for x in external if x['gold_key'] is None)}; OOD={len(external_ood)})"
    )

    # Precompute skor mode full (sekaligus verifikasi terhadap template_parser.score_candidates)
    int_full = precompute_scores(internal, "full")
    ext_full = precompute_scores(external, "full")
    ext_ood_full = precompute_scores(external_ood, "full")
    int_off_full = precompute_scores(internal_official, "full")
    int_syn_full = precompute_scores(internal_synth, "full")

    # Sweep 12 ambang (0.40 .. 0.95)
    sweeps = {
        "internal_component": [eval_scored_items(int_full, th, gold_field="gold_key") for th in THRESHOLDS],
        "internal_strict": [eval_scored_items(int_full, th, gold_field="strict_gold_key") for th in THRESHOLDS],
        "internal_official": [eval_scored_items(int_off_full, th, gold_field="gold_key") for th in THRESHOLDS],
        "internal_synthetic": [eval_scored_items(int_syn_full, th, gold_field="gold_key") for th in THRESHOLDS],
        "external_all": [eval_scored_items(ext_full, th, gold_field="gold_key") for th in THRESHOLDS],
        "external_ood": [eval_scored_items(ext_ood_full, th, gold_field="gold_key") for th in THRESHOLDS],
    }

    # Baseline (eksak + sinonim, t_auto = 0.95 karena exact=1.0 & synonym=0.95)
    int_base = precompute_scores(internal, "exact_syn")
    ext_base = precompute_scores(external, "exact_syn")
    ext_ood_base = precompute_scores(external_ood, "exact_syn")
    baselines = {
        "internal_component": eval_scored_items(int_base, 0.95, gold_field="gold_key"),
        "internal_strict": eval_scored_items(int_base, 0.95, gold_field="strict_gold_key"),
        "external_all": eval_scored_items(ext_base, 0.95, gold_field="gold_key"),
        "external_ood": eval_scored_items(ext_ood_base, 0.95, gold_field="gold_key"),
    }

    # Studi ablasi pada T_auto = 0.75
    modes = ["exact_only", "exact_syn", "sm_only", "jaccard_only", "max_sm_j_nosyn", "full"]
    ablation_075 = {"internal_component": [], "external_all": [], "external_ood": []}
    for m in modes:
        th = 0.95 if m in ("exact_only", "exact_syn") else 0.75
        for ds_key, ds_items in [
            ("internal_component", internal),
            ("external_all", external),
            ("external_ood", external_ood),
        ]:
            sc = precompute_scores(ds_items, m)
            ev = eval_scored_items(sc, th, gold_field="gold_key")
            ablation_075[ds_key].append({"mode": m, **ev})

    # Pemilihan ambang optimal (Presisi >= 0.95, beban konfirmasi terendah)
    opt_int = select_optimal_threshold(sweeps["internal_component"], 0.95)
    opt_ext = select_optimal_threshold(sweeps["external_all"], 0.95)
    opt_ood = select_optimal_threshold(sweeps["external_ood"], 0.95)

    ext_at_075 = eval_scored_items(ext_full, 0.75)
    ext_at_075["f1_boot_ci95"] = bootstrap_f1_ci(ext_full, 0.75)
    ood_at_075 = eval_scored_items(ext_ood_full, 0.75)
    ood_at_075["f1_boot_ci95"] = bootstrap_f1_ci(ext_ood_full, 0.75)
    ext_at_opt_ext = eval_scored_items(ext_full, opt_ext["t_auto"]) if opt_ext else None
    if ext_at_opt_ext:
        ext_at_opt_ext["f1_boot_ci95"] = bootstrap_f1_ci(ext_full, opt_ext["t_auto"])

    # Daftar FP eksternal pada T_auto = 0.75 untuk analisis galat
    ext_fps = []
    for r in ext_full:
        bk, bs = r["scored"][0]
        if bs >= 0.75 and bk != r["gold_key"]:
            ext_fps.append({
                "source": r["source"],
                "raw_name": r["raw_name"],
                "raw_unit": r["raw_unit"],
                "gold_key": r["gold_key"],
                "pred_key": bk,
                "score": bs,
            })

    # Timing pemetaan + konversi DB
    mapping_latency = benchmark_mapping_latency(n_runs=10)
    db_conv = None if args.skip_db else benchmark_db_conversions(year=2021, n_runs=3)

    try:
        flask_ver = importlib.metadata.version("flask")
    except Exception:
        flask_ver = "unknown"

    payload = {
        "timestamp": datetime.now().isoformat(timespec="seconds"),
        "env": {
            "python": platform.python_version(),
            "flask": flask_ver,
            "os": f"{platform.system()} {platform.release()} ({platform.machine()})",
            "sha256_template_pm": sha256_file(os.path.join(BASE_DIR, "Template_PM.nas")),
            "sha256_template_ozone": sha256_file(os.path.join(BASE_DIR, "Template_Ozone.nas")),
        },
        "datasets": {
            "internal_total": len(internal),
            "internal_official": len(internal_official),
            "internal_synthetic": len(internal_synth),
            "external_total": len(external),
            "external_pos_in": sum(1 for x in external if x["gold_key"] and x["in_dict"]),
            "external_pos_out": sum(1 for x in external if x["gold_key"] and not x["in_dict"]),
            "external_neg": sum(1 for x in external if x["gold_key"] is None),
            "external_ood": len(external_ood),
        },
        "sweeps": sweeps,
        "baselines": baselines,
        "ablation_075": ablation_075,
        "optimal_selection": {
            "internal_opt": opt_int,
            "external_all_opt": opt_ext,
            "external_ood_opt": opt_ood,
            "external_all_at_075_with_ci": ext_at_075,
            "external_ood_at_075_with_ci": ood_at_075,
            "external_all_at_opt_with_ci": ext_at_opt_ext,
        },
        "external_fp_at_075": ext_fps,
        "mapping_latency": mapping_latency,
        "db_conversion_2021": db_conv,
    }

    json_path = os.path.join(OUTPUT_DIR, "experiment_results.json")
    with open(json_path, "w", encoding="utf-8") as f:
        json.dump(payload, f, indent=2, ensure_ascii=False)

    md_path = write_markdown_report(payload)
    plots = generate_plots(
        sweeps["external_all"],
        sweeps["external_ood"],
        sweeps["internal_component"],
        ablation_075["external_all"],
        ext_full,
    )

    print("\n" + "=" * 70)
    print("RINGKASAN EKSPERIMEN")
    print("=" * 70)
    print(f"Eksternal All @ T_auto=0.75 : P={ext_at_075['precision']} R={ext_at_075['recall']} "
          f"F1={ext_at_075['f1']} (95% CI {ext_at_075['f1_boot_ci95']}) "
          f"Load={ext_at_075['confirm_load']} FPR={ext_at_075['fpr_negatives']}")
    print(f"Eksternal OOD @ T_auto=0.75 : P={ood_at_075['precision']} R={ood_at_075['recall']} "
          f"F1={ood_at_075['f1']} (95% CI {ood_at_075['f1_boot_ci95']}) "
          f"Load={ood_at_075['confirm_load']} FPR={ood_at_075['fpr_negatives']}")
    if opt_ext:
        print(f"Ambang optimal (Eksternal All, P>=0.95): T_auto={opt_ext['t_auto']} "
              f"P={opt_ext['precision']} R={opt_ext['recall']} F1={opt_ext['f1']} "
              f"Load={opt_ext['confirm_load']}")
    print(f"\nTersimpan:\n  - {json_path}\n  - {md_path}")
    for p in plots:
        print(f"  - {p}")


if __name__ == "__main__":
    main()
