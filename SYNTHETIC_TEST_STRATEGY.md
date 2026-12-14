# Strategi Pengujian Template Sintetis - Fuzzy Matching Robustness

## Latar Belakang

Sistem WDCA Converter menggunakan **fuzzy matching** (berbasis `difflib.SequenceMatcher`, Jaccard token overlap, dan tabel sinonim) untuk memetakan variabel dari template NASA-Ames yang diunggah staf ke kolom database SQLite. Sistem awalnya hanya diuji dengan 2 template resmi:

| Template | NV | Variabel Data |
|---|---|---|
| Template_PM.nas | 7 | pressure, temperature, pm10_mass (×3), numflag |
| Template_Ozone.nas | 3 | ozone, numflag |

Kedua template menggunakan nama variabel yang **identik** dengan registry (`DATA_SOURCES`), sehingga selalu mendapat skor 1.0 (exact match). Pengujian ini tidak cukup membuktikan robustness fuzzy matching.

## Strategi: 6 Template Sintetis

### Dasar Metodologi

Mengacu pada standar praktik software testing:

| Teknik | Penerapan |
|---|---|
| **Equivalence Partitioning (EP)** | Input dibagi ke kelas ekuivalen: exact match, synonym match, partial match, no match, structural variables (time/flag) |
| **Boundary Value Analysis (BVA)** | Skor diuji di sekitar threshold AUTO_THRESHOLD=0.75 dan CONFIRM_THRESHOLD=0.40 |
| **Error Guessing** | Nama variabel yang mungkin ditulis staf di dunia nyata (sinonim, bahasa lokal, nama alternatif) |
| **Robustness Testing** | Edge cases: template tanpa variabel data, NV maksimum, variabel tak dikenal |
| **Stress Testing** | Template dengan 9 variabel (semua sumber data sekaligus) |

### Mengapa Template Sintetis Sah Secara Metodologis

1. **Isolasi variabel uji**: Setiap template sintetis mengubah tepat satu aspek dari template asli, sehingga kegagalan dapat diatribusikan ke penyebab spesifik (*single variable testing*).

2. **Controlled experiment**: Template asli = kontrol, template sintetis = perlakuan. Perbedaan output menunjukkan pengaruh modifikasi yang dilakukan.

3. **Representatif terhadap skenario nyata**: Di dunia nyata, WDCA bisa merilis template dengan:
   - Urutan variabel berbeda (versi baru)
   - Nama alternatif (konvensi penamaan berubah)
   - Variabel baru yang belum ada di database lokal
   - Format minimal atau diperluas

4. **Coverage yang terukur**: Dari 5 kelas ekuivalen fuzzy matching, template asli hanya menguji 2 kelas (exact match + skip). Template sintetis menguji semua 5 kelas.

---

## Detail Per Template

### Template 1: Reordered (Urutan Variabel Diubah)

**File**: `test_templates/Template_Reordered.nas`  
**NV**: 7 (sama dengan PM asli)  
**Modifikasi**: pm10_mass dipindah ke posisi sebelum pressure/temperature (di PM asli, pressure & temperature ada di posisi 1-2, pm10 di posisi 3-5)

**Yang diuji**: Invariansi terhadap urutan — fuzzy matching harus menghasilkan pemetaan identik terlepas dari posisi variabel dalam template.

**Expected behavior**:
| Variabel | Status | Skor | Alasan |
|---|---|---|---|
| end_time | skip | — | Variabel struktural |
| pm10_mass (×3) | auto | 1.00 | Exact match dengan registry |
| pressure | auto | 1.00 | Exact match |
| temperature | auto | 1.00 | Exact match |
| numflag | skip | — | Variabel struktural |

**Teknik testing**: Equivalence Partitioning — kelas "urutan berbeda, konten sama" harus menghasilkan output identik.

**Bukti robustness**: Sistem tidak bergantung pada hardcoded index posisi variabel.

---

### Template 2: Renamed (Nama Alternatif/Sinonim)

**File**: `test_templates/Template_Renamed.nas`  
**NV**: 7  
**Modifikasi**: Semua nama variabel data diganti dengan sinonim:
- `pressure` → `barometric_pressure`
- `temperature` → `air_temperature`  
- `pm10_mass` → `particulate_matter_10`

**Yang diuji**: Efektivitas tabel `SYNONYMS` dan resolusi sinonim dalam pipeline fuzzy matching.

