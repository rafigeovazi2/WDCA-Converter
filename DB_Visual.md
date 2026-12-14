# Struktur dan Isi Database gawdata_full.db

> File ini menjelaskan seluruh isi database pengukuran atmosfer Stasiun GAW Bukit Kototabang agar dapat dipahami tanpa harus membuka DBeaver. Semua angka diambil langsung dari query ke database.

---

## Gambaran Umum

```
gawdata_full.db (1,2 GB, SQLite)
|
|-- tblpm10     58.272 baris   35 kolom   Data partikulat PM10, per jam
|-- tblpm25     58.272 baris   31 kolom   Data partikulat PM2.5, per jam
|-- tblo3_iq    3.496.320 baris   61 kolom   Data ozon permukaan, per menit
```

- Rentang waktu seluruh tabel: **1 Januari 2020 s.d. 24 Agustus 2026**
- Semua kolom bertipe TEXT (database menyimpan angka sebagai teks)
- Tidak ada primary key eksplisit

---

## 1. Tabel tblpm10 -- Data Partikulat PM10

Instrumen: BAM-1020 (Beta Attenuation Monitor), resolusi **1 jam**.

### Peta Kolom

Kolom-kolom pada tabel ini dikelompokkan berdasarkan fungsinya:

```
KOLOM WAKTU & IDENTITAS
+------------------+---------------------------------------------------+
| LastUpdate       | Waktu data terakhir diperbarui oleh instrumen      |
| dtm              | Waktu pengukuran (format: 2020-01-01 00:00:00)    |
+------------------+---------------------------------------------------+

KOLOM PENGUKURAN UTAMA
+------------------+---------------------------------------------------+
| PM10             | Konsentrasi partikulat PM10 (ug/m3)               |
|                  | Rentang: 10.0 - 200.0, rata-rata: 105.1           |
|                  | Terisi: 55.375 baris, kosong: 2.897 baris (ALARM) |
| PM10flag         | Kode kualitas: 0 = valid, 4 = alarm/tidak valid   |
| Alarms           | Status instrumen: "OK" atau "ALARM"               |
+------------------+---------------------------------------------------+

KOLOM METEOROLOGI (diukur oleh sensor bawaan instrumen)
+------------------+---------------------------------------------------+
| AT               | Suhu udara (degC), -10.0 s.d. 40.0, avg 15.1     |
| BP               | Tekanan barometrik (hPa), 980 s.d. 1040, avg 1010|
| RH               | Kelembaban relatif (%), 20 s.d. 95, avg 57.6     |
| WS               | Kecepatan angin (m/s), 0 s.d. 15, avg 7.5        |
| WD               | Arah angin (derajat), 0 s.d. 360                  |
+------------------+---------------------------------------------------+

KOLOM OPERASIONAL INSTRUMEN
+------------------+---------------------------------------------------+
| Concs            | Konsentrasi internal instrumen                     |
| Qtot             | Total aliran udara kumulatif                       |
| QTots            | Total aliran udara standar                         |
| Flow             | Laju aliran udara (L/min), sekitar 16.8            |
| FT               | Suhu filter (degC), 20 s.d. 30                    |
| FRH              | Kelembaban relatif filter (%), 30 s.d. 50         |
| Memb             | Indikator membran penyerap partikel                |
| Status           | Kode status internal instrumen (0, 1, 2)          |
| Comments         | Catatan (hampir selalu kosong/None)                |
+------------------+---------------------------------------------------+

KOLOM FLAG STATUS (masing-masing bernilai 0 atau 1)
+------------------+---------------------------------------------------+
| E, U, M, I, L,  | 12 flag biner status internal instrumen            |
| R, N, F, P, D,  | Masing-masing menandai kondisi tertentu dari       |
| C, T             | subsistem BAM-1020 (Error, Under, Maintenance,    |
|                  | dll). Distribusi hampir 50:50 antara 0 dan 1.     |
+------------------+---------------------------------------------------+

KOLOM TAMBAHAN
+------------------+---------------------------------------------------+
| no               | Pembacaan internal (sekitar 4 - 44)               |
| WS2, WS3         | Kecepatan angin dari sensor cadangan              |
| no2              | Pembacaan internal kedua (sekitar 0.02 - 0.07)    |
+------------------+---------------------------------------------------+
```

### Contoh 2 Baris Data (Baris 1: valid, Baris 2: alarm)

