# AGENT.md

Panduan ini ditujukan untuk AI coding assistant atau developer manusia yang akan mengerjakan repo ini. Baca file ini dulu sebelum mengubah kode.

## Ringkasan Proyek

Aplikasi web internal (Flask) yang mengkonversi data pengukuran atmosfer dari database SQLite (`gawdata_full.db`) ke berkas EBAS NASA-Ames (`.nas`) siap unggah ke World Data Centre for Aerosols. Mendukung tiga parameter, yaitu PM10 dan PM2.5 yang tersimpan per jam serta ozon yang tersimpan per menit dan harus diagregasi ke per jam. Dipakai staf non-programmer melalui peramban di jaringan lokal stasiun.

Untuk konteks lengkap dan alasan desain, baca `DOCUMENTATION.md`. Untuk quick start, baca `README.md`.

## Peta File

| File | Peran | Boleh diubah bebas |
|---|---|---|
| `converter_core.py` | Logika inti konversi DB ke NASA-Ames | Hati-hati, ini jantung sistem, lihat aturan di bawah |
| `app.py` | Server web, routing, unduh berkas | Ya, relatif aman selama kontrak `converter_core.convert(db_path, param_key, year)` tidak berubah |
| `templates/*.html` | Tampilan web | Ya, bebas |
| `DataConverter.bat` | Peluncur Windows | Ya, bebas |
| `gawdata_full.db` | Database sumber, 1.15 GB | Jangan diubah, dibuka read-only |

## Aturan Kritis untuk converter_core.py

1. **NLHEAD dan NNCOML WAJIB dihitung dari jumlah baris yang benar-benar ditulis.** Jangan pernah memakai rumus tetap seperti `16 + len(metadata) + 1` yang dulu terbukti meleset. Pendekatan yang benar ada di `build_nas_content()`, yaitu menyusun `fixed_header` dengan placeholder `None` di indeks 0, menghitung `nlhead = len(fixed_header) + len(metadata_lines) + 1`, baru mengisi baris pertama. Verifikasi akhir yang benar, baris ke-NLHEAD harus berisi judul kolom data dan baris berikutnya adalah data pertama.

2. **Jumlah token VSCAL dan VMISS harus persis sama dengan NV.** Parameter PM memakai NV=4 (dual method sehingga nilainya ditulis dua kali), parameter ozon memakai NV=3. `build_nas_content()` sudah memuat `assert` untuk kedua konsistensi ini. Jangan hapus assert tersebut.

3. **Line ending harus CRLF (`\r\n`).** Berkas EBAS asli memakai CRLF. `convert()` menggabungkan semua baris dengan `"\r\n".join(...)`. Jangan mengandalkan default `\n`.

4. **Koneksi database harus read-only.** Gunakan `sqlite3.connect(f"file:{path}?mode=ro", uri=True)` seperti di `connect_db()`. Database sumber adalah aset stasiun, sistem ini tidak boleh pernah menulis ke dalamnya.

5. **Data ozon wajib diagregasi, data PM tidak.** Penentuannya lewat flag `needs_aggregation` pada `PARAM_CONFIG`. Jangan mengubah perilaku agregasi di `fetch_and_aggregate_hourly()` tanpa memahami konsekuensinya. Aturan saat ini, rata-rata dihitung hanya dari nilai valid (bukan None) dan jam tanpa satu pun nilai valid diberi flag missing, bukan invalid.

6. **Gap filling menjaga kesinambungan waktu.** `fill_hourly_gaps()` memastikan setiap jam dalam rentang memiliki baris meski berisi None. Berkas EBAS tahunan tidak boleh melompati jam. Jangan menghapus fungsi ini atau mengubah urutan pemanggilannya.

7. **Kode alarm yang belum dikenali tidak boleh ditebak.** `derive_ebas_flag()` menambahkan kode asing ke `unknown_codes` sehingga dilaporkan di halaman hasil. Jangan menambahkan kode baru ke `KNOWN_ALARM_CODES` tanpa konfirmasi staf. Data valid tetap valid dengan flag 0.111 (invalid) bukan hilang, karena nilainya memang ada.