**Expected behavior**:
| Variabel | Status | Skor | Alasan |
|---|---|---|---|
| barometric_pressure | auto | 0.95 | SYNONYMS["barometric_pressure"] → "pressure" |
| air_temperature | auto | 0.95 | SYNONYMS["air_temperature"] → "temperature" |
| particulate_matter_10 (×3) | auto | 0.95 | SYNONYMS["particulate_matter_10"] → "pm10_mass" |

**Teknik testing**: EP (kelas "nama berbeda, entitas sama") + Error Guessing (nama yang mungkin dipakai pengguna).

**Bukti robustness**: Sistem menangani variasi penamaan dunia nyata tanpa intervensi manual.

---

### Template 3: Mixed Known/Unknown (Campuran)

**File**: `test_templates/Template_MixedKnownUnknown.nas`  
**NV**: 5  
**Modifikasi**: 1 variabel dikenal (`pm10_mass`) + 2 variabel tidak ada di database (`black_carbon`, `sulfur_dioxide`)

**Yang diuji**: Kemampuan sistem membedakan variabel yang bisa dipetakan vs yang tidak, tanpa false positive.

**Expected behavior**:
| Variabel | Status | Skor | Alasan |
|---|---|---|---|
| pm10_mass | auto | 1.00 | Exact match |
| black_carbon | unmapped | <0.40 | Tidak ada entri registry yang mirip |
| sulfur_dioxide | unmapped | <0.40 | Tidak ada entri registry yang mirip |

**Teknik testing**: BVA (batas antara "ada" dan "tidak ada di registry") + Error Guessing (parameter atmosferik valid tapi tidak tersedia di stasiun).

**Bukti robustness**: Sistem TIDAK memaksakan pemetaan untuk variabel yang benar-benar tidak cocok (no false positive). Variabel unmapped akan diisi kode missing value (VMISS).

---

### Template 4: Minimal (NV=2, Tanpa Data)

**File**: `test_templates/Template_Minimal.nas`  
**NV**: 2 (hanya `end_time` + `numflag`)  
**Modifikasi**: Semua variabel data dihapus, hanya menyisakan variabel struktural.

**Yang diuji**: Edge case — parser dan fuzzy matcher harus tetap berjalan tanpa crash, meskipun tidak ada variabel data untuk dipetakan.

**Expected behavior**:
| Variabel | Status | Skor | Alasan |
|---|---|---|---|
| end_time | skip | — | Variabel struktural |
| numflag | skip | — | Variabel struktural |

Catatan: `build_from_template()` akan menolak mapping kosong dengan `ValueError`, yang merupakan perilaku yang **benar** — template tanpa data seharusnya tidak menghasilkan berkas output.

**Teknik testing**: BVA (NV minimum) + Robustness Testing (graceful handling of degenerate input).

**Bukti robustness**: Parser tidak crash. Proposal mapping terbentuk valid. Error dilempar di tahap konversi (bukan parsing), memberikan pesan yang informatif.

---

### Template 5: Maximum (NV=9, Semua Variabel)

**File**: `test_templates/Template_Maximum.nas`  
**NV**: 9  
**Modifikasi**: Menggabungkan SEMUA variabel dari `DATA_SOURCES` dalam satu template:
pm10_mass, ozone, pressure, temperature, relative_humidity, wind_speed, wind_direction

**Yang diuji**: Kapasitas maksimum — apakah fuzzy matching tetap akurat ketika ada banyak kandidat yang bersaing.

**Expected behavior**:
| Variabel | Status | Skor | Alasan |
|---|---|---|---|
| pm10_mass | auto | 1.00 | Exact match, tidak terganggu oleh pm25_mass (0.83) |
| ozone | auto | 1.00 | Unique match |
| pressure | auto | 1.00 | Tidak tertukar dengan temperature (0.53) |
| temperature | auto | 1.00 | Tidak tertukar dengan pressure (0.42) |
| relative_humidity | auto | 1.00 | Unique match |
| wind_speed | auto | 1.00 | Tidak tertukar dengan wind_direction (0.50) |
| wind_direction | auto | 1.00 | Tidak tertukar dengan wind_speed (0.50) |

**Teknik testing**: BVA (NV maksimum) + Stress Testing (semua sumber data sekaligus).

