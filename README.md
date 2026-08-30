<div align="center">
  <img src="D:/MAGANG/WDCA_Converter/BMKG.png" alt="BMKG Logo" width="100"/>
  
<div align="center">
  <img src="D:\MAGANG\WDCA_Converter\GAW.png" alt="GAW Logo" width="100"/>

# WDCA Data Converter - Stasiun GAW Bukit Kototabang

Aplikasi web internal untuk mengkonversi data dari database SQLite (`gawdata_full.db`) ke format EBAS NASA-Ames (.nas) siap upload ke **WDCA (World Data Centre for Aerosols)**.

## Parameter yang Didukung

| Parameter | Tabel Database | Resolusi Sumber | Resolusi Output              |
| --------- | -------------- | --------------- | ---------------------------- |
| PM10      | `tblpm10`      | 1 jam           | 1 jam                        |
| PM2.5     | `tblpm25`      | 1 jam           | 1 jam                        |
| Ozon (O3) | `tblo3_iq`     | 1 menit         | 1 jam (diagregasi rata-rata) |

Data tersedia dari tahun **2020 s/d 2026** (tergantung isi database).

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
4. Klik **Konversi ke Format EBAS**
5. Periksa ringkasan statistik (jumlah data valid/missing/invalid)
6. Download file `.nas`

## Struktur Proyek

```
WDCA_Converter/
├── app.py                  # Server web (Flask)
├── converter_core.py       # Logika inti konversi (DB -> NASA-Ames)
├── gawdata_full.db         # Database SQLite sumber data
├── DataConverter.bat       # Peluncur otomatis
├── requirements.txt        # Dependency (Flask)
├── README.md               # Dokumentasi ini
├── Template_Ozone.nas      # Referensi template WDCA untuk ozon
├── Template_PM.nas         # Referensi template WDCA untuk PM
├── outputs/                # Hasil konversi tersimpan di sini
└── templates/
    ├── index.html          # Halaman utama (pilih parameter & tahun)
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
- **NV** (jumlah variabel dependen): 4 untuk PM (dual method), 3 untuk O3
- **VSCAL/VMISS** jumlahnya selalu konsisten dengan NV
- **NNCOML** (jumlah baris metadata) dihitung otomatis
- Data waktu dalam satuan hari fraksional dari 1 Januari tahun berjalan
- Line ending: CRLF (`\r\n`)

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