8. **Jangan konversi satuan apa pun.** Nilai dari database sudah dalam satuan akhir (ug/m3 untuk PM, tebakan nmol/mol untuk ozon). Konversi mg/m3 ke ug/m3 yang pernah dilakukan versi lama adalah bug serius yang membuat data salah 1000 kali lipat.

9. **Metadata hanya diubah lewat STATION dan PARAM_CONFIG.** Logika penyusunan metadata generik untuk semua parameter. Menambah atau mengubah field metadata dilakukan pada `format_metadata_block()`, bukan dengan menyuntik teks di tempat lain.

## Cara Menguji Perubahan

Tidak ada automated test suite. Cara verifikasi manual yang dipakai selama pengembangan.

```python
import converter_core

db = r"D:\MAGANG\WDCA_Converter\gawdata_full.db"
result = converter_core.convert(db, "pm10", 2026)
print(result["stats"])

lines = result["content"].split("\r\n")
nlhead = int(lines[0].split()[0])

# Baris ke-NLHEAD harus judul kolom, baris berikutnya data pertama
print(lines[nlhead - 1])  # starttime endtime pm10_mass pm10_mass numflag
print(lines[nlhead])      # 0.000000  0.041667  ...
```

Skenario minimum yang harus lulus setiap kali mengubah logika inti.

1. Konversi `pm10`, `pm25`, dan `o3` tahun 2026 berhasil tanpa exception.
2. NLHEAD yang dihasilkan 84 untuk PM dan 83 untuk ozon.
3. Baris ke-NLHEAD adalah judul kolom data.
4. Jumlah token VMISS sama dengan NV.
5. Statistik valid plus missing plus invalid sama dengan total_rows.
6. Tahun tanpa data melempar exception yang jelas, bukan berkas kosong.

## Menambah Parameter Baru

Contoh aerosol optical depth atau black carbon bila datanya masuk ke database yang sama.

1. Tambahkan entri baru pada `PARAM_CONFIG` berisi nama tabel, kolom nilai dan flag, metadata instrumen, dan method reference.
2. Atur `needs_aggregation` sesuai resolusi sumbernya.
3. Jalankan skenario pengujian di atas dengan parameter baru tersebut.
4. Bila metadata yang dibutuhkan berbeda dari pola yang ada, sesuaikan `format_metadata_block()` secara generik, bukan dengan percabangan khusus per parameter.
5. Tidak perlu mengubah `app.py` sama sekali karena dropdown parameter terisi otomatis dari `PARAM_CONFIG`.

## Gaya Kode dan Komentar

- Docstring dan komentar berbahasa Indonesia, audiens utamanya staf dan peserta magang BMKG.
- Nama variabel dan fungsi tetap bahasa Inggris sesuai konvensi Python.
- Prioritaskan kejelasan atas keringkasan. Proyek ini akan dilanjutkan peserta magang berikutnya yang mungkin belum lancar membaca kode kompleks.
- Hanya gunakan pustaka bawaan Python (`sqlite3`, `datetime`, `math`) dan Flask. Jangan menambah dependency baru untuk pekerjaan yang bisa diselesaikan pustaka bawaan.

## Yang Jangan Dilakukan

- Jangan menulis ulang `converter_core.py` memakai pustaka parser NASA-Ames pihak ketiga tanpa diskusi. Implementasi saat ini sengaja eksplisit dan mudah ditelusuri baris per baris untuk transfer pengetahuan ke staf.
- Jangan menyimpan kredensial atau menulis log berisi data pengukuran ke tempat permanen.
- Jangan menyalakan penulisan ke database (`mode=rw`) dalam keadaan apa pun.
- Jangan membuat folder atau struktur yang disiapkan untuk fitur yang belum diimplementasikan.
- Jangan mengubah `debug=True` menjadi pengaturan permanen lain tanpa mengingatkan soal deployment, mode debug harus dimatikan saat dipakai operasional.
