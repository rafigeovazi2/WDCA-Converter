# Dokumentasi Teknis - WDCA Data Converter

Dokumen ini adalah rujukan teknis lengkap untuk pemeliharaan dan pengembangan lanjutan sistem. Untuk ringkasan penggunaan, lihat `README.md`. Untuk panduan konvensi pengembangan, lihat `AGENT.md`.

## Daftar Isi

1. [Ringkasan Sistem](#1-ringkasan-sistem)
2. [Format Berkas EBAS NASA-Ames](#2-format-berkas-ebas-nasa-ames)
3. [Struktur Database Sumber](#3-struktur-database-sumber)
4. [Arsitektur Sistem](#4-arsitektur-sistem)
5. [Penjelasan Modul](#5-penjelasan-modul)
6. [Konfigurasi Metadata](#6-konfigurasi-metadata)
7. [Penentuan Flag Data](#7-penentuan-flag-data)
8. [Hasil Pengujian](#8-hasil-pengujian)
9. [Deployment dan Jaringan](#9-deployment-dan-jaringan)
10. [Troubleshooting](#10-troubleshooting)
11. [Rencana Pengembangan](#11-rencana-pengembangan)
12. [Konversi Berbasis Template](#12-konversi-berbasis-template)

---

## 1. Ringkasan Sistem

Sistem ini membaca data pengukuran atmosfer langsung dari database SQLite internal stasiun (`gawdata_full.db`) dan menghasilkan berkas EBAS NASA-Ames (`.nas`) yang siap diunggah ke World Data Centre for Aerosols. Tiga parameter didukung, yaitu PM10, PM2.5, dan ozon. Sistem dibungkus sebagai aplikasi web Flask sehingga staf cukup memilih parameter dan tahun melalui peramban, kemudian mengunduh berkas hasil konversi.

Sebelum sistem ini ada, penyusunan berkas EBAS dilakukan manual. Staf harus mengekstraksi data dari database, menyusun puluhan field metadata sesuai template resmi, dan menghitung nilai NLHEAD serta NNCOML dengan tangan. Proses ini memakan waktu dan rentan kesalahan hitung yang dapat menyebabkan berkas ditolak sistem pengunggahan WDCA.

## 2. Format Berkas EBAS NASA-Ames

Berkas EBAS NASA-Ames (FFI 1001) terdiri dari dua bagian, yaitu header metadata dan tabel data numerik. Struktur header ditentukan oleh beberapa nilai penghitung berikut.

| Nilai | Posisi | Fungsi |
|---|---|---|
| NLHEAD | Baris 1 | Jumlah total baris header |
| FFI | Baris 1 | Kode format, selalu 1001 |
| NV | Baris 10 | Jumlah variabel dependen (kolom data selain waktu) |
| VSCAL | Baris 11 | Faktor skala tiap variabel, jumlahnya harus sama dengan NV |
| VMISS | Baris 12 | Kode missing value tiap variabel, jumlahnya harus sama dengan NV |
| NSCOML | Setelah VNAME | Jumlah baris komentar khusus, umumnya 0 |
| NNCOML | Setelah NSCOML | Jumlah baris field metadata |

**NLHEAD dan NNCOML bersifat mutlak.** Sistem pengunggahan WDCA memakai keduanya untuk menentukan di baris ke berapa data numerik dimulai. Sistem ini menghitung keduanya secara otomatis dari jumlah baris yang benar-benar ditulis, bukan dari rumus tetap, sehingga tidak pernah meleset.

Perbedaan penting antar parameter terletak pada NV. Parameter PM menggunakan dua method reference sekaligus (dual method), sehingga NV bernilai 4 yang terdiri dari end_time, nilai metode pertama, nilai metode kedua, dan numflag. Parameter ozon hanya menggunakan satu method reference sehingga NV bernilai 3 yang terdiri dari end_time, nilai, dan numflag.

Waktu pada kolom data dinyatakan dalam hari fraksional dihitung dari 1 Januari tahun berjalan. Satu jam sama dengan 0.041667 hari. Baris akhir header adalah judul kolom data, dan baris setelahnya adalah data pertama.

## 3. Struktur Database Sumber

Database `gawdata_full.db` berukuran sekitar 1.15 GB dan memuat tiga tabel utama.

| Tabel | Parameter | Resolusi | Jumlah Baris | Kolom Nilai | Kolom Flag |
|---|---|---|---|---|---|
| tblpm10 | PM10 | 1 jam | 58.272 | PM10 | PM10flag |
| tblpm25 | PM2.5 | 1 jam | 58.272 | PM25 | PM25flag |
| tblo3_iq | Ozon | 1 menit | 3.496.320 | O3 | O3flag |

Ketiga tabel memiliki kolom `dtm` berisi waktu pengukuran dalam format `YYYY-MM-DD HH:MM:SS` dan kolom `Alarms` berisi kode alarm instrumen, umumnya bernilai `OK` atau `ALARM`. Rentang data tersedia dari tahun 2020 hingga 2026.

Karakteristik data tiap parameter menentukan perlakuan berbeda pada saat konversi. Data PM10 dan PM2.5 sudah per jam sehingga langsung ditulis ke berkas keluaran. Data ozon tersimpan per menit sehingga harus diagregasi menjadi rata-rata aritmetik per jam terlebih dahulu sesuai ketentuan `Statistics: arithmetic mean` pada format EBAS.

## 4. Arsitektur Sistem

```
                                    gawdata_full.db
                                          |
                                          v
┌───────────┐  pilih parameter   ┌──────────────────┐
│  Browser  │  dan tahun         │     app.py       │
│  (staf)   │ ─────────────────▶ │    (Flask)       │
│           │                    │                  │
│           │  statistik dan     │                  │
│           │  tautan unduh      │                  │
│           │ ◀───────────────── │                  │
└───────────┘                    └────────┬─────────┘
                                          │ memanggil
                                          ▼
                                 ┌──────────────────┐
                                 │ converter_core.py│
                                 │ (baca DB, agregasi│
                                 │  flag, bangun nas)│
                                 └──────────────────┘
                                          │
                                          v
                                 ┌──────────────────┐
                                 │   outputs/*.nas  │
                                 └──────────────────┘
```

Sistem terdiri dari dua lapisan yang terpisah jelas. Lapisan pertama adalah `converter_core.py` yang murni menangani logika konversi tanpa ketergantungan pada Flask. Lapisan kedua adalah `app.py` yang menyediakan antarmuka web dan memanggil fungsi `converter_core.convert()`. Pemisahan ini memudahkan pengujian logika secara independen serta memungkinkan modul inti dijalankan langsung dari baris perintah bila diperlukan.

## 5. Penjelasan Modul

### 5.1 converter_core.py

| Fungsi | Tugas |
|---|---|
| `to_float_or_none(v)` | Mengubah nilai dari database menjadi float, mengembalikan None untuk nilai kosong atau tidak valid |
| `connect_db(db_path)` | Membuka koneksi SQLite dalam mode read-only |
| `get_available_years(db_path)` | Mengambil daftar tahun yang tersedia pada tiap tabel untuk mengisi dropdown tahun |
| `fetch_hourly_rows(...)` | Mengambil data per jam langsung untuk PM10 dan PM2.5 dengan filter rentang tanggal |
| `fetch_and_aggregate_hourly(...)` | Mengelompokkan data per menit ozon ke keranjang per jam lalu menghitung rata-rata aritmetik nilai valid |
| `fill_hourly_gaps(rows)` | Mengisi jam yang hilang agar kesinambungan waktu terjaga, jam kosong diberi nilai None |
| `derive_ebas_flag(row, unknown_codes)` | Memetakan kode alarm instrumen ke kode flag EBAS |
| `format_metadata_block(...)` | Menyusun blok metadata NNCOML sesuai template resmi WDCA |
| `build_nas_content(param_key, rows)` | Menyusun seluruh berkas NASA-Ames beserta perhitungan otomatis NLHEAD, NV, VSCAL, VMISS, dan NNCOML |
| `convert(db_path, param_key, year)` | Fungsi orkestrator yang dipanggil aplikasi web |

### 5.2 app.py

| Route | Method | Fungsi |
|---|---|---|
| `/` | GET | Menampilkan halaman utama berisi status database, pilihan parameter, dan pilihan tahun |
| `/convert` | POST | Memanggil `converter_core.convert()`, menyimpan hasil ke `outputs/`, menampilkan halaman hasil |
| `/download/<filename>` | GET | Mengirim berkas hasil sebagai unduhan |

Konfigurasi penting, `app.run(host="0.0.0.0", port=5000)` membuat server dapat diakses dari komputer lain di jaringan lokal.

### 5.3 templates/

`index.html` menampilkan status koneksi database, dropdown parameter (PM10, PM2.5, Ozon), dropdown tahun yang terisi otomatis dari database, serta informasi rentang tahun tersedia per parameter. `result.html` menampilkan ringkasan statistik konversi meliputi nama berkas, NLHEAD, NV, rentang data, jumlah baris, rincian data valid, kosong, dan tidak valid, peringatan kode alarm yang belum dikenali, serta tautan unduh.

## 6. Konfigurasi Metadata

Seluruh metadata yang ditulis ke berkas keluaran berada di `converter_core.py` dalam dua variabel.

### 6.1 STATION

Memuat identitas stasiun meliputi `station_code` (ID1013R), `platform_code` (ID1013S), `lab_code` (ID01L), koordinat, personil originator dan submitter, serta nama stasiun Bukit Kototabang.

### 6.2 PARAM_CONFIG

Memuat konfigurasi per parameter. Setiap entri berisi nama tabel database, kolom nilai dan flag, komponen EBAS, satuan, matriks, tipe dan model instrumen, method reference, kode missing value, serta penanda apakah parameter memerlukan agregasi.

| Konfigurasi | PM10 | PM2.5 | Ozon |
|---|---|---|---|
| Tabel | tblpm10 | tblpm25 | tblo3_iq |
| Component | pm10_mass | pm25_mass | ozone |
| Unit | ug/m3 | ug/m3 | nmol/mol |
| Matrix | pm10 | pm25 | air |
| Instrument type | beta_gauge_particulate_sampler | beta_gauge_particulate_sampler | uv_abs |
| Method ref | ID01L_pm10_lvs | ID01L_pm25_lvs | ID01L_uv_ab |
| NV output | 4 (dual method) | 4 (dual method) | 3 |

**Perhatian untuk ozon.** Nilai instrument type, model, dan method reference ozon masih berdasarkan tebakan dari pola data di database, seperti keberadaan kolom IntensityA dan BenchTemp yang merupakan ciri khas UV photometer. Nilai-nilai ini wajib dikonfirmasi ke template resmi WDCA sebelum berkas ozon disubmit. Ubah langsung pada `PARAM_CONFIG["o3"]` bila terdapat perbedaan.

## 7. Penentuan Flag Data

Sistem menerjemahkan kondisi data dan kode alarm instrumen menjadi kode flag standar EBAS.

| Flag | Arti | Kondisi |
|---|---|---|
| 0.000 | Valid | Data ada dan alarm berkode OK atau tidak ada alarm |
| 0.999 | Missing | Tidak ada nilai, termasuk jam hasil gap filling |
| 0.111 | Invalid | Data ada tetapi alarm berkode ALARM atau kode yang belum dikenali |

Pemetaan kode alarm didefinisikan pada `KNOWN_ALARM_CODES` yang saat ini mencakup `OK` dan `ALARM`. Apabila muncul kode alarm baru di database, sistem tidak menebak diam-diam melainkan melaporkannya pada halaman hasil sehingga staf dapat mengonfirmasi artinya terlebih dahulu.

Pada agregasi ozon, jam dianggap valid apabila terdapat minimal satu nilai numerik dalam jam tersebut dan rata-rata dihitung dari nilai-nilai valid saja. Apabila seluruh menit dalam satu jam tidak memiliki nilai, jam tersebut diberi flag missing.

## 8. Hasil Pengujian

Pengujian dilakukan dengan data riil dari database stasiun untuk tahun 2026.

| Parameter | NLHEAD | NV | Total Baris | Valid | Missing | Invalid |
|---|---|---|---|---|---|---|
| PM10 | 84 | 4 | 5.664 | 5.376 | 288 | 0 |
| PM2.5 | 84 | 4 | 5.664 | 5.353 | 311 | 0 |
| Ozon | 83 | 3 | 5.664 | 5.664 | 0 | 0 |

Verifikasi struktur dilakukan dengan memastikan baris terakhir header adalah judul kolom data dan baris setelahnya adalah data pertama, sesuai konvensi NASA-Ames. Struktur keluaran PM10 juga dibandingkan langsung dengan berkas referensi stasiun dan menunjukkan kesesuaian pada NLHEAD, NV, VSCAL, VMISS, dan urutan field metadata.

## 9. Deployment dan Jaringan

- **Akses LAN.** `host="0.0.0.0"` membuat server dapat diakses perangkat lain di jaringan yang sama selama router tidak melakukan port forwarding ke internet.
- **IP statis.** Mintalah admin jaringan memberi IP statis pada komputer server agar alamat aplikasi tetap dan dapat di bookmark staf.
- **Mode debug.** `debug=True` aktif untuk pengembangan. Ubah menjadi `debug=False` di `app.py` sebelum dipakai operasional karena mode debug menyisakan console interaktif pada halaman galat.
- **Menyala otomatis.** Untuk pemakaian jangka panjang, gunakan Windows Task Scheduler dengan trigger At Startup yang menjalankan `pythonw.exe` dengan argumen path ke `app.py`.

## 10. Troubleshooting

| Gejala | Penyebab | Solusi |
|---|---|---|
| Halaman menampilkan pesan database tidak ditemukan | `gawdata_full.db` tidak berada di folder yang sama dengan `app.py` | Letakkan database di folder proyek atau sesuaikan `DB_PATH` di `app.py` |
| Konversi gagal dengan pesan tidak ada data | Tidak ada baris pada tabel untuk tahun yang dipilih | Pilih tahun lain atau periksa isi database |
| Halaman hasil memunculkan peringatan kode alarm tidak dikenali | Muncul kode alarm baru selain OK dan ALARM | Konfirmasi arti kode ke staf lalu tambahkan ke `KNOWN_ALARM_CODES` di `converter_core.py` |
| Port 5000 sudah dipakai | Ada instance server lain yang berjalan | Matikan proses Python lain melalui Task Manager lalu jalankan ulang |
| Akses dari komputer lain gagal | Firewall memblokir port 5000 | Izinkan port 5000 pada firewall Windows |
| Muncul berkas gawdata_full.db-shm dan db-wal | Berkas WAL milik SQLite yang dibuat saat koneksi dibuka | Biarkan, berkas ini sementara dan dikelola SQLite |

## 11. Rencana Pengembangan

1. Konfirmasi metadata teknis ozon ke template resmi WDCA, mencakup component, unit, instrument type, model, dan method reference, kemudian perbarui `PARAM_CONFIG["o3"]`.
2. Perluas pemetaan kode alarm pada `KNOWN_ALARM_CODES` seiring ditemukannya kode baru pada database.
3. Tambahkan parameter baru (misalnya aerosol optical depth atau black carbon) cukup dengan entri baru pada `PARAM_CONFIG` selama pola datanya serupa.
4. Integrasi pemeriksaan otomatis berkas keluaran terhadap template resmi sebagai verifikasi akhir sebelum submit.
5. Kembangkan modul serupa untuk data radiasi (WRDC) dan gas rumah kaca (WDCGG) yang formatnya kemungkinan berbeda dari NASA-Ames.

## 12. Konversi Berbasis Template

Bagian ini menjelaskan mode template yang membuat sistem tidak lagi bergantung pada struktur yang ditulis tetap di kode.

### 12.1 Masalah yang Diselesaikan

Pada mode bawaan, struktur keluaran (NV, VNAME, VMISS, daftar 66 field metadata, urutan metadata) tersimpan di `converter_core.py`. Bila WDCA mengubah template, misalnya menambah kolom tekanan dan suhu seperti pada contoh template PM (NV=7) atau menambah field kalibrasi seperti pada template ozon, kode harus diedit ulang. Mode template memindahkan sumber kebenaran struktur ke berkas template yang diunggah staf, sehingga perubahan template tidak memerlukan perubahan kode.

### 12.2 Alur Kerja

```
staf memilih parameter+tahun
        |
        v
unggah template .nas  --->  template_parser.parse_template()
        |                    (NLHEAD, NV, VSCAL, VMISS, VNAME,
        |                     metadata, judul kolom)
        v
propose_mapping()  --->  fuzzy matching per variabel template
        |                 auto (skor >= 0.75), saran (0.40..0.75),
        |                 tidak dikenali (< 0.40)
        v
halaman konfirmasi  --->  staf memeriksa/mengubah usulan
        |
        v
build_from_template()  --->  baca DB, gap fill, konversi satuan,
        |                     susun header+metadata dari template,
        |                     hitung NLHEAD/NNCOML otomatis
        v
berkas .nas siap unduh
```

### 12.3 Pemetaan Variabel (Fuzzy Matching)

Setiap baris VNAME template diurai menjadi nama komponen dan satuan (misal `pm10_mass, ug/m3, Method ref=...` menjadi komponen `pm10_mass` dan satuan `ug/m3`). Variabel khusus `end_time` dan `numflag` ditangani sistem secara otomatis.

Skor kemiripan dihitung dengan tiga sinyal yang digabung: normalisasi nama (`o3` menjadi `ozone`, `pm25` menjadi `pm25_mass` melalui tabel sinonim), rasio kemiripan urutan karakter `difflib.SequenceMatcher`, dan irisan token (Jaccard pada token nama). Bonus kecil diberikan bila satuan template sama dengan satuan sumber.

| Rentang skor | Status | Perlakuan |
|---|---|---|
| >= 0.75 | otomatis | Dipetakan langsung, tetap bisa diubah staf |
| 0.40 sampai 0.75 | perlu konfirmasi | Ditampilkan sebagai kandidat dengan skor |
| < 0.40 | tidak dikenali | Ditampilkan untuk diputuskan staf |

Variabel yang akhirnya tidak dipilih sumbernya tetap muncul pada berkas keluaran dengan isi token VMISS (kode missing), sehingga kegagalan memetakan satu variabel tidak membatalkan seluruh konversi.

### 12.4 Aturan Penyusunan Keluaran

| Elemen | Sumber pada mode template |
|---|---|
| NV, VSCAL, VMISS, VNAME, judul kolom, NSCOML, MNAME, XNAME | Disalin dari template |
| Baris 2 sampai 4 (ONAME, ORG, SNAME) | STATION (identitas stasiun sendiri) |
| Metadata `Key: Value` | Nilai stasiun/komputasi menggantikan nilai contoh template; kunci tak dikenal dipertahankan dan dilaporkan; kunci pada `METADATA_BLANK_KEYS` dikosongkan |
| Format angka data | Jumlah desimal token VMISS (dibatasi 2 sampai 6) |
| Suhu | Dikonversi C ke K bila template meminta Kelvin (`UNIT_CONVERSIONS`) |
| NLHEAD, NNCOML | Dihitung ulang otomatis, diverifikasi dengan asersi internal |

### 12.5 Sumber Data yang Dikenali (DATA_SOURCES)

`pm10_mass`, `pm25_mass`, `ozone` (nilai pengukuran utama), serta variabel meteorologi dari `tblpm10`: `pressure` (BP), `temperature` (AT), `relative_humidity` (RH), `wind_speed` (WS), `wind_direction` (WD). Menambah sumber baru cukup menambah entri registry, tanpa mengubah logika.

### 12.6 Pengujian

Self-check `check_template_flow.py` memverifikasi: parsing kedua template resmi (NV=7 dan NV=3), hasil fuzzy mapping (pm10_mass, pressure, temperature, ozone otomatis; komponen asing `black_carbon_absorption` tidak terpetakan otomatis), konversi ozon via template dengan nilai identik mode bawaan, pengisian VMISS untuk variabel tak terpetakan, dan keutuhan mode cepat. Jalankan `python check_template_flow.py`, semua asersi lolos berarti alur sehat.

### 12.7 Keterbatasan yang Diketahui

1. Variabel yang belum ada di `DATA_SOURCES` selalu memerlukan keputusan staf; sistem tidak pernah menebak pemetaan lintas tabel secara diam-diam.
2. Template dengan struktur waktu berbeda (misal DX bukan per jam) akan tetap ditulis per jam karena data di-gap-fill; kasus ini belum menjadi kebutuhan riil.
3. Presisi flag mengikuti format tetap `0.xxx`; bila template menuntut presisi berbeda pada numflag, perlu penyesuaian kecil di loop data.