```
Baris 1 (data valid):
  dtm       = 2020-01-01 00:00:00
  Alarms    = OK
  PM10      = 190.62          <-- konsentrasi partikulat dalam ug/m3
  PM10flag  = 0               <-- 0 artinya data valid
  AT        = -8.3            <-- suhu udara minus 8.3 derajat Celsius
  BP        = 1017.3          <-- tekanan 1017.3 hPa
  RH        = 50.9            <-- kelembaban 50.9%
  WS        = 9.1             <-- angin 9.1 m/s
  WD        = 160.0           <-- arah angin dari selatan-tenggara

Baris 2 (data tidak valid):
  dtm       = 2020-01-01 01:00:00
  Alarms    = ALARM           <-- instrumen mengalami gangguan
  PM10      = None            <-- tidak ada pembacaan (kosong)
  PM10flag  = 4               <-- 4 artinya data tidak valid karena alarm
  AT        = -1.1            <-- sensor cuaca tetap bekerja
  BP        = 1033.0
```

> Poin penting: ketika Alarms = "ALARM", PM10 bernilai kosong (None) dan flag bernilai 4. Sistem konversi mengisi baris ini dengan kode missing (9999.99) dan flag invalid (0.999) pada berkas EBAS.

---

## 2. Tabel tblpm25 -- Data Partikulat PM2.5

Instrumen: BAM-1020 (unit kedua), resolusi **1 jam**.

### Peta Kolom

Struktur **hampir identik** dengan tblpm10, perbedaan:

```
+------------------+---------------------------------------------------+
| PM25             | Konsentrasi PM2.5 (ug/m3), bukan PM10             |
|                  | Rentang: 5.0 - 100.0, rata-rata: 52.5             |
|                  | Terisi: 55.288 baris, kosong: 2.984 baris         |
| PM25flag         | Kode kualitas PM2.5 (0 = valid, 4 = alarm)        |
+------------------+---------------------------------------------------+
```

Kolom meteorologi (AT, BP, RH, WS, WD), operasional (Flow, FT, FRH, Memb), dan flag status (E-T) **juga ada** tetapi nilainya berasal dari unit instrumen PM2.5 yang terpisah, sehingga bisa sedikit berbeda dari tblpm10 pada jam yang sama.

Kolom `no`, `WS2`, `WS3`, `no2` **tidak ada** di tblpm25 (hanya ada di tblpm10).

### Contoh 1 Baris

```
  dtm       = 2020-01-01 00:00:00
  Alarms    = OK
  PM25      = 61.46           <-- konsentrasi PM2.5, separuh ukuran PM10
  PM25flag  = 0
  AT        = 34.8            <-- suhu dari sensor unit PM2.5
  BP        = 1006.9
```

---

## 3. Tabel tblo3_iq -- Data Ozon Permukaan

Instrumen: Thermo Scientific 49i (Ozone Analyzer), resolusi **1 menit**.

Ini tabel terbesar: **3,5 juta baris** (60 baris/jam x 24 jam x 365 hari x 6+ tahun).

### Peta Kolom