**Bukti robustness**: Tidak ada cross-mapping error. `wind_speed` dan `wind_direction` yang berbagi token "wind" tetap dipetakan ke sumber yang benar karena skor exact match (1.0) selalu menang atas partial match (0.5).

---

### Template 6: Foreign Language (Bahasa Indonesia)

**File**: `test_templates/Template_ForeignLang.nas`  
**NV**: 5  
**Modifikasi**: Variabel dinamai dalam bahasa Indonesia:
- `tekanan_udara` (tekanan = pressure, udara = air)
- `suhu_lingkungan` (suhu = temperature, lingkungan = environment)
- `konsentrasi_ozon` (konsentrasi = concentration, ozon = ozone)

**Yang diuji**: Batas kemampuan fuzzy matching — nama yang TIDAK ada di tabel sinonim dan secara leksikografis sangat berbeda dari nama registry.

**Expected behavior**:
| Variabel | Status | Skor | Alasan |
|---|---|---|---|
| tekanan_udara | unmapped | <0.40 | Tidak ada kesamaan leksikografis dengan "pressure" |
| suhu_lingkungan | unmapped | <0.40 | Tidak ada kesamaan dengan "temperature" |
| konsentrasi_ozon | confirm | ~0.43-0.49 | Token "ozon" ada di SYNONYMS → partial match ke "ozone" via SequenceMatcher |

**Teknik testing**: Error Guessing (staf menulis nama dalam bahasa lokal) + Robustness Testing (graceful degradation).

**Bukti robustness**: 
- Sistem TIDAK crash pada input non-Inggris
- `konsentrasi_ozon` menghasilkan status `confirm` (bukan auto), sehingga staf mendapat kesempatan memverifikasi — ini adalah perilaku yang **aman dan benar**
- Variabel yang benar-benar tidak bisa dicocokkan (`tekanan_udara`, `suhu_lingkungan`) mendapat status `unmapped`, bukan false positive

---

## Matriks Coverage

| Aspek yang Diuji | T1 | T2 | T3 | T4 | T5 | T6 |
|---|:---:|:---:|:---:|:---:|:---:|:---:|
| Exact match (skor=1.0) | ✓ | — | ✓ | — | ✓ | — |
| Synonym match (skor≈0.95) | — | ✓ | — | — | — | — |
| Partial/confirm (0.40≤skor<0.75) | — | — | — | — | — | ✓ |
| Unmapped (skor<0.40) | — | — | ✓ | — | — | ✓ |
| Skip (time/flag) | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ |
| NV minimal (boundary) | — | — | — | ✓ | — | — |
| NV maksimal (boundary) | — | — | — | — | ✓ | — |
| Urutan variabel berbeda | ✓ | — | — | — | — | — |
| Multi-source (cross-table) | — | — | — | — | ✓ | — |
| Non-English naming | — | — | — | — | — | ✓ |
| False positive prevention | — | — | ✓ | — | — | ✓ |

## Hasil Pengujian

```
Total: 8/8 test suite passed

  [v] 1. Reordered        - 7/7 variabel sesuai expected
  [v] 2. Renamed          - 7/7 variabel sesuai expected
  [v] 3. Mixed            - 5/5 variabel sesuai expected
  [v] 4. Minimal          - 2/2 variabel sesuai expected
  [v] 5. Maximum          - 9/9 variabel sesuai expected
  [v] 6. Foreign Lang     - 5/5 variabel sesuai expected
  [v] 7. Similarity BVA   - 12/12 boundary value checks passed
  [v] 8. Extract Component - 8/8 edge cases passed
```

## Kesimpulan

Pengujian dengan 6 template sintetis + 2 unit test boundary value membuktikan:

1. **Fuzzy matching invariant terhadap urutan** (Template 1)
2. **Tabel sinonim efektif** untuk variasi penamaan umum (Template 2)
3. **Tidak ada false positive** pada variabel yang tidak dikenal (Template 3)
4. **Graceful degradation** pada input degenerate (Template 4)
5. **Skala ke NV maksimum** tanpa cross-mapping error (Template 5)
6. **Perilaku aman** pada input non-standar — confirm > auto untuk kasus ambiguous (Template 6)

Pendekatan template sintetis ini sah secara metodologis karena mengikuti prinsip **controlled experiment** (satu variabel uji per template), mencakup semua **kelas ekuivalen** input fuzzy matching, dan menguji **boundary values** pada threshold keputusan sistem.
