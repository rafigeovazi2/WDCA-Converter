<div align="center">
  <img src="assets/GAW.png" alt="BMKG Logo" width="100"/>
  <img src="assets/BMKG.png" alt="GAW Logo" width="100"/>
</div>

# WDCA Data Converter - Stasiun GAW Bukit Kototabang

Aplikasi web internal untuk mengkonversi data dari database SQLite (`gawdata_full.db`) ke format EBAS NASA-Ames (.nas) siap upload ke **WDCA (World Data Centre for Aerosols)**.

Sistem mendukung dua mode operasi:

1. **Mode cepat** - pilih parameter dan tahun, sistem memakai struktur bawaan.
2. **Mode template** - unggah template `.nas` resmi terbaru dari WDCA, sistem mem-parse strukturnya (NLHEAD, NV, VSCAL, VMISS, VNAME, metadata, judul kolom), memetakan setiap variabel template ke kolom database memakai fuzzy matching, lalu meminta konfirmasi Anda untuk variabel yang belum dikenali. Hasil konversi otomatis mengikuti struktur template apa pun bentuknya, sehingga perubahan template dari WDCA tidak memerlukan perubahan kode.

## Parameter yang Didukung

| Parameter | Tabel Database | Resolusi Sumber | Resolusi Output              |
| --------- | -------------- | --------------- | ---------------------------- |
| PM10      | `tblpm10`      | 1 jam           | 1 jam                        |
| PM2.5     | `tblpm25`      | 1 jam           | 1 jam                        |
| Ozon (O3) | `tblo3_iq`     | 1 menit         | 1 jam (diagregasi rata-rata) |

Data tersedia dari tahun **2020 s/d 2026** (tergantung isi database).

Variabel pendukung lain tersedia untuk pemetaan pada mode template: tekanan (BP), suhu udara (AT, dikonversi otomatis C ke K bila template meminta Kelvin), kelembaban relatif (RH), kecepatan angin (WS), dan arah angin (WD).

## Cara Pakai

### Instalasi (sekali saja)

```bash
pip install -r requirements.txt
```

### Menjalankan

**Cara 1 - Terminal:**

```bash
python app.py
```

**Cara 2 - Double-click:**
Klik `DataConverter.bat` -- browser akan terbuka otomatis.

### Akses

- Komputer lokal: `http://127.0.0.1:5000`
- Komputer lain di LAN: `http://<IP-komputer-server>:5000`

### Langkah Konversi

1. Buka halaman web
2. Pilih **parameter** (PM10 / PM2.5 / Ozon)
3. Pilih **tahun** yang akan dikonversi
4. (Opsional) Unggah **template .nas resmi** dari WDCA untuk mode template
5. Klik **Konversi ke Format EBAS**
6. Jika memakai template: periksa dan konfirmasi pemetaan variabel, lalu klik **Konversi Sesuai Template**
7. Periksa ringkasan statistik (jumlah data valid/missing/invalid)
8. Download file `.nas`

## Struktur Proyek

```
WDCA_Converter/
├── app.py                  # Server web (Flask)
├── converter_core.py       # Logika inti konversi (DB -> NASA-Ames)
├── template_parser.py      # Parser template .nas + fuzzy matching
├── check_template_flow.py  # Self-check alur template (python check_template_flow.py)
├── gawdata_full.db         # Database SQLite sumber data
├── DataConverter.bat       # Peluncur otomatis
├── requirements.txt        # Dependency (Flask)
├── README.md               # Dokumentasi ini
├── Template_Ozone.nas      # Referensi template WDCA untuk ozon
├── Template_PM.nas         # Referensi template WDCA untuk PM
├── outputs/                # Hasil konversi tersimpan di sini
└── templates/
    ├── index.html          # Halaman utama (pilih parameter & tahun)
    ├── confirm.html        # Halaman konfirmasi pemetaan variabel (mode template)
    └── result.html         # Halaman hasil konversi
```

## Arsitektur