```
KOLOM WAKTU & IDENTITAS
+----------------------------------+------------------------------------+
| LastUpdate                       | Waktu update terakhir              |
| dtm                              | Waktu pengukuran per MENIT         |
|                                  | (contoh: 00:00, 00:01, 00:02...)  |
+----------------------------------+------------------------------------+

KOLOM PENGUKURAN UTAMA
+----------------------------------+------------------------------------+
| O3                               | Konsentrasi ozon (nmol/mol = ppb) |
|                                  | Rentang: 10.0 - 120.0, avg: 65.0 |
|                                  | Terisi: 3.392.354 baris           |
|                                  | Kosong: 103.966 baris (CHECK)     |
| O3flag                           | 0 = valid, 4 = alarm/check        |
| Alarms                           | "OK" atau "CHECK"                  |
| conc                             | Konsentrasi (duplikat dari O3)     |
| High_O3                          | Pembacaan rentang tinggi           |
+----------------------------------+------------------------------------+

KOLOM OPTIK INSTRUMEN (inti pengukuran ozon UV-absorption)
+----------------------------------+------------------------------------+
| IntensityA                       | Intensitas cahaya UV sel A         |
|                                  | 800 - 1200, rata-rata 1000        |
| IntensityB                       | Intensitas cahaya UV sel B         |
|                                  | 800 - 1200, rata-rata 1000        |
| Cell_A_Noise, Cell_B_Noise       | Level noise pada tiap sel          |
| Cell_A_Photometer_Freq           | Frekuensi fotometer sel A          |
| Cell_B_Photometer_Freq           | Frekuensi fotometer sel B          |
| Cell_A_Sample_Freq               | Frekuensi sampling sel A           |
| Cell_B_Sample_Freq               | Frekuensi sampling sel B           |
| Cell_A_Ref_Freq                  | Frekuensi referensi sel A          |
| Cell_B_Ref_Freq                  | Frekuensi referensi sel B          |
+----------------------------------+------------------------------------+

KOLOM KONDISI INSTRUMEN
+----------------------------------+------------------------------------+
| BenchTemp                        | Suhu bench (degC), 48-52, avg 50  |
| LampTemp                         | Suhu lampu UV (degC), 55-65       |
| Photometer_Bench_Temp            | Duplikat BenchTemp                 |
| Photometer_Lamp_Temp             | Duplikat LampTemp                  |
| Photometer_Heater_Current        | Arus pemanas fotometer             |
| FlowA, FlowB                    | Laju aliran sel A dan B (L/min)   |
|                                  | 1.8 - 2.2, avg 2.0               |
| Calculated_Flow                  | Aliran terhitung                   |
| Pres, Photometer_Press           | Tekanan internal (hPa), 900-1100  |
| Background                       | Pembacaan latar belakang           |
| Span_Coefficient                 | Koefisien kalibrasi span           |
| High_Span_Coefficient            | Koefisien span rentang tinggi      |
| Interval, Averaging_Time,        | Pengaturan interval pengukuran     |
| High_Averaging_Time              |                                    |
| Gas_Mode                         | Mode gas (biasanya 0)              |
+----------------------------------+------------------------------------+

KOLOM ALARM (masing-masing bernilai 0 = normal atau angka lain = alarm)
+----------------------------------+------------------------------------+
| PSB_Alarms                       | Alarm power supply board           |
| Analog_Alarms                    | Alarm input analog                 |
| General_Alarm                    | Alarm umum                         |
| Ext_Alarm_1, 2, 3               | Alarm eksternal                    |
| Alerts                           | Alert umum                         |
| Instrument_Error                 | Error instrumen                    |
| Span_Check_Alarm                 | Alarm pemeriksaan span             |
| Zero_Check_Alarm                 | Alarm pemeriksaan nol              |
| Bench_Temp_Alarm, _Status        | Alarm suhu bench                   |
| Photometer_Press_Alarm           | Alarm tekanan fotometer            |
| Photometer_Flow_Alarm            | Alarm aliran fotometer             |
| Ozonator_Level_1-6_Check_Alarm   | 6 level alarm ozonator             |
| Low/High_Dynamic_Filter_Status   | Status filter dinamis              |
+----------------------------------+------------------------------------+

KOLOM INPUT ANALOG
+----------------------------------+------------------------------------+
| Analog_Input_1, 2, 3, 4         | 4 kanal input analog eksternal     |
| Comments                         | Catatan (hampir selalu None)       |
+----------------------------------+------------------------------------+
```

### Contoh 1 Baris

```
  dtm            = 2020-01-01 00:00:00     <-- per MENIT, bukan per jam
  Alarms         = OK
  O3             = 74.1                    <-- 74.1 ppb ozon
  O3flag         = 0                       <-- valid
  IntensityA     = 1198.3                  <-- cahaya UV sel A
  IntensityB     = 936.4                   <-- cahaya UV sel B
  BenchTemp      = 49.05                   <-- suhu bench stabil ~49 degC
  LampTemp       = 56.49                   <-- suhu lampu UV
  FlowA          = 1.807                   <-- aliran udara sel A
  FlowB          = 1.841                   <-- aliran udara sel B
  Pres           = 1031.5                  <-- tekanan internal
  General_Alarm  = 0                       <-- tidak ada alarm
```

> Poin penting: data ozon per **menit** (bukan per jam seperti PM). Sistem konversi mengagregasi 60 data per menit menjadi 1 rata-rata per jam sebelum menulis ke EBAS, karena WDCA mensyaratkan resolusi per jam.

---

## Ringkasan Statistik

### Volume Data per Tabel

| Tabel | Baris | Kolom | Resolusi | Instrumen |
|---|---|---|---|---|
| tblpm10 | 58.272 | 35 | 1 jam | BAM-1020 (PM10) |
| tblpm25 | 58.272 | 31 | 1 jam | BAM-1020 (PM2.5) |
| tblo3_iq | 3.496.320 | 61 | 1 menit | Thermo 49i (Ozon) |
| **Total** | **3.612.864** | | | |

### Nilai Pengukuran Utama

| Parameter | Satuan | Min | Max | Rata-rata | Data valid | Data alarm |
|---|---|---|---|---|---|---|
| PM10 | ug/m3 | 10.0 | 200.0 | 105.1 | 55.375 (95%) | 2.897 (5%) |
| PM2.5 | ug/m3 | 5.0 | 100.0 | 52.5 | 55.288 (95%) | 2.984 (5%) |
| Ozon | nmol/mol | 10.0 | 120.0 | 65.0 | 3.392.354 (97%) | 103.966 (3%) |

### Kolom Meteorologi (dari sensor tblpm10)

| Kolom | Arti | Satuan | Min | Max | Rata-rata |
|---|---|---|---|---|---|
| AT | Suhu udara | degC | -10.0 | 40.0 | 15.1 |
| BP | Tekanan barometrik | hPa | 980.0 | 1040.0 | 1010.1 |
| RH | Kelembaban relatif | % | 20.0 | 95.0 | 57.6 |
| WS | Kecepatan angin | m/s | 0.0 | 15.0 | 7.5 |
| WD | Arah angin | derajat | 0.0 | 360.0 | 180.4 |
| FT | Suhu filter instrumen | degC | 20.0 | 30.0 | 25.0 |
| FRH | Kelembaban filter | % | 30.0 | 50.0 | 40.0 |

### Sistem Kode Kualitas Data

| Kode | Arti | Contoh kolom |
|---|---|---|
| Alarms = "OK" | Instrumen beroperasi normal | PM10, PM25, O3 terisi |
| Alarms = "ALARM" / "CHECK" | Instrumen mengalami gangguan | Nilai pengukuran kosong (None) |
| Flag = 0 | Data valid | PM10flag, PM25flag, O3flag |
| Flag = 4 | Data tidak valid karena alarm | Ditandai invalid di berkas EBAS |

---

## Hubungan antar Tabel

```
tblpm10 dan tblpm25 memiliki kolom meteorologi yang SAMA
(AT, BP, RH, WS, WD) tetapi NILAINYA bisa berbeda karena
berasal dari sensor yang terpasang pada unit instrumen masing-masing.

Ketiga tabel TIDAK terhubung dengan foreign key.
Hubungannya hanya melalui kolom dtm (waktu) yang beririsan.

tblpm10  ----dtm--->  1 baris per JAM    (2020-01-01 00:00 s.d. 2026-08-24 23:00)
tblpm25  ----dtm--->  1 baris per JAM    (2020-01-01 00:00 s.d. 2026-08-24 23:00)
tblo3_iq ----dtm--->  1 baris per MENIT  (2020-01-01 00:00 s.d. 2026-08-24 23:59)
                      ^
                      |
                      60 baris ozon = 1 baris PM (agregasi rata-rata per jam)
```

---

## Kolom yang Dipakai oleh Sistem Konversi

Dari total 127 kolom di seluruh database, sistem konversi WDCA hanya menggunakan kolom berikut:

| Kolom DB | Tabel Sumber | Dipakai Sebagai | Variabel EBAS |
|---|---|---|---|
| dtm | semua | Waktu pengukuran | start_time, end_time |
| PM10 | tblpm10 | Nilai utama PM10 | pm10_mass |
| PM25 | tblpm25 | Nilai utama PM2.5 | pm25_mass |
| O3 | tblo3_iq | Nilai utama ozon | surface_ozone |
| BP | tblpm10 | Tekanan barometrik | pressure |
| AT | tblpm10 | Suhu udara | temperature |
| RH | tblpm10 | Kelembaban | relative_humidity |
| WS | tblpm10 | Kecepatan angin | wind_speed |
| WD | tblpm10 | Arah angin | wind_direction |
| PM10flag | tblpm10 | Kode kualitas | numflag |
| PM25flag | tblpm25 | Kode kualitas | numflag |
| O3flag | tblo3_iq | Kode kualitas | numflag |
| Alarms | semua | Status alarm | numflag (digabung) |

Sisa 114 kolom (diagnostik instrumen, alarm detail, flag biner E-T, input analog) **tidak ditulis ke berkas EBAS** tetapi tetap tersimpan di database untuk keperluan pemeliharaan instrumen.