```
                                          gawdata_full.db
                                                |
                                                v
┌───────────┐  pilih parameter+tahun  ┌──────────────────┐
│  Browser  │ ──────────────────────> │     app.py       │
│  (staf)   │                         │     (Flask)      │
│           │ <────────────────────── │                  │
└───────────┘  statistik + download   └────────┬─────────┘
                                               │ memanggil
                                               v
                                      ┌──────────────────┐
                                      │ converter_core.py│
                                      │ (baca DB, bangun │
                                      │  file .nas)      │
                                      └──────────────────┘
```

## Format Output

File output mengikuti format **EBAS NASA-Ames FFI 1001**:

- **NLHEAD** (jumlah baris header) dihitung otomatis dari struktur yang ditulis
- **NV** (jumlah variabel dependen): 4 untuk PM (dual method), 3 untuk O3; pada mode template mengikuti template
- **VSCAL/VMISS** jumlahnya selalu konsisten dengan NV
- **NNCOML** (jumlah baris metadata) dihitung otomatis
- Data waktu dalam satuan hari fraksional dari 1 Januari tahun berjalan
- Line ending: CRLF (`\r\n`)

### Mode Template

Pada mode template, seluruh struktur berkas diturunkan dari template yang diunggah:

| Elemen | Sumber |
| --- | --- |
| NV, VSCAL, VMISS, VNAME, judul kolom | Disalin verbatim dari template |
| NSCOML, MNAME, DX, XNAME | Dipertahankan dari template |
| Metadata | Nilai stasiun/stasiun-komputasi menggantikan nilai contoh template; kunci tak dikenal dipertahankan dan dilaporkan di halaman hasil |
| Format angka data | Diturunkan dari jumlah desimal token VMISS |
| Variabel tanpa sumber | Diisi token VMISS (kode missing) |
| Suhu | Dikonversi otomatis C ke K bila template meminta Kelvin |

Pemetaan variabel memakai tiga lapis: nama sama/sinonim dipetakan otomatis, nama mirip menjadi kandidat saran (skor kemiripan ditampilkan), nama tak dikenal ditampilkan untuk diputuskan staf. Variabel tanpa sumber tetap diisi kode missing sehingga konversi tidak pernah gagal hanya karena ada satu variabel yang belum terpetakan.

### Penanganan Flag

| Kode Flag | Arti    | Kondisi                                            |
| --------- | ------- | -------------------------------------------------- |
| `0.000`   | Valid   | Data ada, alarm OK atau tidak ada alarm            |
| `0.999`   | Missing | Tidak ada data (None/gap)                          |
| `0.111`   | Invalid | Data ada tapi alarm ALARM atau kode tidak dikenali |

## Konfigurasi Metadata

Metadata stasiun dan parameter (nama instrumen, method ref, dll.) dikonfigurasi di `converter_core.py`:

- **`STATION`** -- metadata stasiun (kode, koordinat, personil)
- **`PARAM_CONFIG`** -- konfigurasi per parameter (tabel DB, kolom, komponen EBAS, instrumen)

Untuk mengubah metadata (misalnya ganti nama originator, serial number instrumen, atau method ref), edit variabel-variabel tersebut di `converter_core.py`.

## Catatan Penting

1. **Ozon**: Metadata teknis ozon (instrument type `uv_abs`, model `400A`, method ref `ID01L_uv_ab`) adalah tebakan berdasarkan pola data di database. **Wajib dicocokkan** dengan template resmi ozon dari WDCA sebelum submit. Edit di `PARAM_CONFIG["o3"]` pada `converter_core.py`.

2. **Kode alarm**: Hanya kode `OK` dan `ALARM` yang dikenali saat ini. Jika ada kode alarm baru yang muncul di database, program akan melaporkannya di halaman hasil. Konfirmasi arti kode tersebut ke staf sebelum submit.

3. **Deployment**: `debug=True` aktif secara default (untuk pengembangan). Ubah ke `debug=False` di `app.py` sebelum dipakai secara produksi.

## Konteks

Dikembangkan sebagai bagian dari program magang di **Stasiun Pemantau Atmosfer Global (GAW) Bukit Kototabang, BMKG**, untuk mempercepat alur pelaporan data ke World Data Centre WMO/GAW.
