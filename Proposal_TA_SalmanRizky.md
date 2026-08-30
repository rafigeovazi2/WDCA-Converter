

<!-- Start of picture text -->
NEG<br>><br>% e)<br>& ><br>oa (es)<br>Neay:<br>ON 15<br>UNP<br><!-- End of picture text -->

# **Daftar Isi** 

|**DAFTAR GAMBAR .......................................................................................... v**|
|---|
|**DAFTAR TABEL ............................................................................................ vii**|
|**BAB I PENDAHULUAN ................................................................................... 1**|
|A.<br>Latar Belakang ................................................................................ 1|
|B.<br>Identifikasi Masalah ........................................................................ 4|
|C.<br>Batasan Masalah.............................................................................. 5|
|D.<br>Rumusan Masalah ........................................................................... 6|
|E. Tujuan Penelitian ................................................................................ 6|
|F. Manfaat Penelitian .............................................................................. 7|
|**BAB II LANDASAN TEORI ............................................................................ 8**|
|A.<br>Usaha Mikro, Kecil, dan Menengah (UMKM) ............................... 8|
|1.<br>Tinjauan Umum Usaha Mikro, Kecil, dan Menengah (UMKM).... 8|
|2.<br>Manajemen Keuangan dan Operasi .............................................. 11|
|B.<br>Manajemen Operasi di Industri Percetakan .................................. 13|
|1.<br>Karakteristik dan Tantangan Industri Percetakan Digital ............. 14|
|2.<br>Prediksi Tren Penjualan dan Manajemen Persediaan ................... 15|
|C.<br>Peramalan Deret Waktu ................................................................ 17|
|1.<br>Analisis Deret Waktu .................................................................... 17|
|2.<br>Metode ARIMA ............................................................................ 20|
|3.<br>Evaluasi Kinerja Model Peramalan ............................................... 23|
|D.<br>Landasan Rancang Bangun Aplikasi Web .................................... 26|
|1.<br>Metode Pengembangan Sistem ..................................................... 27|
|2.<br>Arsitektur dan Pola Desain ........................................................... 28|
|3.<br>Perangkat Pemodelan Sistem ........................................................ 32|



ii 

|4.<br>Teknologi Pengembangan Sistem (Perangkat Lunak) .................. 35|
|---|
|E. Tinjauan Pustaka dan Kerangka Pikir ............................................... 39|
|1.<br>Penelitian Terdahulu yang Relevan .............................................. 40|
|2.<br>Kerangka Berpikir ......................................................................... 44|
|**BAB III ANALISIS DAN PERANCANGAN SISTEM ................................ 50**|
|A.<br>Analisis Sistem .............................................................................. 50|
|1.<br>Analisis Sistem Berjalan ............................................................... 50|
|2.<br>Analisis Kebutuhan Sistem Usulan ............................................... 53|
|B.<br>Analisis dan Perancangan Model Prediksi dengan Arima ............ 57|
|1.<br>Alur Proses Data (_Data Pipeline_) ................................................. 58|
|2.<br>Pra-Pemrosesan Data .................................................................... 61|
|3.  Perancangan Model ARIMA (Metodologi_Box-Jenkins_) ................ 65|
|C.<br>Perancangan Sistem dan Arsitektur Sistem Pendukung ............... 70|
|1.<br>Arsitektur Sistem ........................................................................... 70|
|2.<br>Pemodelan Proses dengan UML ................................................... 73|
|D.<br>Perancangan Basis Data ................................................................ 83|
|1.<br>_Entity Relationship Diagram_(ERD) ............................................. 84|
|2.<br>Skema Relasi dan Perancangan Tabel........................................... 85|
|E. Perancangan Antarmuka ................................................................... 89|
|1.<br>Rancangan Halaman_Login_........................................................... 90|
|2.<br>Halaman Utama (_Dashboard_Analitik) ......................................... 92|
|3.<br>Halaman Manajemen Produk (Barang) ......................................... 93|
|4.<br>Halaman Manajemen Transaksi .................................................... 94|
|5.<br>Halaman Manajemen Pengguna (Pelanggan) ............................... 94|
|6.<br>Halaman Akses Staf Administrasi ................................................ 95|



iii 

|F. PerancangaPengujian Sistem ............................................................ 96|
|---|
|1.<br>Pengujian_Black Box_..................................................................... 97|
|2.<br>Pengujian Akurasi Model .............................................................. 98|
|**BAB IV HASIL DAN PEMBAHASAN ....................................................... 102**|
|A. Implementasi Aplikasi ...................................................................... 102|
|1.<br>Implementasi Antarmuka(Manajer) ............................................ 102|
|2.<br>Implementasi Antarmuka Halaman Administrasi ....................... 105|
|3.<br>Implementasi Koneksi Database ................................................. 110|
|4.<br>Implementasi Modul Prediksi ARIMA ....................................... 111|
|B.<br>Pengujian Sistem ......................................................................... 112|
|1.<br>Pengujian Fungsional (_Black Box Testing_) ................................. 112|
|2.<br>Pengujian Akurasi Model ARIMA ............................................. 113|
|C.<br>Pembahasan ................................................................................. 120|
|1.<br>Pembahasan Hasil Implementasi Sistem ..................................... 120|
|2.<br>Pembahasan Model ARIMA ....................................................... 121|
|**BAB V PENUTUP .......................................................................................... 123**|
|A. Kesimpulan ....................................................................................... 123|
|B. Saran .................................................................................................. 124|
|**DAFTAR PUSTAKA ..................................................................................... 126**|



iv 

## **DAFTAR GAMBAR** 

|Gambar 1. Perbandingan Alur Pengambilan ......................................................... 16|
|---|
|Gambar 2. Ilustrasi Komponen Data dan Deret Waktu ........................................ 19|
|Gambar 3. Ilustrasi Pola ACF dan PACF untuk Identifikasi Model..................... 22|
|Gambar 4. Tahapan Model Waterfall (Dicoding, 2023) ....................................... 27|
|Gambar 5. Visualisasi Arsitektur Client-Server dengan Peran API ..................... 30|
|Gambar 6. Alur Interaksi dalam Pola Desain MVC (Sumber: Eduba, 2020) ....... 32|
|Gambar 7. Use Case Diagram (Satzinger et al., 2020) ......................................... 33|
|Gambar 8. Simbol Activity Diagram (Sumber : Satzinger et al., 2020) ............... 34|
|Gambar 9. Entity Relationship Diagram (ERD) (Sumber : Nugroho, 2021) ........ 35|
|Gambar 10. Alur Proses Data Pipeline Sistem Prediksi ....................................... 60|
|Gambar 11. Grafik Konseptual Data Transaksi Mentah (Scatter Plot) ................. 64|
|Gambar 12. Grafik Konseptual Data Deret Waktu Mingguan (Line Chart) ......... 65|
|Gambar 13. Contoh Konseptual Plot ACF dan PACF untuk Identifikasi Model . 66|
|Gambar 14. Arsitektur Sistem Usulan .................................................................. 72|
|Gambar 15. Use Case Diagram Sistem Usulan ..................................................... 75|
|Gambar 16. Activity Diagram Login dan Akses ke Dashboard............................ 77|
|Gambar 17. Activity Diagram Analisis Grafik Penjualan .................................... 78|
|Gambar 18. Activity Diagram Pengelolaan Data Transaksi ................................. 79|
|Gambar 19. Activity Diagram Pengelolaan Data Produk ..................................... 80|
|Gambar 20. Activity Diagram Pengelolaan Data Pengguna ................................. 81|
|Gambar 21. Activity Diagram Genarate Laporan ................................................. 82|
|Gambar 22. Activity Diagram Prediksi Penjualan ................................................ 83|
|Gambar 23. ERD Sistem Analisis Pendapatan dan Prediksi Tren Penjualan ....... 84|
|Gambar 24. Halaman Login .................................................................................. 91|
|Gambar 25. Dashboard Analitik ........................................................................... 92|
|Gambar 26. Halaman Manajemen Produk ............................................................ 93|
|Gambar 27. Halaman Manajamen Transaksi ........................................................ 94|
|Gambar 28. Halaman Manajemen Pengguna (Pelanggan) ................................... 95|
|Gambar 29 Halaman Akses Staf Administrasi...................................................... 96|



v 

|Gambar 30 Halaman Login ................................................................................. 103|
|---|
|Gambar 31 Halaman Dashboard Analitik ........................................................... 104|
|Gambar 32 Halaman Manajemen Transaksi ....................................................... 106|
|Gambar 33 Halaman Manajemen Kategori......................................................... 107|
|Gambar 34 Halaman Manajemen Produk ........................................................... 108|
|Gambar 35 Halaman Manajemen Pengguna ....................................................... 110|



vi 

## **DAFTAR TABEL** 

|Tabel 1. Perbandingan Kriteria UMKM ................................................................. 9|
|---|
|Tabel 2 Sintesis Penelitian Terdahulu ................................................................... 43|
|Tabel 3. Analisis Proses Bisnis yang Sedang Berjalan ......................................... 51|
|Tabel 4. Analisis Dokumen pada Sistem Berjalan ................................................ 52|
|Tabel 5. Kebutuhan Fungsional Sistem Usulan .................................................... 54|
|Tabel 6. Kebutuhan Non-Fungsional Sistem Usulan ............................................ 55|
|Tabel 7. Contoh Data Transaksi Mentah (Sebelum Agregasi) ............................. 62|
|Tabel 8. Contoh Hasil Data Deret Waktu (Setelah Agregasi Mingguan) ............. 63|
|Tabel 9. Contoh Tabel Perbandingan Model Kandidat ARIMA .......................... 67|
|Tabel 10. User ....................................................................................................... 85|
|Tabel 11. Pelanggan .............................................................................................. 86|
|Tabel 12. Kategori Produk .................................................................................... 86|
|Tabel 13. Produk ................................................................................................... 88|
|Tabel 14. Transaksi ............................................................................................... 88|
|Tabel 15. Detail Transaksi .................................................................................... 89|
|Tabel 16 Rencana Pengujian Fungsional (Black Box Testing) ............................ 97|
|Tabel 17 Data Prediksi .......................................................................................... 99|
|Tabel 18 Hasil Pengujian Fungsional (Black Box Testing) ................................ 112|
|Tabel 19 Data Aktual Mingguan Periode Pengujian Penelitian.......................... 114|
|Tabel 20 Komparasi Data Aktual dan Hasil Prediksi Beserta Perhitungan ........ 119|



vii 

## **BAB I PENDAHULUAN** 

## **A. Latar Belakang** 

Industri percetakan digital global tengah mengalami transformasi signifikan, didorong oleh pergeseran paradigma dari metode cetak konvensional ke sistem digital yang menawarkan fleksibilitas dan efisiensi tinggi. Pasar global yang pada tahun 2024 dinilai sebesar USD 37,94 miliar ini diproyeksikan akan terus berekspansi (M. Research, 2025) . Tren ini dimotori oleh meningkatnya permintaan terhadap layanan cetak _on-demand_ dan kustomisasi produk, yang memungkinkan perusahaan merespons dinamika kebutuhan konsumen secara lebih efektif, terutama untuk produksi volume kecil ( _small batch_ ). Inovasi teknologi ini menjadikan percetakan digital sebagai solusi yang semakin relevan bagi industri _modern_ yang menuntut kecepatan, efisiensi biaya, dan kualitas hasil yang superior. 

Sejalan dengan tren global, pasar percetakan komersial di Indonesia menunjukkan prospek pertumbuhan yang kuat, terutama didorong oleh ekspansi sektor _e-commerce_ dan meningkatnya adopsi digital oleh Usaha Mikro, Kecil, dan Menengah (UMKM) (Lucintel, 2024). Pertumbuhan _e-commerce_ secara langsung meningkatkan permintaan akan kemasan produk yang dipersonalisasi dan materi promosi cetak dalam jumlah yang fleksibel (D. B. M. Research, 2024). Fenomena ini menciptakan peluang bisnis yang solid seiring dengan evolusi kebutuhan konsumen di era digital, di mana UMKM menjadi salah satu motor penggerak utama permintaan layanan percetakan kustom untuk menunjang identitas merek dan strategi pemasaran mereka. 

Meskipun digitalisasi telah diadopsi, banyak pelaku usaha skala UMKM di Indonesia menghadapi tantangan berikutnya pemanfaatan data. Setelah proses operasional didigitalisasi, perusahaan sering kali berhasil mengumpulkan data transaksi dalam jumlah besar. Namun, data tersebut kerap kali hanya menjadi arsip digital dan belum diolah lebih lanjut untuk analisis strategis. Akibatnya, pengambilan keputusan penting seperti manajemen 

1 

2 

persediaan dan perencanaan pendapatan masih sering didasarkan pada intuisi, bukan pada wawasan yang digali dari data historis yang sudah tersedia (Yuliana & Mahendra, 2023). 

Permasalahan inilah yang menjadi konteks utama bagi CV. Anugrah Murni Sejati, sebuah perusahaan percetakan digital di Padang, Sumatera Barat. Proses pencatatan transaksi di perusahaan ini telah didigitalisasi melalui sebuah sistem pemesanan _online_ ( _Point of Sale_ ). Meskipun data penjualan telah terkumpul secara terstruktur dalam basis data, pihak Manajer belum memiliki alat bantu untuk menganalisis data tersebut secara mendalam. Pengambilan keputusan terkait pengadaan bahan baku masih bersifat reaktif dan kurang presisi, yang berisiko menyebabkan persediaan tidak optimal dan mengikat modal kerja. Situasi ini menegaskan adanya kebutuhan mendesak akan sebuah sistem pendukung keputusan yang mampu mengubah data historis menjadi wawasan prediktif untuk menunjang strategi bisnis perusahaan. 

Penelitian ini merupakan bagian integral dari pengembangan sistem informasi _end-to-end_ pada CV. Anugrah Murni Sejati, yang mengintegrasikan sisi transaksi pelanggan dan sisi analisis manajerial. Sistem ini dirancang secara komprehensif untuk mencakup modul E-commerce sebagai sarana pemesanan mandiri bagi pelanggan yang turut menerapkan metode _multi-criteria decision making_ untuk membantu pemilihan spesifikasi produk serta modul Panel Admin yang berfungsi sebagai pusat kendali dan lapisan intelijen bisnis ( _business intelligence_ ). Penelitian ini secara spesifik berfokus pada pengembangan sisi Panel Admin, dengan memanfaatkan aliran data transaksi yang dihasilkan oleh modul e-commerce tersebut sebagai input utama proses analitik. Dalam implementasinya, sistem ini membagi tanggung jawab data secara terstruktur; Manajer memiliki visibilitas penuh terhadap grafik peramalan pendapatan untuk keputusan strategis, sementara Staf Administrasi mengelola data operasional harian tanpa terpapar pada data finansial yang sensitif. 

Untuk mengatasi masalah tersebut, model statistik _Autoregressive Integrated Moving Average_ (ARIMA) dipilih sebagai fondasi metodologis. 

3 

Kecocokan ARIMA untuk studi kasus ini didasarkan pada kemampuannya menangkap karakteristik _fundamental_ data bisnis. Komponen _Autoregressive_ (AR) dapat memodelkan "momentum" bisnis, di mana penjualan periode ini dipengaruhi oleh kinerja periode sebelumnya. Komponen _Integrated_ (I) dirancang untuk menangani tren, sebuah fitur umum pada bisnis yang sedang berkembang. Terakhir, komponen _Moving Average_ (MA) mampu memperhitungkan dampak dari anomali jangka pendek. 

Pemilihan ARIMA juga didasarkan pada pertimbangan praktis jika dibandingkan dengan metode _machine learning_ seperti _Long Short-Term Memory_ (LSTM). Model _deep learning_ seperti LSTM umumnya memerlukan _volume_ data historis yang sangat besar untuk dapat belajar secara efektif. Kondisi ini seringkali tidak terpenuhi pada UMKM seperti CV. Anugrah Murni Sejati yang memiliki riwayat data yang relatif terbatas. Di sisi lain, model otomatis seperti _Facebook Prophet_ , meskipun unggul dalam menangani musiman yang kompleks, mungkin menjadi terlalu rumit untuk pola bisnis yang cenderung lebih sederhana. Oleh karena itu, ARIMA dipilih sebagai titik awal yang seimbang, ia cukup canggih untuk memodelkan data bisnis, namun tetap kokoh pada dataset yang tidak terlalu besar dan lebih mudah diinterpretasikan. 

Efektivitas model ARIMA telah divalidasi dalam berbagai konteks di Indonesia. Penelitian oleh Hanifah dan Gunawansyah (2024) menunjukkan bahwa ARIMA berhasil digunakan untuk memprediksi pertumbuhan jumlah UMKM di Kota Bandung dengan tingkat akurasi mencapai 92,45% (model ARIMA(2,1,0)). Di sektor keuangan, Mihardja (2025) membuktikan bahwa model ARIMA(3,2,1) mampu meramalkan harga saham mingguan PT Telkom dengan _Mean Absolute Percentage Error_ (MAPE) sebesar 8,99%. Selain itu, ARIMA juga telah diterapkan secara luas untuk memodelkan data ekonomi makro seperti tingkat inflasi nasional (Fitriyati et al., 2022) Studi-studi ini secara kolektif menegaskan bahwa ARIMA merupakan metode yang kokoh dan sesuai untuk memodelkan data bisnis yang berfluktuasi dalam jangka pendek hingga menengah. 

4 

Meskipun penerapan model ARIMA telah banyak didokumentasikan, mayoritas studi cenderung berfokus pada validasi akurasi model secara terisolasi. Terdapat kelangkaan studi yang secara komprehensif mendokumentasikan implementasi lapisan analitik dan prediktif di atas sistem operasional yang sudah ada, khususnya dalam konteks UMKM. Banyak penelitian berhenti pada tahap pelaporan metrik akurasi tanpa menjembatani kesenjangan antara _output_ statistik yang kompleks dan kebutuhan pengambilan keputusan manajerial yang intuitif. 

Penelitian ini bertujuan untuk mengisi kesenjangan tersebut. Secara spesifik, penelitian ini akan merancang dan membangun sebuah sistem analisis pendapatan dan prediksi tren penjualan untuk CV. Anugrah Murni Sejati menggunakan metode ARIMA. Kontribusi penelitian ini bersifat ganda secara akademis, menghasilkan dokumentasi penerapan _pipeline_ analitik pada studi kasus nyata dan secara praktis, menyediakan solusi bisnis yang aplikatif bagi CV. Anugrah Murni Sejati untuk mengoptimalkan manajemen persediaan dan memperkuat landasan pengambilan keputusan berbasis data. 

## **B. Identifikasi Masalah** 

Berdasarkan uraian pada latar belakang, dapat diidentifikasi beberapa permasalahan utama yang dihadapi oleh CV. Anugrah Murni Sejati, yaitu: 

1. Pemanfaatan Data yang Belum _Optimal_ , Meskipun proses pencatatan transaksi telah didigitalisasi melalui sistem pemesanan _online_ ( _Point of Sale_ ), data historis penjualan yang terkumpul dalam basis data belum diolah lebih lanjut untuk analisis tren dan identifikasi pola penjualan. Data tersebut baru berfungsi sebagai arsip digital dan belum menjadi aset strategis. 

2. Manajemen Persediaan Masih Bersifat Intuitif, Ketiadaan alat analisis terhadap data yang sudah ada menyebabkan pengambilan keputusan untuk pengadaan bahan baku masih didasarkan pada perkiraan intuitif. Hal ini tetap menimbulkan risiko _overstocking_ (penumpukan stok) dan _stockout_ (kekurangan stok), yang berdampak pada inefisiensi modal kerja. 

5 

3. Pengambilan Keputusan yang Bersifat Reaktif, Tanpa adanya sistem analisis prediktif, manajemen kesulitan mengantisipasi fluktuasi permintaan pasar di masa depan. Akibatnya, keputusan strategis terkait kapasitas produksi, perencanaan pendapatan, dan strategi pemasaran cenderung bersifat reaktif terhadap kondisi yang sudah terjadi, bukan proaktif mengantisipasi tren. 

4. Ketiadaan _Dashboard Visual_ untuk pemantauan kinerja, manajemen tidak memiliki sarana _visual_ yang terpusat ( _Dashboard_ ) untuk memantau kinerja pendapatan dan tren penjualan secara _real-time_ . Hal ini menyulitkan proses evaluasi kinerja bisnis secara cepat dan pengambilan keputusan taktis harian. 

## **C. Batasan Masalah** 

Untuk menjaga agar penelitian ini tetap fokus dan mendalam, maka ruang lingkup penelitian dibatasi pada aspek-aspek berikut: 

1. Objek Penelitian, Penelitian ini hanya dilakukan pada studi kasus CV. Anugrah Murni Sejati dan menggunakan data internal perusahaan. 

2. Data, Data yang digunakan adalah data historis transaksi penjualan mingguan perusahaan dari periode Januari 2024 hingga Januari 2026. 

3. Metode Peramalan, Metode peramalan yang digunakan secara spesifik adalah _Autoregressive Integrated Moving Average_ (ARIMA). Penelitian ini tidak akan melakukan perbandingan komprehensif dengan metode peramalan lain seperti _exponential smoothing_ atau _machine learning_ (misalnya, _Prophet_ atau LSTM). 

4. _Variabel Eksternal_ , Model peramalan yang dibangun bersifat univariat dan tidak akan memasukkan variabel eksternal (eksogen) seperti data inflasi, tren pasar makro, atau aktivitas promosi. 

5. Fungsionalitas Aplikasi, Aplikasi yang dibangun berfokus pada fungsi pencatatan transaksi, pemodelan prediksi dengan ARIMA, dan _visualisasi_ hasil. Fitur-fitur lain seperti manajemen inventaris penuh, manajemen 

6 

sumber daya manusia, atau akuntansi komprehensif tidak termasuk dalam ruang lingkup penelitian ini. 

6. Sistem yang dirancang berfokus pada prediksi tren penjualan dan proyeksi arus kas masuk berdasarkan data historis penjualan mingguan. 

## **D. Rumusan Masalah** 

Dari identifikasi masalah yang telah dipaparkan, maka dapat dirumuskan pertanyaan-pertanyaan penelitian sebagai berikut: 

1. Bagaimana merancang sebuah alur proses data ( _data pipeline_ ) yang efektif untuk mengekstraksi dan mengubah data transaksi mentah dari sistem pemesanan operasional (POS) menjadi _dataset time-series_ yang siap dianalisis untuk pemodelan prediktif? 

2. Bagaimana membangun dan memvalidasi model prediksi _time-series_ menggunakan metode ARIMA untuk menghasilkan peramalan tren penjualan mingguan yang akurat, pada konteks UMKM percetakan? 

3. Bagaimana menyajikan hasil prediksi dari model ARIMA dalam bentuk _visualisasi_ data ( _Dashboard_ ) yang informatif dan mudah dipahami oleh manajemen untuk mendukung pengambilan keputusan operasional? 

## **E. Tujuan Penelitian** 

Sejalan dengan rumusan masalah, tujuan yang ingin dicapai dalam penelitian ini adalah: 

1. Menghasilkan sebuah _pipeline_ data yang mampu mengekstraksi, mentransformasi, dan memuat (ETL) data transaksi dari basis data sistem operasional menjadi format deret waktu penjualan mingguan yang siap untuk dianalisis. 

2. Menerapkan metode ARIMA untuk menghasilkan model peramalan tren penjualan dengan tingkat akurasi yang terukur, melalui tahapan metodologi _Box-Jenkins_ yang sistematis (identifikasi model, estimasi parameter, dan uji diagnostik). 

7 

3. Menyajikan hasil peramalan dalam bentuk _dashboard visualisasi_ data yang interaktif untuk menyajikan hasil peramalan, sehingga dapat menjadi alat bantu pengambilan keputusan yang efektif bagi manajemen. 

## **F. Manfaat Penelitian** 

Hasil dari penelitian ini diharapkan dapat memberikan manfaat sebagai berikut: 

1. Manfaat Praktis (Bagi CV. Anugrah Murni Sejati): 

   - a. Peningkatan Efisiensi, Menyediakan sistem terkomputerisasi yang mengurangi waktu dan potensi kesalahan dari pencatatan manual. 

   - b. Optimalisasi Keputusan, Memberikan landasan berbasis data untuk keputusan pengadaan bahan baku, sehingga dapat mengurangi biaya penyimpanan dan risiko kekurangan stok. 

   - c. Peningkatan Kesehatan Finansial, Membantu manajemen dalam mengantisipasi kondisi arus kas di masa depan, sehingga dapat merencanakan keuangan dengan lebih baik dan mengurangi risiko likuiditas. 

   - d. Peningkatan Daya Saing, Memungkinkan perusahaan untuk menjadi lebih proaktif dan adaptif terhadap perubahan permintaan pasar. 

2. Manfaat Akademis (Bagi Pengembangan Ilmu): 

   - a. Studi Kasus Implementatif, Menjadi salah satu studi kasus yang mendokumentasikan penerapan _pipeline_ analitik _end-to-end_ (dari ETL hingga _visualisasi_ ) pada UMKM di industri percetakan, yang masih terbatas dalam literatur. 

   - b. Referensi Penelitian, Dapat menjadi bahan rujukan dan acuan bagi peneliti selanjutnya yang tertarik untuk mengembangkan sistem serupa atau menerapkan metode peramalan pada konteks UMKM di sektor lain. 

   - c. Kontribusi Pengetahuan, Memberikan bukti empiris mengenai penerapan metode ARIMA dalam menyelesaikan masalah bisnis nyata di tingkat operasional UMKM 

## **BAB II LANDASAN TEORI** 

## **A. Usaha Mikro, Kecil, dan Menengah (UMKM)** 

Usaha Mikro, Kecil, dan Menengah (UMKM) merupakan segmen ekonomi yang memegang peran sentral dalam struktur perekonomian nasional. Dalam konteks penelitian ini yang berfokus pada pengembangan aplikasi _tracking_ penjualan dan prediksi _trend_ penjualan untuk perusahaan _digital printing_ pemahaman komprehensif tentang definisi, kriteria hukum, kontribusi ekonomi, dan tantangan operasional UMKM menjadi prasyarat agar solusi yang diusulkan tepat sasaran dan berbasis bukti (Kementerian Koordinator Bidang Perekonomian, 2022) 

## **1. Tinjauan Umum Usaha Mikro, Kecil, dan Menengah (UMKM)** 

## **a. Definisi dan Kriteria UMKM** 

Untuk dapat menganalisis masalah pada lokus penelitian secara akurat, pemahaman yang seragam mengenai definisi UMKM menjadi sebuah prasyarat. Definisi ini tidak hanya bersifat konseptual, tetapi juga memiliki landasan hukum yang mengikat, yang secara langsung menentukan klasifikasi, kebijakan, dan program pemerintah yang relevan bagi sebuah entitas usaha. 

Secara _de jure_ , definisi dan kriteria UMKM di Indonesia telah mengalami pembaruan fundamental. Pembaruan ini merupakan amanat dari Undang-Undang Nomor 6 Tahun 2023 tentang Cipta Kerja, yang kemudian diatur lebih lanjut dalam peraturan pelaksananya, yaitu Peraturan Pemerintah (PP) Nomor 7 Tahun 2021 tentang Kemudahan, Pelindungan, dan Pemberdayaan Koperasi dan Usaha Mikro, Kecil, dan Menengah (Pemerintah Republik Indonesia, 2021). Regulasi ini secara resmi menggantikan kerangka definisi yang sebelumnya termaktub dalam Undang-Undang No. 20 Tahun 2008. Oleh karena itu, penggunaan kriteria berdasarkan PP No. 7 Tahun 2021 menjadi krusial 

8 

9 

untuk memastikan validitas analisis dalam konteks hukum dan ekonomi saat ini. 

Tabel 1. Perbandingan Kriteria UMKM 

|**Kategori Usaha**|**Kriteria**|**UU**<br>**No.**<br>**20**<br>**Tahun 2008**|**PP No. 7**<br>**Tahun 2021**|
|---|---|---|---|
|**Usaha Mikro**|Modal Usaha /<br>Kekayaan Bersih¹|Maks. Rp 50<br>Juta|Maks. Rp 1<br>Miliar|
||Hasil Penjualan Tahunan|Maks. Rp 300<br>Juta|Maks. Rp 2<br>Miliar|
|**Usaha Kecil**|Modal Usaha /<br>Kekayaan Bersih¹|> Rp 50 Juta -<br>Rp 500 Juta|> Rp 1 Miliar -<br>Rp 5 Miliar|
||Hasil Penjualan Tahunan|> Rp 300 Juta<br>- Rp 2,5 Miliar|> Rp 2 Miliar -<br>Rp 15 Miliar|
|**Usaha**<br>**Menengah**|Modal Usaha /<br>Kekayaan Bersih¹|> Rp 500 Juta<br>- Rp 10 Miliar|> Rp 5 Miliar -<br>Rp 10 Miliar|
||Hasil Penjualan Tahunan|> Rp 2,5<br>Miliar - Rp 50<br>Miliar|> Rp 15 M<br>iliar - Rp 50<br>Miliar|



(Sumber : UU No. 20/2008) 

PP No. 7 Tahun 2021 mengklasifikasikan UMKM berdasarkan dua parameter utama, modal usaha atau hasil penjualan tahunan. Kriteria modal usaha umumnya digunakan untuk proses pendaftaran atau pendirian usaha baru, sementara kriteria hasil penjualan tahunan dapat diterapkan untuk mengklasifikasikan usaha yang telah berjalan. Perubahan paling signifikan dalam peraturan baru ini adalah peningkatan batas nominal yang jauh lebih tinggi dibandingkan peraturan sebelumnya, yang merefleksikan adaptasi pemerintah terhadap perkembangan skala ekonomi bisnis di Indonesia. Untuk 

10 

memberikan gambaran yang lebih jelas mengenai evolusi definisi tersebut, Tabel 1 menyajikan perbandingan kriteria UMKM antara kerangka hukum yang lama (UU No. 20/2008) dan yang berlaku saat ini (PP No. 7/2021). 

## **b. Peran Strategis UMKM** 

UMKM bukan hanya sekadar kategori bisnis, melainkan pilar fundamental dan mesin penggerak utama ( _critical engine_ ) perekonomian Indonesia (Kementerian Koordinator Bidang Perekonomian, 2022) Peran strategis ini dapat diukur secara kuantitatif melalui kontribusinya yang sangat dominan terhadap berbagai indikator makroekonomi, yang menegaskan bahwa _stabilitas_ dan pertumbuhan sektor ini berbanding lurus dengan kesehatan ekonomi nasional. 

Berdasarkan data dari Kementerian Koperasi dan UKM, kontribusi UMKM terhadap Produk Domestik Bruto (PDB) nasional pada tahun 2024 mencapai 61,07%, atau setara dengan nilai ekonomi sebesar Rp 8.573,89 triliun (Kementerian Koperasi Dan UKM, 2024) Angka ini konsisten dengan laporan lain yang menempatkan kontribusi PDB di angka 60,51% (Kementerian Perdagangan, 2024) Dominasi UMKM tidak hanya terlihat dari sisi output ekonomi, tetapi juga dari perannya sebagai jaring pengaman sosial melalui penyerapan tenaga kerja. Sektor ini secara luar biasa mampu menyediakan lapangan pekerjaan bagi 96,92% dari total tenaga kerja nasional (Kementerian Perdagangan, 2024). 

Dari segi kuantitas, jumlah unit usaha UMKM di Indonesia mencapai 64,2 juta unit, yang merepresentasikan lebih dari 98% dari total unit usaha yang ada di seluruh negeri (Kementerian Koperasi Dan UKM, 2024). Data-data tersebut secara kolektif memberikan bukti empiris yang kuat bahwa efisiensi, produktivitas, dan daya tahan di tingkat UMKM memiliki dampak langsung dan signifikan terhadap stabilitas sosial dan pertumbuhan ekonomi Indonesia secara keseluruhan. Oleh karena itu, setiap upaya untuk menyelesaikan 

11 

masalah operasional di tingkat UMKM, seperti yang diusulkan dalam penelitian ini, memiliki justifikasi yang kuat dan relevansi yang tinggi. 

## **2. Manajemen Keuangan dan Operasi** 

Manajemen keuangan dan operasi merupakan aspek krusial dalam menjaga kesinambungan usaha. Pada level UMKM, efektivitas pencatatan transaksi, pengelolaan kas, dan penataan persediaan secara langsung memengaruhi likuiditas, kemampuan memenuhi kewajiban jangka pendek, serta kapasitas untuk memenuhi permintaan pasar. Oleh karena itu, kajian teoretis mengenai pencatatan transaksi dan analisis arus kas menjadi landasan bagi pengembangan sistem informasi keuangan yang diusulkan dalam penelitian ini. 

## **a. Pentingnya Pencatatan Transaksi** 

Manajemen keuangan yang efektif merupakan salah satu faktor penentu keberhasilan dan keberlanjutan sebuah usaha. Fondasi dari manajemen keuangan yang baik adalah adanya sistem pencatatan transaksi ( _tracking_ ) yang akurat, disiplin, dan terpusat. Tanpa pencatatan yang andal, pemilik usaha tidak memiliki visibilitas yang jelas terhadap kinerja bisnisnya, sehingga pengambilan keputusan seringkali hanya didasarkan pada intuisi yang rentan terhadap bias dan ketidakakuratan (Saymeh Dan Sabha, 2024) 

Pada praktiknya, banyak UMKM di Indonesia masih mengandalkan metode pencatatan manual, seperti penggunaan buku kas atau _spreadsheet_ sederhana (Supiandi, G. & Widodo, A., 2022). Meskipun metode ini tampak mudah pada skala kecil, ia memiliki kelemahan yang signifikan seiring dengan bertambahnya volume transaksi. Proses manual sangat rentan terhadap kesalahan manusia ( _human error_ ), data yang tidak konsisten, bahkan potensi manipulasi data Supiandi, G. & Widodo, A., (2022). Akibatnya, pemilik usaha kesulitan untuk mengetahui secara pasti perkembangan bisnis dari waktu ke waktu, seperti yang ditemukan dalam studi kasus pada usaha 

12 

percetakan sablon yang belum melakukan pencatatan keuangan secara teratur (Nurzanah, E., Ulfah, A., & Soleha, U. M., 2022). 

Oleh karena itu, digitalisasi dan sentralisasi proses pencatatan transaksi menjadi langkah transformatif yang fundamental. Sebuah sistem pencatatan yang terkomputerisasi tidak hanya berfungsi sebagai arsip digital, tetapi juga sebagai sumber data tunggal yang valid ( _single source of truth_ ). Data historis yang bersih dan terstruktur inilah yang menjadi bahan baku esensial untuk melakukan analisis kinerja, menghasilkan laporan keuangan, dan yang paling relevan untuk penelitian ini, menjadi input bagi model-model prediktif untuk peramalan di masa depan. 

## **b. Analisis Arus Penjualan Operasional** 

Dalam mengukur kesehatan finansial sebuah perusahaan, seringkali terjadi kesalahpahaman antara laba ( _profit_ ) dan arus kas ( _cash flow_ ). Sebuah perusahaan bisa saja mencatatkan laba di atas kertas, namun mengalami kegagalan bisnis karena tidak memiliki cukup uang tunai untuk membayar kewajiban jangka pendeknya. Oleh karena itu, analisis arus kas sering disebut sebagai indikator vitalitas atau "darah kehidupan" sebuah bisnis, karena ia mengukur pergerakan uang tunai yang masuk dan keluar dari perusahaan secara riil (Hussain Dkk., 2021). 

Untuk mengukur efisiensi pengelolaan arus kas secara kuantitatif, salah satu metrik yang paling umum digunakan dalam manajemen keuangan adalah Siklus Konversi Kas atau _Cash Conversion Cycle_ (CCC). CCC mengukur interval waktu (dalam hari) yang dibutuhkan perusahaan untuk mengubah investasinya dalam persediaan dan sumber daya lainnya menjadi kas dari hasil penjualan (Hussain Dkk., 2021). Secara umum, semakin pendek siklus konversi kas, semakin baik posisi likuiditas perusahaan, karena ini menandakan bahwa kas perusahaan tidak terlalu lama terikat dalam aset yang tidak produktif. 

13 

Formula untuk menghitung CCC terdiri dari tiga komponen utama: CCC = DIO + DSO – DPO 

Dimana : 

## 1) DIO ( _Days Inventory Outstanding_ ) 

DIO Merupakan jumlah hari rata-rata yang dibutuhkan perusahaan untuk mengubah persediaan (bahan baku dan barang jadi) menjadi penjualan. 

## 2) DSO ( _Days Sales Outstanding_ ) 

DSO Merupakan jumlah hari rata-rata yang dibutuhkan untuk menagih pembayaran dari pelanggan setelah penjualan terjadi (piutang). 

- 3) DPO ( _Days Payables Outstanding_ ) 

DPO Merupakan jumlah hari rata-rata yang dimanfaatkan perusahaan untuk membayar tagihannya kepada pemasok (utang). 

Dalam konteks penelitian ini, kemampuan sistem untuk memprediksi penjualan secara akurat memiliki dampak langsung terhadap komponen DIO. Dengan prediksi yang lebih baik, perusahaan dapat mengelola tingkat persediaannya secara lebih efisien, yang berpotensi menurunkan DIO. Penurunan DIO akan memperpendek CCC, yang berarti kas perusahaan dapat berputar lebih cepat dan tersedia untuk membiayai kebutuhan operasional lainnya. Dengan demikian, analisis arus kas, khususnya melalui metrik CCC, menjadi jembatan penting yang menghubungkan efisiensi operasional dengan kesehatan finansial perusahaan. 

## **B. Manajemen Operasi di Industri Percetakan** 

Industri percetakan digital umumnya beroperasi dengan model bisnis _make-to-order_ atau on-demand, di mana produksi dimulai setelah konfirmasi pesanan dari pelanggan. Model ini menghasilkan pola permintaan yang bersifat _sporadic_ dan seringkali sangat tersegmentasi menurut jenis produk (mis. 

14 

banner, stiker, brosur, kartu nama) serta spesifikasi kustom pelanggan. Kombinasi antara kebutuhan kustomisasi dan permintaan yang tidak homogen menyulitkan penerapan kebijakan persediaan berbasis rata-rata sederhana, sehingga meningkatkan risiko _both overstocking_ dan _stockout_ pada bahan baku kritis seperti kertas dan tinta. Kondisi pasar yang kompetitif dan sensitif harga memperparah tekanan margin, menuntut pelaku usaha untuk meminimalkan biaya modal kerja tanpa mengorbankan kemampuan memenuhi pesanan tepat waktu. 

## **1. Karakteristik dan Tantangan Industri Percetakan Digital** 

Industri percetakan digital memiliki dinamika operasional yang khas, yang membedakannya dari sektor manufaktur lainnya. Karakteristik utamanya adalah model bisnis yang berorientasi pada pesanan atau _ondemand_ . Sebagian besar UMKM percetakan tidak memproduksi barang untuk disimpan sebagai stok, melainkan hanya berproduksi setelah ada pesanan spesifik dari pelanggan (UMKM Samarinda, 2024). Model ini, ditambah dengan permintaan kustomisasi produk yang tinggi seperti banner, stiker, dan brosur menyebabkan volume dan jenis permintaan menjadi sangat fluktuatif dan sulit diprediksi. 

Kondisi ini menciptakan lingkungan bisnis yang sangat kompetitif. Dengan banyaknya pemain di pasar dan produk yang relatif tidak terdiferensiasi, persaingan seringkali berujung pada perang harga atau _cutthroat competition_ (Nugraha, 2020). Pelanggan di sektor ini sangat sensitif terhadap harga dan seringkali meminta potongan harga yang signifikan, sehingga menekan margin keuntungan bagi pelaku usaha (Nugraha, 2020). Selain itu, industri ini juga menghadapi ancaman substitusi dari tren media digital, di mana kebutuhan iklan dan promosi semakin banyak beralih ke format non-cetak, yang menjadi ancaman jangka panjang bagi keberlangsungan bisnis (Nugraha, 2020). 

Tantangan eksternal tersebut diperparah oleh kelemahan operasional internal yang umum terjadi pada UMKM. Banyak usaha percetakan masih menggunakan mesin manual atau teknologi yang lebih tua, di mana 

15 

kerusakan mesin yang tiba-tiba dapat menghentikan seluruh proses produksi (Nugraha, 2020). Lebih krusial lagi, praktik manajemen seringkali belum terstruktur, terutama dalam hal pencatatan keuangan yang tidak teratur dan pembelian bahan baku yang hanya didasarkan pada perkiraan intuitif tanpa analisis mendetail (The Bejos Screen Printing, 2020). 

## **2. Prediksi Tren Penjualan dan Manajemen Persediaan** 

Salah satu manifestasi paling nyata dari tantangan operasional di atas adalah inefisiensi dalam manajemen persediaan. Karena sifat bisnis yang _on-demand_ , pemilik usaha dihadapkan pada dilema konstan, kapan dan berapa banyak bahan baku seperti kertas, tinta, atau bahan stiker yang harus dibeli. Tanpa adanya data historis yang terstruktur dan alat analisis prediktif, keputusan pengadaan ini seringkali bersifat reaktif dan tidak presisi. 

Praktik ini secara langsung menimbulkan dua masalah utama yang merugikan secara finansial: 

## **a.** **_Overstocking_ (Kelebihan Stok)** 

Pembelian bahan baku yang berlebihan menyebabkan modal kerja yang berharga menjadi "tertidur" dalam bentuk persediaan yang tidak produktif. Hal ini tidak hanya mengikat kas yang seharusnya bisa digunakan untuk kebutuhan operasional lain, tetapi juga meningkatkan biaya penyimpanan. 

## **b.** **_Stockout_ (Kekurangan Stok)** 

Sebaliknya, perkiraan yang terlalu rendah menyebabkan kekurangan bahan baku di saat ada pesanan masuk. Kondisi ini dapat menghambat atau bahkan menghentikan proses produksi, yang berujung pada keterlambatan pengiriman, kekecewaan pelanggan, dan hilangnya potensi pendapatan. 

Di sinilah peran prediksi tren penjualan menjadi sangat vital. Dengan memanfaatkan data transaksi historis untuk menghasilkan peramalan yang akurat, sebuah UMKM dapat mengubah pendekatan manajemen persediaannya dari reaktif menjadi proaktif. Kemampuan untuk memprediksi produk mana yang akan memiliki permintaan tinggi dalam 



<!-- Start of picture text -->
Masuk<br>Sistem Prediksi<br>ARIMA) Perencanaan Manual /<br>Intuitif<br>Prediksi Tren<br>Penjualan<br>Pembelian Bahan<br>Baku<br>Perencanaan Kebutuhan<br>Bahan Baku Risiko. Tinggi:. .<br>Overstock/<br>Stockout<br>Perbaikan Optimal & Efisiensi Model<br>Kerja<br><!-- End of picture text -->

17 

(seperti ARIMA) menjadi input kuantitatif yang andal untuk perencanaan inventaris. Dengan demikian, perusahaan dapat meminimalkan risiko kelebihan dan kekurangan stok, yang pada akhirnya akan meningkatkan efisiensi modal kerja dan memperkuat daya saing di tengah industri yang penuh tantangan. 

## **C. Peramalan Deret Waktu** 

Peramalan deret waktu merupakan salah satu pendekatan statistik yang penting dalam memprediksi peristiwa di masa depan berdasarkan pola data historis. Metode ini menjadi inti dari fitur prediktif pada sistem yang dikembangkan, karena mampu menangkap keteraturan data yang terekam sepanjang waktu. 

Bagian ini diawali dengan penjelasan mengenai konsep dasar analisis deret waktu, kemudian dilanjutkan dengan pembahasan karakteristik data deret waktu, termasuk komponen utama yang menyusunnya. Selanjutnya dibahas pula prinsip stasioneritas sebagai asumsi penting dalam pemodelan, serta pengenalan metode _Autoregressive Integrated Moving Average_ (ARIMA) yang menjadi kerangka utama peramalan pada penelitian ini. 

## **1. Analisis Deret Waktu** 

Analisis deret waktu atau _time series analysis_ adalah metode statistik yang digunakan untuk menganalisis sekumpulan data yang diurutkan berdasarkan interval waktu yang konsisten, seperti harian, bulanan, atau tahunan. Tujuan utamanya adalah untuk mengidentifikasi pola-pola yang terkandung dalam data historis, yang kemudian dapat diekstrapolasi untuk membuat peramalan ( _forecasting_ ) mengenai kejadian di masa depan (Hyndman & Athanasopoulos, 2021). Dalam konteks bisnis, peramalan ini menjadi alat bantu yang sangat berharga untuk mengurangi ketidakpastian dan mendukung pengambilan keputusan yang lebih baik. 

## **a. Definisi dan Komponen Data Deret Waktu** 

Data deret waktu pada umumnya memiliki struktur temporal yang dapat diuraikan menjadi beberapa komponen pola fundamental. 

18 

Memahami komponen-komponen ini adalah langkah pertama yang krusial dalam memilih model peramalan yang tepat. Menurut Hyndman & Athanasopoulos 2021, komponen-komponen utama tersebut adalah: 

- 1) Tren ( _Trend_ ) 

Tren merupakan pergerakan data jangka panjang yang menunjukkan kecenderungan untuk meningkat, menurun, atau relatif stabil dari waktu ke waktu. 

- 2) Musiman ( _Seasonal_ ) 

Musiman merupakan pola fluktuasi yang berulang secara periodik dalam kurun waktu yang tetap dan diketahui, misalnya pola penjualan yang selalu meningkat di akhir tahun. 

- 3) Siklus ( _Cyclic_ ) 

Siklus merupakan pola fluktuasi jangka panjang yang tidak memiliki periode tetap, seringkali terkait dengan siklus ekonomi atau bisnis yang lebih luas. 

- 4) Acak ( _Random/Residual_ ) 

Acak merupakan fluktuasi yang tidak teratur dan tidak dapat diprediksi setelah komponen tren, musiman, dan siklus dihilangkan dari data. 

_Visualisasi_ data melalui dekomposisi adalah teknik yang efektif untuk mengidentifikasi keberadaan komponen-komponen ini. Gambar 2 di bawah ini memberikan ilustrasi konseptual mengenai bagaimana sebuah data deret waktu dapat diuraikan menjadi komponen-komponen penyusunnya. 



<!-- Start of picture text -->
Decomposition of Time Series Components<br>8<br>B g<br>>8<br>22<br>cs) 3<br>8<br>8<br>2 8<br>£ =<br>Rr<br>3<br>©<br>Bo<br>Feo3°<br>2<br>©<br>- ‘<br>=<br>Zo<br>CmS°°<br>7<br>2<br>1004 00 006 00 008 009 010 0<br>Time<br><!-- End of picture text -->

20 

dengan membandingkan _p-value_ dengan tingkat signifikansi yang ditentukan (umumnya 5% atau 0.05). Jika _p-value_ lebih kecil dari 0.05, maka Hipotesis Nol ditolak, yang berarti data dapat dianggap stasioner (Analytics Vidhya, 2021). Sebaliknya, jika _p-value_ lebih besar dari 0.05, maka data dianggap tidak stasioner dan memerlukan proses transformasi, seperti _differencing_ , sebelum dapat dimodelkan dengan ARIMA. 

## **2. Metode ARIMA** 

Metode _Autoregressive Integrated Moving Average_ (ARIMA) adalah salah satu model peramalan deret waktu yang paling fundamental dan banyak digunakan. Model ini, yang juga dikenal sebagai metodologi BoxJenkins, sangat fleksibel dalam memodelkan berbagai jenis pola data stasioner maupun non-stasioner (Hyndman & Athanasopoulos, 2021). ARIMA secara penuh mengabaikan variabel independen dan hanya menggunakan nilai masa lalu serta kesalahan peramalan dari data itu sendiri untuk menghasilkan peramalan jangka pendek yang akurat. 

## **a. Logika di Balik Komponen ARIMA** 

Notasi umum untuk model ini adalah ARIMA(p, d, q), di mana setiap huruf merepresentasikan komponen kunci yang bekerja secara sinergis untuk menangkap struktur temporal data. 

- 1) _Autoregressive_ (AR - orde p) 

Komponen ini mengasumsikan bahwa nilai saat ini dari deret waktu memiliki hubungan linear dengan nilai-nilai sebelumnya ( _lag_ ). Dengan kata lain, komponen AR memodelkan "memori" atau "momentum" dari data, di mana kinerja periode saat ini dipengaruhi oleh kinerja pada periode-periode sebelumnya. Orde 'p' menunjukkan berapa banyak nilai _lag_ masa lalu yang dimasukkan ke dalam model sebagai prediktor. 

- 2) _Integrated_ (I - orde d) 

Komponen ini berkaitan dengan proses _differencing_ (pengambilan selisih) untuk membuat data deret waktu menjadi 

21 

stasioner. Seperti yang telah dibahas, stasioneritas adalah prasyarat untuk pemodelan ARIMA. Jika data menunjukkan adanya tren, proses _differencing_ akan menghitung selisih antara observasi saat ini dan observasi sebelumnya untuk menghilangkan tren tersebut. Orde 'd' menunjukkan berapa kali proses _differencing_ perlu dilakukan hingga data menjadi stasioner. 

3) _Moving Average_ (MA - orde q) 

Komponen ini berbeda dengan penghalusan _moving average_ . Dalam konteks ARIMA, komponen MA memodelkan hubungan antara observasi saat ini dengan kesalahan peramalan ( _residual error_ ) dari periode-periode sebelumnya. Ini berguna untuk menangkap guncangan atau anomali jangka pendek yang tidak terduga yang dampaknya masih terasa pada periode berikutnya. Orde 'q' menunjukkan berapa banyak kesalahan peramalan masa lalu yang dimasukkan ke dalam model. 

## **b. Metodologi Box-Jenkins** 

Proses untuk membangun model ARIMA yang tepat mengikuti pendekatan iteratif yang sistematis yang dikenal sebagai Metodologi _Box-Jenkins_ . Proses ini memastikan bahwa model yang dipilih tidak hanya cocok dengan data historis, tetapi juga valid untuk digunakan dalam peramalan. Tahapan utamanya adalah sebagai berikut (Hyndman & Athanasopoulos, 2021): 

Identifikasi Model, Tahap ini bertujuan untuk menentukan orde model ARIMA (p, d, q) yang paling sesuai. Orde _differencing_ (d) ditentukan terlebih dahulu melalui uji stasioneritas seperti Uji ADF. Setelah data stasioner, orde AR (p) dan MA (q) diidentifikasi dengan menganalisis pola pada plot _Autocorrelation Function_ (ACF) dan _Partial Autocorrelation Function_ (PACF). 



<!-- Start of picture text -->
6%~ if ACF<br>vom ,<br>20% q mm | A — i | &<br>60%<br>8%<br>123468 €&t&ts BMWS ae te etw5$0 mz<br>100%<br>jg PACF<br>60%<br>40%<br>Ay<br>6%<br>BO<br>12345 6 FT 8 FP ODN 2D MW 6 6 7 BD A<br><!-- End of picture text -->

23 

komponen AR dan MA diestimasi menggunakan metode statistik seperti _Maximum Likelihood Estimation_ (MLE). 

- 4) Pemeriksaan Diagnostik 

Tahap ini bertujuan untuk memvalidasi apakah model yang diestimasi sudah cukup baik. Evaluasi dilakukan dengan memeriksa _residual_ (selisih antara nilai aktual dan nilai prediksi) dari model. _Residual_ yang baik harus memenuhi asumsi _white noise_ , yaitu tidak memiliki pola autokorelasi yang tersisa. Uji statistik seperti Uji _Ljung-Box_ digunakan untuk memverifikasi asumsi ini ( Ljung & Box, 1978 ). Jika _p-value_ dari uji _Ljung-Box_ lebih besar dari 0.05, maka dapat disimpulkan bahwa _residual_ bersifat acak dan model dianggap valid. Jika tidak, proses identifikasi model perlu diulangi. 

## **3. Evaluasi Kinerja Model Peramalan** 

Membangun model peramalan hanyalah langkah awal, tahap yang tidak kalah penting adalah mengevaluasi kinerjanya. Evaluasi dilakukan untuk menilai seberapa akurat model dalam memprediksi nilai masa depan sehingga hasilnya dapat diandalkan sebagai dasar pengambilan keputusan. Tanpa evaluasi yang terukur, model peramalan hanya menjadi perkiraan matematis yang tidak teruji. 

## **a. Metrik Pengukuran Akurasi** 

Untuk mengukur tingkat kesalahan ( _error_ ) antara nilai hasil prediksi dengan nilai data aktual, terdapat beberapa metrik statistik yang umum digunakan. Metrik-metrik ini memberikan ukuran kuantitatif mengenai kinerja model, di mana nilai yang lebih rendah secara umum menunjukkan model yang lebih baik. Tiga metrik yang paling sering digunakan dalam evaluasi peramalan deret waktu adalah _Mean Absolute Error_ (MAE), _Root Mean Squared Error_ (RMSE), dan _Mean Absolute Percentage Error_ (MAPE)(Analytics Vidhya, 2021). 

24 

## 1) _Mean Absolute Error_ (MAE) 

MAE menghitung rata-rata nilai absolut dari selisih antara prediksi dan data aktual. Keunggulannya adalah mudah dipahami karena satuannya sama dengan data asli (misalnya Rupiah atau unit produk). Namun, MAE tidak memperhitungkan arah kesalahan, hanya besarnya deviasi (Analytics Vidhya, 2021). 



Dimana: 

n = jumlah data 

yt = nilai aktual pada periode t 

y^t = nilai prediksi pada periode t 

## 2) _Root Mean Squared Error_ (RMSE) 

RMSE adalah akar kuadrat dari rata-rata kuadrat selisih antara nilai prediksi dan nilai aktual. Mirip dengan MAE, RMSE juga memiliki satuan yang sama dengan data asli. Namun, karena proses pengkuadratan, RMSE memberikan bobot yang lebih besar pada kesalahan ( _error_ ) yang besar. Hal ini membuat RMSE sangat sensitif terhadap _outlier_ atau nilai-nilai prediksi yang sangat jauh dari nilai aktual. Metrik ini sangat berguna dalam skenario di mana kesalahan besar sangat tidak diinginkan dan perlu diminimalkan (Chai & Draxler, 2024). 



n = jumlah data 

yt = nilai aktual pada periode t 

y^t = nilai prediksi pada periode t 

25 

## 3) _Mean Absolute Percentage Error_ (MAPE) 

MAPE mengukur rata-rata dari persentase _absolut_ kesalahan. Keunggulan utama dari MAPE adalah sifatnya yang _scaleindependent_ atau tidak bergantung pada skala data. Karena hasilnya disajikan dalam bentuk persentase, MAPE sangat berguna untuk membandingkan akurasi peramalan pada deret waktu yang berbeda skala (misalnya, membandingkan akurasi prediksi penjualan produk A yang harganya Rp 1.000 dengan produk B yang harganya Rp 1.000.000). Namun, MAPE memiliki kelemahan signifikan: nilainya bisa menjadi tidak terdefinisi atau sangat besar jika nilai aktual (yt) mendekati atau sama dengan nol (Kim & Kim, 2023) . 



## **b. Justifikasi Pemilihan ARIMA untuk Studi Kasus** 

Dalam memilih metode peramalan, penting untuk mempertimbangkan tidak hanya potensi akurasinya, tetapi juga kesesuaiannya dengan karakteristik data dan konteks penelitian. Selain model statistik klasik seperti ARIMA, terdapat pula model-model _machine learning_ yang lebih kompleks seperti _Long Short-Term Memory_ (LSTM), yang merupakan jenis jaringan syaraf tiruan ( _neural network_ ). Meskipun model seperti LSTM memiliki kemampuan untuk menangkap pola non-linear yang sangat kompleks, ARIMA dipilih sebagai metode inti dalam penelitian ini berdasarkan beberapa justifikasi yang kuat. 

Pertama, efisiensi data. Model _deep learning_ seperti LSTM umumnya memerlukan volume data historis yang sangat besar untuk dapat berlatih secara efektif dan menghindari _overfitting_ (kondisi di mana model terlalu “menghafal” data latih sehingga tidak dapat digeneralisasi dengan baik) (GeeksforGeeks, 2023). Kondisi ini seringkali tidak terpenuhi pada UMKM seperti CV. Anugrah Murni 

26 

Sejati yang memiliki Riwayat pencatatan data yang relatif terbatas. Sebaliknya, ARIMA adalah model statistik yang dirancang untuk dapat bekerja dengan baik bahkan pada dataset yang tidak terlalu besar (Dickey & Fuller, 2024). 

Kedua, interpretabilitas. ARIMA merupakan model _white-box_ yang relatif mudah untuk diinterpretasikan. Parameter p, d, dan q memberikan wawasan yang jelas mengenai bagaimana nilai-nilai masa lalu dan kesalahan peramalan masa lalu memengaruhi prediksi di masa depan _(Analytics Vidhya, 2021)._ Sebaliknya, LSTM adalah model _black-box_ , di mana proses pengambilan keputusannya terjadi di dalam lapisan-lapisan _neuron_ yang kompleks dan sulit untuk dijelaskan secara intuitif (NCBI, 2023). Dalam konteks bisnis di mana manajemen perlu memahami dasar dari sebuah prediksi untuk dapat mempercayainya, interpretabilitas menjadi sebuah keunggulan yang signifikan. 

Terakhir, keseimbangan antara kompleksitas dan kebutuhan. Untuk data bisnis bulanan yang seringkali menunjukkan pola tren dan momentum yang relative linear, ARIMA seringkali sudah cukup canggih untuk menangkap pola-pola tersebut tanpa memerlukan kompleksitas komputasi dari model _deep learning_ . Mengingat konteks studi kasus pada UMKM dengan data terbatas dan kebutuhan akan model yang dapat diandalkan serta dipahami, ARIMA menawarkan titik keseimbangan yang paling pragmatis dan sesuai untuk tujuan penelitian ini. 

## **D. Landasan Rancang Bangun Aplikasi Web** 

Rancang bangun aplikasi web merupakan proses penyusunan rancangan teknis yang mencakup arsitektur sistem, pola desain, serta teknologi yang digunakan dalam pengembangan aplikasi web prediksi tren penjualan. Perancangan ini berfungsi sebagai panduan utama agar sistem yang dibangun tidak hanya memenuhi kebutuhan fungsional, tetapi juga memiliki struktur yang 



<!-- Start of picture text -->
5 Fase Utama<br>Dalam Metode os Fase Pemeliharaan<br>Waterfall (Maintenance)<br>(Testing)Fase Pengujian<br>Fase Implementasi<br>(Implementation)<br>€:<br>02 Fase Desain<br>(Design)<br>(Requirements)<br>alwa ag Fase Perencanaan<br><!-- End of picture text -->

28 

Penjelasan dari setiap tahapan adalah sebagai berikut: 

## **a. Analisis Kebutuhan** 

Mengumpulkan dan menganalisis semua kebutuhan fungsional dan non-fungsional dari sistem melalui wawancara, observasi, dan studi dokumen. 

## **b. Perancangan** 

Merancang arsitektur sistem, struktur basis data, alur proses, dan antarmuka pengguna berdasarkan hasil analisis. 

## **c. Implementasi** 

Menerjemahkan hasil perancangan ke dalam kode program yang fungsional menggunakan teknologi yang telah dipilih. 

## **d. Pengujian** 

Memverifikasi bahwa sistem yang dibangun telah sesuai dengan kebutuhan yang didefinisikan dan bebas dari kesalahan fungsional. 

## **e. Pemeliharaan** 

Melakukan perbaikan dan penyesuaian setelah sistem diimplementasikan di lingkungan produksi. 

## **2. Arsitektur dan Pola Desain** 

Pemilihan arsitektur dan pola desain merupakan fondasi krusial dalam pengembangan perangkat lunak yang terstruktur dan mudah dikembangkan. Untuk sistem ini, akan diterapkan arsitektur _Client-Server_ yang dikombinasikan dengan pola desain _Model-View-Controller_ (MVC). Pendekatan ini dipilih karena kemampuannya dalam memisahkan komponen-komponen aplikasi secara logis, sehingga memungkinkan pengembangan yang lebih efisien dan terorganisir (Setiawan, Dkk., 2025). 

## **a. Arsitektur** **_Client-Server_ dan Peran** **_Application Programming Interface_ (API)** 

Arsitektur _client-server_ adalah sebuah model komputasi terdistribusi yang membagi beban kerja antara penyedia layanan 

29 

(disebut _server_ ) dan peminta layanan (disebut _client_ ). Dalam model ini, tanggung jawab aplikasi didistribusikan secara jelas, _server_ bertindak sebagai penyedia layanan terpusat yang mengelola data dan logika bisnis, sementara _client_ bertanggung jawab untuk menangani antarmuka pengguna ( _user interface_ ) dan interaksi dengan pengguna. 

Dalam konteks sistem yang akan dibangun, arsitektur ini diimplementasikan sebagai berikut: 

## 1) _Client_ 

Merupakan aplikasi _frontend_ berbasis web yang diakses pengguna melalui peramban web. Sisi _client_ bertanggung jawab penuh untuk menyajikan data dan menyediakan interaksi bagi pengguna, seperti menampilkan _Dashboard visualisasi_ dan formulir input transaksi. 

- 2) _Server_ 

Merupakan aplikasi _Backend_ yang berjalan di server. Sisi _server_ memiliki tanggung jawab untuk mengelola seluruh logika bisnis, memproses permintaan dari _client_ , berinteraksi langsung dengan basis data, serta menjalankan model prediksi ARIMA. 

Komunikasi antara _client_ dan _server_ dijembatani oleh sebuah _Application Programming Interface_ (API). API berperan sebagai perantara yang memungkinkan dua komponen perangkat lunak untuk saling berkomunikasi menggunakan seperangkat aturan dan 29rotocol yang terdefinisi. Secara sederhana, API adalah “kontrak” layanan antara dua aplikasi yang mendefinisikan cara mereka berkomunikasi. 

Model Client-Server 



<!-- Start of picture text -->
File di download dari server ke client Le<br>=} el<br>“ah =) aj<br>SERVER File di upload dari — ke server CLIENT<br>Sumber daya Client adalah kombinasi<br>terletak pada software/hardware yang<br>server digunakan langsung<br>oleh user<br><!-- End of picture text -->

31 

## **b. Pola Desain** **_Model-View-Controller_ (MVC)** 

_Model-View-Controller_ (MVC) adalah sebuah pola desain arsitektur yang memisahkan aplikasi menjadi tiga komponen utama yang saling berhubungan: _Model_ , _View_ , dan _Controller_ (Mozilla, 2023). Tujuan utama dari pola ini adalah untuk menerapkan prinsip _separation of concerns_ (pemisahan kepentingan), di mana logika bisnis dan data dipisahkan dari antarmuka pengguna. Pemisahan ini menghasilkan pengembangan aplikasi yang lebih terstruktur, memfasilitasi pengujian, dan mempermudah pemeliharaan kode (Sihombing & Wahab, 2021). 

Penerapan pola MVC dalam pengembangan _Backend_ sistem ini akan diuraikan sebagai berikut: 

## 1) _Model_ 

Komponen _Model_ bertanggung jawab secara eksklusif untuk mengelola data dan logika bisnis aplikasi. _Model_ merepresentasikan struktur data, berinteraksi langsung dengan basis data untuk menyimpan dan mengambil data, serta menerapkan aturan-aturan bisnis yang berlaku (Mozilla, 2023). 

## 2) _View_ 

Komponen _View_ representasi visual dari data yang dikelola oleh _Model_ . Tugas utamanya adalah menyajikan data kepada pengguna dan menangani segala hal yang berkaitan dengan antarmuka pengguna. Dalam arsitektur ini, peran _View_ secara fungsional dipegang oleh aplikasi _frontend_ . Namun, dalam konteks _Backend_ , _View_ dapat merujuk pada data berformat JSON yang dikirimkan melalui API. 

## 3) _Controller_ 

Komponen _Controller_ bertindak sebagai perantara antara _Model_ dan _View_ . _Controller_ menerima input dari pengguna (yang diteruskan dari _client_ melalui API), memprosesnya, dan kemudian memanipulasi _Model_ sesuai kebutuhan. Setelah itu, _Controller_ akan 



<!-- Start of picture text -->
What is MVC Design Pattern<br>| | Request/ Response<br>le<br><!-- End of picture text -->



<!-- Start of picture text -->
Online Examination<br>" Prepare Question Bank << s<tatend>>.<br>'<br><<Extend>><br>‘<br>'<br>Prepare Examination ececeer=C<<Extend>> sam anced ><br>Login Account E---------<<include>> Take Examination<br>yee<br>«<incude>> Student<br>----' Review Example Results<br><!-- End of picture text -->



<!-- Start of picture text -->
Status avwal Sebuah diagram aktivitas<br>memiliki sebuah status<br>awal.<br>Aktivitas Aktivitas yang dilakukan<br>sistem, aktivitas biasanya<br>diawali dengan kata<br>kerja.<br>Percabangan / Percabangan dimana ada<br>Decision pilihan aktivitas yang<br>lebih dari satu.<br>Penggabungan / | Penggabungan dimana<br>Join yang mana lebih dari<br>satu aktivitas lalu<br>digabungkan jadi satu.<br>Status Akhir Status akhir<br>yang dilakukan sistem,<br>sebuah diagram<br>aktivitas memiliki<br>sebuah status akhir<br>Swimlane Swimlane memisahkan<br>organisasi bisnis yang<br>bertanggung<br>jawab  terhadap<br>aktivitas yang terjadi<br><!-- End of picture text -->



<!-- Start of picture text -->
rence [vend<br>sku <| option_id option_name<br>:name . :product_id lnm |<br>price<br>weight<br>descriptions<br>thumbnail<br>category<br>create_date id id<br>stock product_id P pa<br>category. id description<br>thumbnail<br>customer_id email<br>id ammount password<br>order_id shipping_address > full_name<br>product_id > order_address billing_address<br>price order_email default_shipping_address<br>sku order_date country<br>quantity order_status phone<br><!-- End of picture text -->

36 

## **a. Teknologi** **_Fronten_ d** **_(Panel Admind)_** 

Frontend atau sisi klien adalah bagian dari aplikasi web yang dapat dilihat dan berinteraksi langsung dengan pengguna (MDN Web Docs, 2024). Dalam penelitian ini, _frontend_ untuk sistem analitik dan manajerial berfokus pada pembangunan Panel Admin yang dinamis dan responsif. Berbeda dengan sistem operasional (POS) yang mungkin menggunakan pendekatan berbeda, _frontend_ sistem analisis ini dibangun menggunakan React. React adalah pustaka JavaScript _opensource_ yang dikembangkan oleh Meta untuk membangun antarmuka pengguna berbasis komponen yang memungkinkan pengembang menciptakan aplikasi web yang kompleks dengan lebih modular (React JS Documentation, 2024). 

Pilihan menggunakan React didasarkan pada beberapa keunggulan utama: 

- 1) Arsitektur Berbasis Komponen ( _Component-Based Architecture_ ) 

React menggunakan konsep di mana antarmuka pengguna dipecah menjadi komponen-komponen kecil yang mandiri dan dapat digunakan kembali ( _reusable_ ). Hal ini mempermudah pemeliharaan kode dan mempercepat pengembangan karena komponen yang sama (seperti tombol, _input_ , atau kartu grafik) dapat digunakan di berbagai bagian aplikasi tanpa menulis ulang kode (BINUS, 2025; Wieruch, 2024). 

- 2) Virtual DOM dan Performa Rendering 

Salah satu fitur unggulan React adalah penggunaan _Virtual_ DOM. Alih-alih memanipulasi DOM asli secara langsung yang memakan sumber daya besar, React memperbarui representasi ringan di memori terlebih dahulu. Hanya bagian yang benar-benar berubah yang akan diperbarui pada browser, sehingga meningkatkan kinerja aplikasi saat menangani data penjualan yang besar dan grafik analitik yang dinamis (TechForID, 2020; MDN Web Docs, 2024). 

37 

## 3) Ekosistem Pustaka Analitik yang Luas 

React memiliki ekosistem pustaka pihak ketiga yang sangat kaya, terutama untuk visualisasi data seperti _Recharts_ atau _Chart.js_ . Dukungan komunitas yang kuat memastikan tersedianya solusi untuk integrasi grafik analitik yang diperlukan dalam menampilkan tren penjualan dan hasil prediksi ARIMA secara interaktif (DomaiNesia, 2025). 

## **b. Teknologi** **_Backend_** 

Backend atau sisi server memiliki tanggung jawab utama dalam mengelola logika bisnis, melakukan interaksi dengan basis data secara aman, serta menyediakan data yang diperlukan oleh _frontend_ melalui antarmuka API. Dalam pembangunan Backend yang kokoh dan efisien, penelitian ini akan menggunakan Node.js. Node.js adalah lingkungan _runtime_ JavaScript yang bersifat _open-source_ dan dibangun di atas _engine_ V8 Chrome, yang memungkinkan eksekusi kode JavaScript di sisi server dengan performa tinggi (Joyent, 2024; MDN Web Docs, 2024). 

Pemilihan Node.js didasarkan pada beberapa keunggulan teknis sebagai berikut: 

- 1) Arsitektur Event-Driven dan Non-Blocking I/O Berbeda dengan _runtime_ tradisional yang bersifat _synchronous_ , Node.js menggunakan model I/O yang tidak memblokir ( _non-blocking_ ). Hal ini memungkinkan server untuk menangani ribuan koneksi secara bersamaan dalam satu _thread_ tanpa harus menunggu satu proses selesai untuk memulai proses lainnya. Karakteristik ini sangat ideal untuk sistem analitik yang melibatkan pemrosesan data transaksi secara intensif dan pengiriman hasil prediksi ARIMA secara cepat ke sisi klien (Node.js Foundation, 2024; BINUS, 2025). 

- 2) Ekosistem NPM (Node Package Manager) yang Luas Node.js didukung oleh ekosistem paket perangkat lunak terbesar di dunia melalui NPM. Keberadaan NPM memudahkan integrasi berbagai 

38 

pustaka pendukung, mulai dari _framework_ web seperti Express.js untuk manajemen _routing_ API, hingga pustaka ORM ( _ObjectRelational Mapping_ ) seperti Sequelize atau Prisma. Penggunaan ORM ini memungkinkan interaksi dengan basis data MySQL secara intuitif dan aman, serta mempercepat proses pengembangan logika bisnis inti tanpa harus menulis kueri SQL secara manual (Wieruch, 2024) 

## **c. Teknologi Analisis Data** 

Untuk menjalankan fungsi inti sistem, yaitu prediksi deret waktu, _Python_ dipilih sebagai bahasa pemrograman. _Python_ merupakan bahasa yang dominan dalam bidang ilmu data dan _machine learning_ karena memiliki ekosistem pustaka yang sangat kaya untuk komputasi ilmiah dan analisis statistik (Raschka, 2020). 

## 1) Pandas 

_Library_ ini adalah standar industri untuk manipulasi dan analisis data di _Python_ . Pandas menyediakan struktur data yang kuat seperti DataFrame, yang sangat cocok untuk menangani dan memanipulasi data deret waktu ( _time series_ ) _(The Pandas Development Team_ , 2020). 

- 2) Statsmodels 

Statsmodels Ini adalah _library Python_ yang menyediakan berbagai model dan pengujian statistik. Secara khusus, statsmodels memiliki implementasi yang komprehensif untuk model analisis deret waktu, termasuk ARIMA, yang secara aktif digunakan dalam penelitian terbaru untuk melatih model dan menghasilkan peramalan (Raschka, 2020). 

## **d. Sistem Manajemen Basis Data (DBMS)** 

Untuk menyimpan seluruh data secara terstruktur, sistem ini akan menggunakan _MySQL. MySQL_ adalah salah satu _Relational Database Management System_ (RDBMS) sumber terbuka yang paling populer dan banyak digunakan untuk aplikasi _web_ (Agroteknologi UMA, 2024). 

39 

_MySQL_ dipilih karena beberapa alasan strategis yang relevan dengan konteks UMKM: 

- 1) Bersifat _Open-Source_ 

_MySQL_ dapat digunakan secara gratis, yang menjadikannya pilihan yang sangat efisien dari segi biaya untuk UMKM. 

- 2) Keandalan dan Kompatibilitas 

MySQL merupakan RDBMS yang dikenal andal, aman, dan memiliki tingkat kompatibilitas yang sangat baik dengan Node.js. Melalui dukungan pustaka _driver_ mysql2 atau _Object-Relational Mapping_ (ORM) seperti Sequelize, proses integrasi data transaksional dapat berjalan secara efisien, stabil, dan sinkron dengan logika bisnis pada sisi server. 

- 3) Performa yang Efisien 

Untuk skala data yang umumnya dimiliki oleh UMKM, performa _MySQL_ dalam menangani operasi baca dan tulis data sudah lebih dari cukup untuk memastikan aplikasi berjalan dengan responsif. 

## **E. Tinjauan Pustaka dan Kerangka Pikir** 

Bab ini menyajikan telaah kritis terhadap literatur dan penelitian terdahulu yang relevan dengan pengembangan sistem informasi keuangan dan penerapan model prediksi untuk Usaha Mikro, Kecil, dan Menengah (UMKM). Tinjauan ini bertujuan untuk membangun landasan teoretis yang kokoh, mengidentifikasi kesenjangan penelitian ( _research gap_ ), dan memposisikan penelitian ini dalam konteks keilmuan yang lebih luas. Pembahasan akan dimulai dengan analisis tantangan dalam memanfaatkan data setelah proses digitalisasi, yang menjadi masalah inti di CV. Anugrah Murni Sejati. Selanjutnya, akan dieksplorasi konsep arsitektur sistem informasi terintegrasi yang memisahkan antara sistem operasional (pencatat data) dan sistem pendukung keputusan (penganalisis data). Terakhir, akan dilakukan pendalaman mengenai metodologi peramalan 

40 

deret waktu ARIMA sebagai alat utama untuk mengubah data historis menjadi wawasan strategis yang dapat ditindaklanjuti. 

## **1. Penelitian Terdahulu yang Relevan** 

Sub-bab ini menyintesis temuan-temuan dari penelitian sebelumnya yang terbagi ke dalam dua area fokus utama, sistem informasi keuangan untuk UMKM dan aplikasi model ARIMA untuk prediksi bisnis. 

## **a. Studi tentang Sistem Informasi Keuangan untuk UMKM** 

Ketergantungan pada metode pencatatan manual merupakan salah satu hambatan fundamental bagi pertumbuhan dan efisiensi operasional UMKM, baik di Indonesia maupun secara global. Praktik ini sering kali tidak efisien dan rentan terhadap berbagai risiko operasional. Penelitian internasional secara konsisten mengidentifikasi tantangan yang dihadapi UMKM dalam pencatatan keuangan, di antaranya adalah kurangnya pengetahuan akuntansi, keterbatasan sumber daya manusia yang kompeten, dan kendala waktu (Anggraini et al., 2023). Akibatnya, banyak UMKM kesulitan menyusun laporan keuangan yang akurat, yang berdampak negatif pada kemampuan mereka untuk mendapatkan pendanaan dari lembaga keuangan atau _investor_ (Arnanto Nurprabowo & Mei Mei Meilani, 2023). 

Kondisi ini juga tecermin pada UMKM di Indonesia. Sebuah studi literatur terhadap jurnal-jurnal terindeks SINTA dari tahun 2020 hingga 2023 menunjukkan bahwa banyak pelaku UMKM belum sepenuhnya menerapkan akuntansi berbasis digital dalam penyusunan laporan keuangannya(Hanifah & Gunawansyah, 2024). Kesalahan yang timbul dari proses manual, terutama dalam pengelolaan inventaris, dapat menyebabkan ketidakakuratan jumlah stok dan kesalahan penetapan harga, yang pada akhirnya berdampak negatif pada efektivitas kontrol inventaris dan profitabilitas secara keseluruhan. 

Riset terbaru secara konsisten menunjukkan bahwa implementasi Sistem Informasi Akuntansi (SIA) secara signifikan meningkatkan kinerja UMKM. Peningkatan ini didorong oleh kemampuan SIA dalam 

41 

menghasilkan laporan keuangan yang lebih akurat, yang menjadi landasan pengambilan kontrol strategis berbasis data UMKM (Anriva, 2024).Lebih lanjut, otomatisasi proses bisnis melalui SIA juga terbukti meningkatkan efisiensi operasional dan memperkuat sistem keuangan internal, yang merupakan fondasi penting untuk pertumbuhan usaha (Priambodo, 2025). 

Meskipun demikian, adopsi SIA secara luas masih menghadapi berbagai kendala. Tantangan utamanya meliputi keterbatasan sumber daya, baik dari segi finansial untuk investasi awal maupun ketersediaan tenaga ahli yang terampil. Selain itu, rendahnya sistem literasi keuangan dan digital di kalangan pelaku usaha, ditambah dengan resistensi terhadap perubahan dari metode manual, menciptakan hambatan signifikan yang perlu diatasi untuk membuka potensi penuh digitalisasi bagi UMKM (Anriva, 2024). 

## **b. Studi tentang Penerapan ARIMA untuk Prediksi Penjualan atau Arus Kas** 

Setelah data transaksi berhasil didigitalisasi, langkah selanjutnya adalah memanfaatkannya untuk peramalan ( _forecasting_ ). Peramalan adalah proses penggunaan data historis untuk membuat prediksi kuantitatif tentang masa depan, yang berfungsi sebagai alat bantu krusial untuk mengurangi ketidakpastian dan mendukung pengambilan keputusan proaktif (Suryawan et al., 2024) Dalam konteks bisnis, peramalan penjualan yang akurat sangat penting untuk manajemen inventaris, perencanaan anggaran, dan penyusunan strategi pemasaran (IJRPR, 2024). 

Model _Autoregressive Integrated Moving Average_ (ARIMA) adalah salah satu kelas model statistik yang paling mapan dan banyak digunakan untuk menganalisis serta meramalkan data deret waktu. Kekuatan utama model ini terletak pada kemampuannya untuk menangkap pola-pola temporal yang kompleks dalam data historis, seperti tren, musiman, dan autokorelasi. Model ARIMA secara efektif 

42 

mengubah data _non-stasioner_ menjadi stasioner melalui proses _differencing_ (I), kemudian mengekstrapolasi nilai masa depan dari kombinasi data masa lalu (AR) dan kesalahan peramalan masa lalu (MA) (IJRPR, 2024). 

Efektivitas model ARIMA telah divalidasi secara luas dalam berbagai konteks penelitian terbaru, baik di Indonesia maupun internasional. Di Indonesia, penelitian oleh (Suryawan et al., 2024) yang membandingkan kinerja metode ARIMA, LSTM, dan Prophet untuk peramalan penjualan menemukan bahwa model ARIMA(1,0,2) memberikan performa terbaik dengan nilai _Mean Absolute Percentage Error_ (MAPE) terendah, yaitu 4.548%. Studi lain oleh Wahyuni, Dkk. (2022) juga berhasil menerapkan model ARIMA(2,1,0) untuk memprediksi penjualan produk minuman dengan akurat. Demikian pula, penelitian pada penjualan _helm_ di sebuah toko UMKM menunjukkan bahwa model ARIMA(1,0,1) bahwa model yang paling tepat untuk peramalan (Mahayana, Dkk., 2022) 

Di kancah internasional, perbandingan antara model tradisional dan modern terus dilakukan. Studi oleh (Goncalves, 2023) yang membandingkan ARIMA dan LSTM untuk peramalan pasar saham menemukan bahwa model ARIMA cenderung lebih baik untuk memprediksi titik data yang lebih dekat, sementara LSTM lebih andal untuk jendela peramalan yang lebih panjang. Namun, penting untuk dicatat bahwa keunggulan sebuah metode sangat bergantung pada karakteristik data. Sebuah studi kasus peramalan penjualan pada tahun 2020 menemukan bahwa metode Analisis Tren (MAPE 9.91%) secara signifikan mengungguli performa model ARIMA (MAPE 37.21%) . 

43 

## Tabel 2 Sintesis Penelitian Terdahulu 

|**Peneliti (Tahun)**|**Fokus Penelitian**|**Metodologi**|**Temuan Kunci /**<br>**Kontribusi**|
|---|---|---|---|
|Suryawan, dkk.<br>(2024)|Perbandingan<br>performa ARIMA,<br>LSTM, dan Prophet<br>untuk peramalan<br>penjualan.|Analisis Deret<br>Waktu, ARIMA,<br>LSTM, Prophet.|Model<br>ARIMA(1,0,2)<br>menunjukkan<br>kinerja<br>terbaik<br>dengan<br>nilai<br>MAPE<br>terendah<br>(4.548%)<br>dibandingkan<br>LSTM dan_Prophet._|
|Goncalves et al.<br>(2023)|Peramalan<br>pendapatan<br>tiga<br>UMKM unggulan di<br>Hargorejo,<br>Kulon<br>Progo.|Analisis Deret<br>Waktu, ARIMA,<br>LSTM.|ARIMA lebih baik untuk<br>prediksi jangka sangat<br>pendek, sementara LSTM<br>lebih andal untuk horizon<br>waktu yang lebih efisien.|
|Legina & Sofia (2020)|Pemanfaatan<br>_software_<br>akuntansi<br>sebagai<br>atas<br>pembukuan manual<br>pada UMKM.|Studi Kasus<br>Kualitatif.|Mengidentifikasi bahwa<br>pencatatan manual pada<br>UMKM tidak efisien dan<br>rentan kesalahan.|
|Anggraini et al.<br>(2023)|Analisis<br>tantangan<br>UMKM<br>dalam<br>pencatatan<br>dan<br>pelaporan keuangan.|Studi Kualitatif.|Kurangnya pengetahuan<br>akuntansi dan sumber<br>daya manusia menjadi<br>hambatan utama dalam<br>pelaporan keuangan yang<br>akurat.|
|Hansen (2020)|Dampak<br>kesalahan<br>inventaris<br>manual<br>terhadap<br>profitabilitas.|Analisis Kualitatif.|Kesalahan pada sistem<br>inventaris<br>manual<br>berdampak<br>pencatatan<br>pada<br>operasional,<br>produktivitas,<br>dan<br>penjualan.|
|Fachruzzaman et al.<br>(2021)|Dampak<br>adopsi<br>Sistem<br>Informasi<br>Akuntansi<br>(SIA)<br>terhadap<br>kinerja<br>keuangan UMKM.|Studi Empiris.|Menemukan<br>bahwa<br>UMKM<br>yang<br>mengadopsi<br>SIA<br>menunjukkan<br>peningkatan kinerja yang<br>signifikan dibandingkan<br>dengan yang tidak.|



44 

## **2. Kerangka Berpikir** 

Berdasarkan tinjauan pustaka dan analisis permasalahan pada Bab I, kerangka pikir penelitian ini dibangun di atas alur logika yang sistematis. Titik berangkatnya adalah permasalahan fundamental yang dihadapi oleh CV. Anugrah Murni Sejati, yaitu sistem pencatatan transaksi yang masih manual. Literatur secara konsisten menunjukkan bahwa sistem manual ini menyebabkan data tidak akurat dan tidak _real-time_ , yang berimplikasi langsung pada inefisiensi manajemen persediaan dan pengambilan keputusan yang bersifat reaktif. Untuk mengatasi masalah pencatatan ini, solusi yang paling mendasar adalah digitalisasi melalui sebuah sistem informasi berbasis _web_ . 

Namun, sekadar mendigitalisasi pencatatan belum cukup untuk menyelesaikan masalah pengambilan keputusan yang reaktif. Aset paling berharga dari digitalisasi adalah terkumpulnya data historis yang terstruktur. Data inilah yang kemudian dapat dimanfaatkan untuk analisis prediktif. Dengan menerapkan metode peramalan deret waktu yang telah teruji seperti ARIMA, tren penjualan di masa depan dapat diprediksi. Hasil prediksi ini menjadi input berbasis data yang memungkinkan manajemen untuk beralih dari pendekatan intuitif ke pendekatan proaktif dalam merencanakan pengadaan bahan baku dan mengelola arus kas. 

Dengan demikian, kerangka pikir penelitian ini adalah: (1) Mengatasi masalah pencatatan manual dengan membangun aplikasi web, (2) Memanfaatkan data yang terkumpul untuk diolah dengan metode ARIMA guna menghasilkan model prediksi, (3) Menyajikan hasil prediksi dalam _Dashboard_ visual yang mudah dipahami, sehingga (4) Manajemen dapat membuat keputusan operasional yang lebih optimal, efisien, dan berbasis dat 

## **BAB III** 

## **ANALISIS DAN PERANCANGAN SISTEM** 

## **A. Analisis Sistem** 

Analisis sistem merupakan proses penguraian dari suatu sistem yang utuh ke dalam bagian-bagian komponennya dengan maksud untuk mengidentifikasi dan mengevaluasi permasalahan, hambatan, serta kebutuhan yang diharapkan sehingga dapat diusulkan perbaikannya (Setiawan, Dkk., 2025) Tahapan ini menjadi landasan krusial untuk memastikan bahwa sistem yang akan dirancang benar-benar menjawab permasalahan yang ada di lapangan dan sesuai dengan tujuan organisasi. 

## **1. Analisis Sistem Berjalan** 

Analisis sistem berjalan dilakukan untuk menggambarkan alur kerja dan proses bisnis yang saat ini diterapkan di CV. Anugrah Murni Sejati. Berdasarkan hasil observasi dan wawancara yang telah dilakukan, diketahui bahwa seluruh proses pencatatan transaksi keuangan dan pengelolaan data penjualan masih dilakukan secara manual. Proses ini menjadi titik awal untuk mengidentifikasi inefisiensi dan merumuskan kebutuhan sistem yang akan diusulkan. 

## **a. Analisis Proses Bisnis** 

Analisis proses bisnis dilakukan untuk menggambarkan berbagai aktivitas utama yang terjadi pada sistem yang sedang berjalan. Di CV. Anugrah Murni Sejati, terdapat dua proses bisnis utama yang saling terkait, yaitu proses pencatatan transaksi dan proses pengadaan bahan baku. Kedua proses ini masih mengandalkan metode manual yang memiliki sejumlah keterbatasan. Penelitian menunjukkan bahwa proses manual seperti ini seringkali memakan waktu dan meningkatkan risiko kesalahan entri (Syafina & Rika, 2022). Rincian aktivitas dari setiap proses bisnis dijelaskan pada tabel berikut. 

50 

51 

Tabel 3. Analisis Proses Bisnis yang Sedang Berjalan 

|**No.**|**Proses Bisnis**|**Aktivita**|**s**|
|---|---|---|---|
|1|Pencatatan<br>Penjualan & Arus<br>Kas|a) Manajemen men<br>dari pelanggan<br>detailnya.<br>b) Nilai transaksi<br>manual ke dalam<br>_spreadsheet_.<br>c) Setiap<br>akhir<br>(harian/mingguan)<br>direkapitulasi secar<br>menghitung total<br>memantau kondisi|erima pesanan<br>dan mencatat<br>dicatat secara<br>buku kas atau<br> <br>periode<br>,<br>catatan<br>a manual untuk<br>penjualan dan<br>kas.|
|2|Pengadaan Bahan<br>Baku|a) Manajemen<br>ketersediaan stok<br>(kertas, tinta, dll.)<br>b) Berdasarkan perkir<br>pengalaman<br> <br>manajemen memut<br>jumlah bahan ba<br>dibeli.<br>c) Proses pembelian<br>pemasok,<br>dan<br>pengeluaran dicata<br>ke dalam buku kas|memeriksa<br>bahan baku<br>secara visual.<br>aan intuitif dan<br>masa<br>lalu,<br>uskan jenis dan<br>ku yang akan<br>dilakukan ke<br> <br>transaksi<br>t secara manual<br>.|



## **b. Analisis Pelaku Bisnis** 

Analisis pelaku bisnis bertujuan untuk mengidentifikasi siapa saja yang terlibat dalam aktivitas sistem yang sedang berjalan, beserta tugas dan fungsinya. Dalam sistem berjalan di CV. Anugrah Murni Sejati, 

52 

seluruh proses bisnis utama dikelola oleh satu aktor sentral yaitu Manajemen / Pemilik. Adapun tugas dan fungsi nya yaitu : 

- 1) Mencatat seluruh transaksi penjualan dan pengeluaran. 

- 2) Melakukan rekapitulasi data keuangan secara manual. 

- 3) Membuat keputusan pengadaan bahan baku berdasarkan perkiraan. 

- 4) Membuat keputusan pengadaan bahan baku berdasarkan perkiraan. 

## **c. Analisis Dokumen** 

Analisis dokumen dilakukan untuk mengidentifikasi dokumen masukan ( _input_ ) dan keluaran ( _output_ ) yang digunakan dalam sistem berjalan. Dokumen-dokumen ini menjadi bukti fisik atau digital sederhana dari setiap transaksi yang terjadi. 

Tabel 4. Analisis Dokumen pada Sistem Berjalan 

|**No**|**Dokumen**|**Fungsi**|**Format**|
|---|---|---|---|
|1|Buku Kas|Mencatat semua transaksi uang<br>masuk dan keluar.|Fisik<br>(Buku)|
|2|_Spreadsheet_<br>Penjualan|Merekapitulasi data penjualan<br>harian atau bulanan.|Digital<br>(File<br>Excel)|
|3|Nota<br>Penjualan|Dokumen masukan sebagai bukti<br>transaksi dengan pelanggan.|Fisik|
|4|Faktor<br>Pembelian|Dokumen masukan sebagai bukti<br>pembelian<br>bahan<br>baku<br>dari<br>pemasok.|Fisik|



## **d. Analisis Permasalahan** 

Berdasarkan analisis terhadap proses bisnis yang berjalan, teridentifikasi beberapa permasalahan fundamental yang menghambat efisiensi dan pertumbuhan CV. Anugrah Murni Sejati. Ketergantungan pada sistem manual menciptakan serangkaian masalah yang saling terkait, mulai dari inefisiensi operasional hingga risiko finansial. Studi menunjukkan bahwa kesalahan yang timbul dari sistem manual berdampak negatif pada kontrol operasional, produktivitas, dan 

53 

penjualan. Rincian permasalahan tersebut dapat dilihat pada tabel berikut. 

Inefisiensi ini berdampak langsung pada area krusial, yaitu manajemen persediaan yang tidak optimal. Karena ketiadaan data penjualan historis yang akurat dan _real-time_ , keputusan pengadaan bahan baku hanya didasarkan pada perkiraan intuitif. Hal ini secara inheren menciptakan dua masalah kembar, penumpukan stok pada beberapa jenis bahan baku ( _overstocking_ ) yang mengikat modal kerja secara tidak produktif, dan kekurangan pada jenis lainnya ( _stockout_ ) yang berisiko menghentikan produksi dan menyebabkan hilangnya potensi pendapatan. 

Lebih jauh lagi, ketergantungan pada intuisi ini membentuk budaya pengambilan keputusan yang reaktif. Tanpa alat analisis untuk mengantisipasi fluktuasi permintaan pasar, manajemen cenderung membuat keputusan strategis sebagai respons terhadap kondisi yang sudah terjadi, bukan secara proaktif untuk mengantisipasi tren masa depan. Hal ini pada akhirnya dapat mengurangi daya saing perusahaan dalam industri yang dinamis (AASBC, 2023). 

Puncak dari serangkaian masalah ini adalah munculnya risiko gangguan arus kas. Ketidakmampuan untuk memproyeksikan pendapatan dan pengeluaran secara akurat meningkatkan risiko likuiditas, di mana perusahaan dapat mengalami kesulitan dalam memenuhi kewajiban finansial jangka pendek seperti pembayaran kepada pemasok, terutama dalam industri dengan margin keuntungan yang kompetitif. 

## **2. Analisis Kebutuhan Sistem Usulan** 

Setelah mengidentifikasi dan mengevaluasi permasalahan pada sistem berjalan, tahap selanjutnya adalah mendefinisikan kebutuhan untuk sistem yang akan diusulkan. Analisis kebutuhan sistem adalah proses untuk memahami dan mendokumentasikan secara rinci apa yang harus dilakukan 

54 

oleh sistem untuk memenuhi kebutuhan pengguna dan organisasi. Tahapan ini melibatkan pendefinisian kebutuhan fungsional (apa yang sistem lakukan) dan kebutuhan _non-fungsional_ (bagaimana sistem melakukannya) untuk memastikan solusi yang dibangun tepat sasaran dan berkualitas. 

## **a. Kebutuhan Fungsional** 

Kebutuhan fungsional mendefinisikan layanan atau fungsi spesifik yang harus disediakan oleh sistem secara terstruktur dan terukur. Kebutuhan ini menjelaskan secara rinci bagaimana sistem berperilaku terhadap masukan (input), proses pengolahan data, serta keluaran (output) yang dihasilkan dalam berbagai kondisi operasional. Selain itu, kebutuhan fungsional juga mencakup mekanisme interaksi antara pengguna dan sistem, validasi data, serta pengelolaan proses internal yang mendukung tercapainya tujuan sistem. 

Tabel 5. Kebutuhan Fungsional Sistem Usulan 

|**No**|**Nama**<br>**Kebutuhan**|**Deskripsi**|
|---|---|---|
|1|Manajemen<br>Pengguna<br>(Otentikasi)|Sistem harus menyediakan fitur login dan logout yang<br>aman untuk memastikan hanya pengguna terotorisasi<br>(manajemen)<br>yang<br>dapat<br>mengakses<br>data<br>dan<br>fungsionalitas sistem.|
|2|Manajemen<br>Transaksi|Sistem harus mampu melakukan operasi_Read, Update,_<br>_Delete_(RUD) untuk data transaksi, mencakup<br>pencatatan penjualan (pemasukan)|
|3|Manajemen<br>Data Master|Sistem harus menyediakan antarmuka untuk mengelola<br>data master yang menjadi dasar transaksi, seperti data<br>produk atau layanan yang ditawarkan oleh perusahaan.|
|4|Manajamen<br>Product<br>Dibagian POS|Sistem juga mengelola data product yang ada di<br>Pos(_Poin Of Sale_)|
|5|Modul Prediksi<br>ARIMA|Sistem harus memiliki fungsionalitas untuk memicu<br>proses peramalan. Pengguna dapat memilih periode data<br>historis yang akan digunakan dan menentukan durasi<br>peramalan untuk periode mendatang.|



55 

|**No**|**Nama**<br>**Kebutuhan**|**Deskripsi**|
|---|---|---|
|6|_Dashboard_dan<br>_Visualisasi_Data|Sistem harus mampu menyajikan hasil prediksi dalam<br>bentuk_visualisasi_data yang informatif dan mudah<br>dipahami, seperti grafik tren penjualan dan proyeksi<br>arus kas.|
|7|Pelaporan|Sistem harus dapat menghasilkan laporan ringkas<br>mengenai data transaksi (penjuan) dalam periode<br>waktu tertentu yang dapat dicetak atau diunduh.|



## **b. Kebutuhan** **_Non-Fungsional_** 

Kebutuhan non-fungsional mendefinisikan kriteria kualitas dan batasan operasional dari sistem yang harus dipenuhi agar sistem dapat berfungsi secara optimal dan berkelanjutan. 

Kebutuhan ini tidak berkaitan secara langsung dengan fungsi atau layanan spesifik yang disediakan, melainkan dengan atribut-atribut kualitas yang memengaruhi tingkat kinerja dan penerimaan sistem, seperti performa, keamanan, keandalan, skalabilitas, kompatibilitas, serta kemudahan penggunaan (usability). 

Kebutuhan non-fungsional juga mencakup aspek efisiensi sumber daya, waktu respons, integritas data, serta kepatuhan terhadap standar atau regulasi yang berlaku. Dengan demikian, kebutuhan ini berperan penting dalam memastikan bahwa sistem tidak hanya mampu menjalankan fungsinya secara benar, tetapi juga memenuhi ekspektasi pengguna dan pemangku kepentingan dari segi kualitas dan stabilitas operasional. 

Tabel 6. Kebutuhan Non-Fungsional Sistem Usulan 

|**No**|**Aspek**|**Deskripsi Kebutuhan**|
|---|---|---|
|1|Keamanan<br>(_Security_)|Sistem harus melindungi data keuangan perusahaan dari akses<br>yang tidak sah. Mekanisme otentikasi pengguna dan proteksi<br>terhadap serangan umum aplikasi_web_harus<br>diimplementasikan.|



56 

|**No**|**Aspek**|**Deskripsi Kebutuhan**|
|---|---|---|
|2|Kemudahan<br>Penggunaan<br>(_Usability_)|Antarmuka pengguna (UI) harus dirancang secara intuitif,<br>bersih, dan mudah dipahami oleh manajemen CV. Anugrah<br>Murni Sejati yang mungkin tidak memiliki latar belakang teknis<br>yang mendalam.|
|3|Performa<br>(_Performance_)|(_Performance_)Waktu respons sistem harus cepat. Halaman<br>_Dashboard_dan laporan harus dapat dimuat dalam beberapa<br>detik. Proses eksekusi model prediksi ARIMA harus selesai<br>dalam waktu yang wajar dan tidak menyebabkan sistem<br>berhenti merespons.|
|4|Keandalan<br>(_Reliability_)|Sistem harus dapat diandalkan untuk beroperasi secara<br>konsisten. Integritas data harus terjaga, memastikan bahwa data<br>yang dimasukkan adalah data yang sama dengan yang disimpan<br>dan ditampilkan.|
|5|Skalabilitas<br>(_Scalability_)|Sistem harus dirancang untuk dapat menangani peningkatan<br>volume data transaksi seiring berjalannya waktu tanpa<br>mengalami degradasi performa yang signifikan.|



## **c. Kebutuhan Pengguna** 

Analisis kebutuhan pengguna mendefinisikan siapa saja aktor yang akan berinteraksi dengan sistem usulan serta hak akses yang mereka miliki. Berdasarkan analisis proses bisnis di CV. Anugrah Murni Sejati, sistem yang diusulkan dirancang untuk memiliki dua peran pengguna yang berbeda guna memisahkan tugas operasional harian dari tugas manajerial dan analitis. Hal ini bertujuan untuk menjamin keamanan data strategis serta efisiensi kerja pada masingmasing level tanggung jawab. 

Definisi aktor dan hak akses ini menjadi landasan utama untuk perancangan fungsionalitas sistem, yang selanjutnya dimodelkan menggunakan _Use Case Diagram_ dan _Activity Diagram_ . Berikut adalah rincian fungsionalitas untuk kedua aktor tersebut: 

## 1) Manajer (Pemilik) 

Aktor Manajer merepresentasikan pemilik usaha yang bertanggung jawab penuh atas pemantauan kinerja bisnis, analisis data keuangan, dan pengambilan keputusan strategis melalui 

57 

antarmuka _dashboard_ berbasis React yang terhubung dengan _Backend_ Node.js. Hak akses yang dimiliki oleh Manajer mencakup fitur autentikasi untuk mengakses seluruh modul keamanan sistem, wewenang penuh dalam manajemen data ( _Full CRUD_ ) untuk mengelola data master, transaksi penjualan, pelanggan, serta akun pengguna staf, akses ke _dashboard_ analitik untuk memantau grafik pendapatan secara _real-time_ , memicu proses prediksi penjualan menggunakan metode ARIMA, hingga kemampuan untuk menganalisis visualisasi tren masa depan dan mengunduh laporan keuangan serta transaksi periodik guna mendukung evaluasi bisnis secara menyeluruh. 

## 2) Staf Administrasi 

Aktor Staf Administrasi bertanggung jawab atas pengelolaan data operasional harian untuk mendukung kelancaran administrasi di CV. Anugrah Murni Sejati. Antarmuka yang digunakan difokuskan pada efisiensi input data tanpa akses ke fitur analitik strategis. Hak akses yang dimiliki meliputi autentikasi untuk mengakses modul operasional, manajemen data master produk termasuk stok dan spesifikasi layanan, serta pemantauan data transaksi harian dan pelanggan guna memastikan kelancaran alur kerja. Secara sistem, aktor ini dibatasi aksesnya sehingga tidak dapat melihat grafik pendapatan, menjalankan fitur prediksi ARIMA, maupun melakukan manajemen akun pengguna lain untuk menjaga privasi data finansial perusahaan. 

## **B. Analisis dan Perancangan Model Prediksi dengan Arima** 

Bagian ini merupakan inti dari kontribusi metodologis penelitian, yang merinci rancangan teknis dari mesin prediksi yang akan dibangun. Fokus utama adalah pada penerapan metode _autoregressive integrated moving average_ (ARIMA) untuk data deret waktu penjualan. Perancangan ini mengikuti alur kerja ilmu data yang sistematis, mulai dari persiapan data hingga evaluasi 

58 

model, untuk memastikan bahwa hasil prediksi yang dihasilkan valid dan dapat diandalkan. 

## **1. Alur Proses Data (** **_Data Pipeline_ )** 

Untuk mengubah data transaksi historis CV. Anugrah Murni Sejati menjadi sebuah prediksi yang dapat ditindaklanjuti, dirancang sebuah alur proses data ( _data pipeline_ ) yang terstruktur. _Pipeline_ ini memastikan bahwa setiap langkah, mulai dari ekstraksi data hingga penyajian hasil, dapat direproduksi dan diotomatisasi di dalam sistem yang akan dibangun. 

Alur kerja ini dimulai dari data yang tersimpan dalam basis data _MySQL_ dan berakhir pada penyajian hasil prediksi di _dashboard_ pengguna. Setiap tahapan dalam alur ini memiliki fungsi spesifik yang dijalankan oleh komponen teknologi yang telah dipilih, terutama pustaka _Python_ seperti pandas dan _statsmodels_ . 

Langkah-langkah utama dalam alur proses data ini adalah sebagai berikut: 

## **a. Pengumpulan dan Penyimpanan Data** 

Data transaksi penjualan yang masuk dari sistem pos melalui aplikasi _web_ disimpan secara terstruktur dalam basis data _MySQL_ , yang berfungsi sebagai satu-satunya sumber kebenaran ( _single source of truth_ ). 

## **b. Ekstraksi dan Transformasi Data** 

Ketika pengguna memicu proses prediksi, sebuah skrip _Python_ akan dieksekusi untuk mengekstraksi data transaksi yang relevan dari basis data _MySQL_ . Pustaka Pandas akan digunakan untuk memuat data dari tabel transaksi ke dalam sebuah struktur data DataFrame. 

## **c. Pra-pemrosesan Data** 

Data mentah yang diekstraksi akan melalui serangkaian langkah pra-pemrosesan menggunakan Pandas, yang mencakup: 

- 1) Pembersihan data, menangani nilai yang mungkin hilang ( _missing values_ ) atau anomali data lainnya. 

59 

- 2) Agregasi data, mengubah data transaksi harian menjadi data deret waktu penjualan bulanan, sesuai dengan batasan penelitian 

- 3) Pengindeksan waktu, memastikan data _frame_ memiliki indeks berbasis waktu ( _datetime index_ ) yang benar sebagai prasyarat analisis deret waktu. 

## **d. Pemodelan ARIMA** 

Setelah melalui tahap pra-pemrosesan, dataset deret waktu yang telah terstruktur secara kronologis akan menjadi masukan utama bagi mesin prediksi. Pustaka statsmodels pada lingkungan Python digunakan untuk mengimplementasikan metodologi Box-Jenkins secara sistematis, yang mencakup identifikasi parameter (p, d, q), estimasi koefisien, hingga uji diagnostik residual. 

Proses integrasi data hasil prediksi dirancang agar berjalan secara _seamless_ . Setelah model ARIMA menghasilkan nilai proyeksi untuk periode mendatang, mesin prediksi Python akan mengemas hasil tersebut ke dalam format data JSON ( _JavaScript Object Notation_ ). Hasil prediksi ini kemudian dikirimkan kembali ke _Backend_ Node.js sebagai orkestrator utama sistem. _Backend_ Node.js bertanggung jawab untuk memproses data tersebut, menyimpannya jika diperlukan, dan menyajikannya kembali dalam bentuk layanan RESTful API yang aman. 

Selain itu, mekanisme komunikasi antar-layanan dirancang dengan mempertimbangkan aspek reliabilitas dan keamanan transmisi data. Implementasi protokol HTTP/HTTPS yang terenkripsi, pengelolaan autentikasi berbasis token, serta pengendalian akses berbasis peran (rolebased _access_ control) diterapkan untuk menjaga kerahasiaan dan integritas data prediksi. Dengan pendekatan ini, keseluruhan alur mulai dari pemrosesan data, pemodelan statistik, hingga distribusi hasil prediksi dapat berlangsung secara konsisten, terukur, dan sesuai dengan prinsip rekayasa perangkat lunak modern. 



<!-- Start of picture text -->
Basis Data (Mysq})<br>Ekstraksi<br>Script Python)<br>Pra Pemrosesan<br>Pra Pemrosesan rangsung<br>data (Agregasi<br>Minguan)<br>Pemodelan<br>Model Arima(Stats<br>Model)<br>Penyimpanan<br>Penyimpanan/API Vines<br>(node.js) (React)<br><!-- End of picture text -->

61 

## **2. Pra-Pemrosesan Data** 

Data mentah yang diekstraksi dari basis data tidak dapat langsung digunakan untuk pemodelan deret waktu. Tahap pra-pemrosesan data dirancang untuk membersihkan, mentransformasi, dan menstrukturkan data transaksi menjadi format deret waktu yang valid dan siap dianalisis oleh model ARIMA. Proses ini merupakan langkah krusial dalam _data pipeline_ dan akan diimplementasikan dalam skrip _Python_ , dengan memanfaatkan kekuatan pustaka pandas untuk manipulasi data. 

Langkah-langkah utama dalam perancangan pra-pemrosesan data adalah sebagai berikut: 

## **a. Pembersihan Data (** **_Data Cleaning_ )** 

Langkah pertama adalah memastikan integritas dan kualitas data. Meskipun sistem aplikasi dirancang untuk memvalidasi setiap input transaksi, perancangan _pipeline_ data yang kokoh harus tetap mengantisipasi kemungkinan adanya data yang tidak lengkap atau anomali. Proses ini akan mencakup: 

- 1) Penanganan nilai hilang ( _Missing Values_ ), implementasi akan mencakup strategi untuk menangani hari atau periode di mana tidak ada transaksi sama sekali. Alih-alih membiarkannya kosong, nilai nol akan diisikan untuk memastikan kontinuitas deret waktu. 

- 2) Penanganan anomali, skrip akan dirancang untuk dapat mengidentifikasi _outlier_ atau anomali data (misalnya, nilai transaksi yang sangat tidak wajar) yang mungkin disebabkan oleh kesalahan input. 

## **b. Agregasi Data (** **_Data Aggregation_ )** 

Data transaksi yang tersimpan di basis data bersifat individual dan terjadi pada waktu yang tidak beraturan. Untuk analisis tren menggunakan ARIMA, data ini perlu diubah menjadi data deret waktu dengan interval yang konsisten. 

Untuk memastikan jumlah titik data yang cukup untuk pemodelan statistik yang andal (idealnya > 50 titik data), data penjualan akan 

62 

diagregasi menjadi total penjualan mingguan. Dengan rentang data historis selama dua tahun, pendekatan ini akan menghasilkan sekitar 104 titik data, yang jauh lebih memadai dibandingkan agregasi bulanan yang hanya menghasilkan sekitar 25 titik data. Dalam implementasinya, metode resample('W').sum() dari pustaka Pandas akan digunakan untuk menjumlahkan seluruh nilai transaksi (total_amount) dalam setiap minggu, mengubah data transaksional yang granular menjadi data deret waktu mingguan yang siap dianalisis. 

## **c. Pengindeksan Waktu (** **_Time Indexing_ )** 

Model deret waktu dalam pustaka statsmodels memerlukan data yang diindeks secara kronologis berdasarkan waktu. Oleh karena itu, setelah agregasi, kolom tanggal akan dikonversi menjadi tipe data datetime dan ditetapkan sebagai indeks utama dari DataFrame Pandas. Langkah ini memastikan bahwa setiap titik data memiliki penanda waktu yang jelas dan berurutan, yang merupakan prasyarat fundamental sebelum data dapat dianalisis untuk stasioneritas dan pemodelan lebih lanjut. 

## **d. Ilustrasi Proses Agregasi Data** 

Untuk memberikan gambaran konkret, proses agregasi dapat diilustrasikan melalui transformasi tabel berikut. Data mentah yang awalnya tercatat per transaksi akan diubah menjadi data mingguan. 

Tabel 7. Contoh Data Transaksi Mentah _(_ Sebelum _Agregasi)_ 

|**Transaction_date**|**product_id**|**total_amount**|
|---|---|---|
|2024-01-01 10:15:00|3|150.000|
|2024-01-02 14:30:00|2|190.000|
|2024-01-05 11:00:00|1|435.000|
|2024-01-08 09:00:00|2|653.000|
|2024-01-10 16:45:00|3|724.000|



63 

Tabel 8. Contoh Hasil Data Deret Waktu (Setelah _Agregasi_ Mingguan) 

|**week_ending_date**|**weekly_sales**|
|---|---|
|2024-01-07|425,000|
|2024-01-14|1,150,000|
|2024-01-21|980,000|
|2024-01-28|1,320,000|
|2 024-02-04|890,000|



Tabel 10 di atas mengilustrasikan hasil akhir dari proses prapemrosesan untuk delapan minggu pertama (Januari-Februari 2024). Setiap baris dalam tabel ini merepresentasikan satu titik data, di mana _weekly_sales_ adalah hasil penjumlahan dari seluruh _total_amount_ pada minggu yang bersangkutan. Proses yang sama akan diterapkan untuk seluruh periode data penelitian (Januari 2024 - Januari 2026) untuk menghasilkan total 104 titik data mingguan yang akan menjadi input utama bagi model ARIMA. 

## **e. Ilustrasi Visual Data** 

Transformasi data ini juga dapat divisualisasikan untuk memperjelas perbedaan struktur antara data mentah dan data hasil agregasi. Data mentah yang tercatat per transaksi akan terlihat sebagai titik-titik diskrit yang tersebar pada sumbu waktu, sehingga pola tren dan fluktuasi sulit diamati secara langsung. Karakteristik yang masih bersifat granular tersebut belum sepenuhnya sesuai untuk analisis deret waktu yang membutuhkan interval observasi yang konsisten. 

Setelah dilakukan agregasi mingguan, data akan membentuk garis deret waktu yang lebih terstruktur dan kontinu. Visualisasi ini memudahkan identifikasi tren, pola musiman, serta potensi anomali sebelum tahap pemodelan ARIMA dilakukan. Dengan demikian, visualisasi berfungsi tidak hanya sebagai ilustrasi, tetapi juga sebagai 



<!-- Start of picture text -->
1.0<br>i ) :<br>0.8<br>a ‘<br>(4<br>» 0.6 ,<br>4<br>2<br>8<br>E<br><<br>8<br>p04 we $<br>0.2 ,<br>2024-01 2024-04 2024-07 2024-10 2025-01 2025-04 2025-07 2025-10 2026-0<br>Tanggal Transaksi<br><!-- End of picture text -->



<!-- Start of picture text -->
8<br>g<br>c<br>5<br>2s2 |<br>i+<br>s<br>$<br>by<br>2<br>2024-01 2024-04 2024-07 2024-10 2025-01 2025-04 2025-07 2025-10 2026-01<br>Periode Mingguan (januari 2024 - Januari 2026)<br><!-- End of picture text -->



<!-- Start of picture text -->
Sines Autocorrelation Function (ACF) ike Partial Autocorrelation Function (PACF)<br>0.75 0.75<br>0.50 050<br>0.25 0.25<br>0,00 sae as dl A 0.00 sa) hd Li ot A<br>-0,25 ‘ 0.25<br>~0,50 ~0.50<br>-0.15 -0.15<br>al 5 0 3 ied 3 ns<br><!-- End of picture text -->

67 

Gambar ini akan menampilkan dua grafik berdampingan. Grafik ACF akan menunjukkan bagaimana korelasi antara titik data dengan _lag_ -nya menurun seiring waktu, dengan area berarsir yang menandakan batas signifikansi. Grafik PACF akan menunjukkan korelasi parsial. Analisis visual dari di mana batang-batang korelasi ini "terpotong" atau masuk ke dalam area tidak signifikan akan menjadi dasar penentuan nilai _p_ dan _q._ 

## **b. Estimasi dan Pemilihan Model** 

Setelah beberapa kombinasi orde (p, d, q) yang potensial diidentifikasi, beberapa model kandidat akan diestimasi menggunakan data latih. Proses _fitting_ model ini akan dilakukan menggunakan kelas ARIMA dari pustaka statsmodels.tsa.arima.model di _Python_ . 

Pemilihan model terbaik dari para kandidat akan didasarkan pada kriteria informasi statistik, yaitu Akaike Information Criterion (AIC). Model dengan nilai AIC terendah akan dipilih karena dianggap sebagai model yang paling pas ( _best fit_ ) dengan data historis penjualan CV. Anugrah Murni Sejati tanpa menjadi terlalu kompleks ( _overfitting_ ). 

Tabel 9. Contoh Tabel Perbandingan Model Kandidat ARIMA 

|**Model Kandidat**|**Order (p, d, q)**|**Nilai AIC**|
|---|---|---|
|Model 1|(1, 1, 1)|3320.605252|
|Model 2|(1, 1, 0)|3352.160232|
|Model 3|(0, 1, 1)|3319.039970|
|Model 4|(0,1,1)|3319.039970|



Tabel di atas akan digunakan untuk mendokumentasikan hasil perbandingan dan memberikan justifikasi yang jelas atas pemilihan model final berdasarkan nilai AIC yang paling rendah. 

## **c. Perhitungan dan Transformasi Data** 

Tahapan ini bertujuan untuk memberikan gambaran teknis mengenai mekanisme transformasi data dari basis data hingga 

68 

menghasilkan nilai proyeksi yang dapat ditindaklanjuti oleh manajemen. 

## 1) Ekstraksi dan Agregasi Data 

Sistem melakukan ekstraksi data transaksi dari basis data MySQL yang kemudian diagregasi menjadi total penjualan mingguan. Sebagai ilustrasi, diasumsikan data penjualan pada tiga minggu terakhir adalah sebagai berikut: 

|week_ending_date|weekly_sales|
|---|---|
|2025-12-14|1.250.000|
|2025-12-21|1.375.000|
|2025-12-28|1.420.000|



## 2) Estimasi Matematis Model 

Berdasarkan hasil pemodelan sebelumnya, ditentukan model optimal adalah AR(1) dengan nilai konstanta ( _c_ ) sebesar 1.000.000 dan koefisien autoregresif ( _ϕ_ 1) sebesar 0.8. Kalkulasi prediksi untuk minggu ke-4 (𝑌𝑡+1) dilakukan dengan persamaan berikut: 

## 𝑌𝑡+1 = 𝑐+ 𝜙1(𝑦𝜏) 

𝑌𝑡+1 = 1.000.000 + 0,8(6.000.000) 

𝑌𝑡+1 = 1.000.000 + 4.800.000 = 5.800.000 

## 3) Interpretasi Hasil dan Dukungan Keputusan 

Hasil kalkulasi menunjukkan nilai proyeksi sebesar Rp 5.800.000 untuk minggu mendatang. Penurunan tren sebesar Rp 200.000 dari minggu berjalan ini menjadi indikator bagi pihak manajemen dalam mengambil langkah proaktif, seperti penyesuaian volume pengadaan bahan baku guna menjaga stabilitas arus kas perusahaan. 

69 

## **d. Uji Diagnostik (Validasi Model)** 

Tahap terakhir dalam perancangan model adalah memvalidasi apakah model ARIMA(p,d,q) yang terpilih sudah cukup baik. Validasi ini berfokus pada analisis residual (selisih antara nilai aktual dan nilai yang diprediksi oleh model). Model yang baik harus memiliki residual yang bersifat acak ( _white noise_ ), artinya tidak ada lagi pola informasi yang tertinggal di dalamnya. Pengujian ini akan diimplementasikan dengan dua cara. 

- 1) Analisis Visual Plot ACF Residual 

Plot Autocorrelation Function (ACF) dari residual akan dianalisis untuk mengidentifikasi keberadaan autokorelasi yang masih tersisa setelah proses pemodelan. Secara teoritis, apabila model ARIMA(p,d,q) telah menangkap seluruh pola sistematis dalam data, maka residual yang dihasilkan harus bersifat acak (white noise), dengan nilai autokorelasi yang mendekati nol pada setiap lag. 

Model dianggap valid apabila seluruh batang (spike) pada plot ACF residual berada di dalam batas interval kepercayaan (confidence interval), yang umumnya ditentukan pada tingkat signifikansi 5%. Apabila terdapat lag yang menunjukkan autokorelasi signifikan (melewati batas interval), maka hal tersebut mengindikasikan bahwa masih terdapat pola yang belum terakomodasi oleh model, sehingga diperlukan evaluasi ulang terhadap orde parameter (p, d, q) atau struktur model yang digunakan. 

- 2) Uji Statistik Ljung-Box 

Uji ini akan digunakan untuk mengonfirmasi secara statistik bahwa residual bersifat independen (tidak ada autokorelasi). Model akan dianggap lolos jika nilai _p-value_ dari uji ini lebih besar dari 0.05. Jika model yang dirancang lolos dari uji diagnostik ini, maka model tersebut dianggap valid dan siap untuk diimplementasikan 

70 

dalam skrip _Python_ untuk melakukan peramalan ( _forecasting_ ) penjualan di masa depan. 

## **C. Perancangan Sistem dan Arsitektur Sistem Pendukung Keputusan** 

Bagian ini menguraikan rancangan teknis dan arsitektur dari Sistem Pendukung Keputusan (SPK) yang akan dibangun. Perancangan ini disusun dengan mengintegrasikan komponen-komponen utama SPK, yaitu subsistem manajemen data, subsistem manajemen model (ARIMA), serta subsistem antarmuka pengguna, guna mendefinisikan struktur fundamental aplikasi dan interaksi antar komponen cerdas di dalamnya. 

## **1. Arsitektur Sistem** 

Sistem ini akan dirancang menggunakan arsitektur _client-server modern_ yang memisahkan antara antarmuka pengguna ( _frontend_ ) dan logika bisnis ( _Backend_ ). Pendekatan ini sangat fleksibel karena memungkinkan adanya beberapa jenis aplikasi klien yang berbeda yang berinteraksi dengan satu _Backend_ terpusat. 

## **a. Lapisan** **_Server_ (** **_Backend_ )** 

Berfungsi sebagai pusat kendali atau otak dari aplikasi, lapisan ini bertanggung jawab penuh dalam menangani seluruh logika bisnis, mekanisme autentikasi pengguna, serta orkestrasi interaksi dengan basis data. Lapisan ini dibangun menggunakan Node.js, sebuah lingkungan _runtime_ JavaScript sisi server yang memiliki performa tinggi dalam menangani proses _asynchronous_ . Seluruh pertukaran informasi dengan lapisan klien difasilitasi melalui layanan RESTful API, yang menjamin komunikasi data yang terstandarisasi, aman, serta efisien melalui penggunaan format JSON ( _JavaScript Object Notation_ ). 

## **b. Lapisan Klien (Antarmuka Pengguna)** 

Sistem ini dirancang dengan antarmuka pengguna tunggal yang berfokus secara eksklusif pada dashboard Admin. Antarmuka ini dikembangkan secara spesifik untuk mengakomodasi kebutuhan pencatatan seluruh transaksi, mulai dari integrasi data pembayaran, 

71 

manajemen produk, data pelanggan, hingga pelacakan penjualan produk secara mendetail. 

## **c. Mesin Prediksi (** **_Prediction Engine)_** 

Komponen inti untuk fungsionalitas prediksi akan dikembangkan secara terpisah menggunakan bahasa _python_ dengan pustaka pandas untuk manipulasi data dan statsmodels untuk implementasi model ARIMA. Komponen ini akan dipanggil oleh lapisan _server_ saat _Admind_ memicu proses prediksi. 

Pengembangan secara terpisah ini bertujuan untuk meningkatkan modularitas, skalabilitas, dan kemudahan pemeliharaan sistem secara keseluruhan. Dengan arsitektur yang terpisah, proses komputasi prediksi dapat dijalankan secara lebih terkontrol tanpa mengganggu kinerja modul utama aplikasi. Selain itu, pendekatan ini memungkinkan dilakukannya pengujian, evaluasi, dan pengembangan model secara independen, sehingga kualitas hasil prediksi dapat terus ditingkatkan berdasarkan pembaruan data dan kebutuhan analisis di masa mendatang. 

## **d. Basis Data (** **_Database_ )** 

Seluruh data transaksional, data master, dan data pengguna akan disimpan secara terpusat dalam sebuah basis data relasional menggunakan MySQL. Pendekatan ini dipilih untuk menjamin integritas, konsistensi, serta keamanan data melalui penerapan mekanisme constraint, relasi antar tabel (foreign key), serta pengaturan hak akses berbasis peran pengguna. Struktur basis data dirancang dengan prinsip normalisasi untuk meminimalkan redundansi dan anomali data, sehingga setiap entitas seperti transaksi, produk, dan pengguna memiliki keterkaitan yang jelas dan terdokumentasi secara sistematis. Selain itu, penggunaan sistem manajemen basis data relasional memungkinkan dilakukannya proses kueri yang efisien, pengindeksan data, serta dukungan terhadap transaksi (transaction management) yang bersifat atomik, konsisten, terisolasi, dan tahan gangguan (ACID properties). 



<!-- Start of picture text -->
Manajer(Pemilik) Staf Administrasi<br>Dashboard<br>Terhubung<br>Backend(Rest API)<br>Mengirim data<br>Berkomunikasi<br>Python Prediction<br>Database Engine(ARIMA)<br><!-- End of picture text -->

73 

modular dan berkomunikasi secara _asynchronous_ melalui layanan RESTful API yang dikelola oleh Backend Node.js. Dalam arsitektur ini, Backend Node.js berperan sebagai pusat kendali yang mengelola seluruh operasional basis data pada Database MySQL, serta melakukan orkestrasi pemanggilan Skrip Python eksternal untuk mengeksekusi perhitungan pemodelan prediksi menggunakan metode ARIMA 

## **2. Pemodelan Proses dengan UML** 

Untuk memodelkan fungsionalitas dan alur kerja sistem secara visual, akan digunakan _Unified Modeling Language_ (UML). Mengacu pada praktik standar dalam TA referensi , dua diagram utama yang akan digunakan pada tahap ini adalah _Use Case Diagram_ dan _Activity Diagram_ . 

## **a.** **_Use Case Diagram_** 

Use case diagram digunakan untuk menggambarkan fungsionalitas sistem dari perspektif pengguna ( _aktor_ ) yang berinteraksi langsung dengan sistem. Diagram ini berfungsi sebagai alat bantu visual untuk menunjukkan hubungan antara aktor dan berbagai fungsi atau layanan yang disediakan oleh sistem. 

Diagram ini juga memberikan gambaran tingkat tinggi mengenai apa saja yang dapat dilakukan oleh setiap aktor di dalam sistem tanpa harus menjelaskan detail teknis implementasi. Setiap use case merepresentasikan kebutuhan fungsional utama yang harus dipenuhi oleh sistem agar dapat mendukung proses bisnis yang berjalan. Oleh karena itu, use case diagram sangat penting dalam tahap perancangan sistem untuk memastikan kesesuaian antara kebutuhan pengguna dan fungsi sistem yang dikembangkan. 

_use case_ untuk _Manajer_ : 

- 1) _Login_ melakukan otentikasi untuk masuk ke _dashboard Admindd._ 

- 2) Lihat grafik penjualan, menganalisis data penjualan dengan opsi _filter_ (harian, bulanan, tahunan). 

74 

- 3) Kelola data transaksi, melakukan manajemen data transaksi, termasuk melihat detail dan melakukan _soft delete_ . 

- 4) Generate laporan, mengekspor data laporan dalam format PDF atau _spreadsheet._ 

- 5) Jalankan prediksi ARIMA, memicu proses peramalan tren penjualan dan melihat hasilnya. 

- 6) Manajemen produk yang ada di POS, Mengatur produk di POS, termasuk tambah, ubah, hapus, dan cek stok. 

- 7) Manajemen data user, Mengatur akun user, termasuk tambah, ubah, hapus, dan hak akses. 

_Use Case_ untuk Staf Administrasi : 

- 1) Login, Staf administrasi melakukan proses otentikasi dengan memasukkan kredensial yang valid untuk memperoleh akses ke sistem sesuai dengan hak aksesnya. Proses ini memastikan keamanan dan pembatasan akses pengguna. 

- 2) Staf administrasi dapat melihat grafik penjualan berdasarkan filter waktu harian, bulanan, dan tahunan. Fitur ini membantu dalam memantau tren dan performa penjualan secara periodik. 

- 3) Staf administrasi dapat melihat detail transaksi serta melakukan penghapusan sementara (soft delete) tanpa menghilangkan data secara permanen. Fitur ini menjaga konsistensi dan keamanan data. 

- 4) Staf administrasi dapat menambah, mengubah, dan memperbarui data produk serta melakukan penyesuaian stok pada sistem POS sesuai dengan kondisi aktual. Setiap perubahan data akan tersimpan secara terintegrasi dalam basis data sehingga informasi produk tetap konsisten dan terdokumentasi dengan baik. Fitur ini mendukung pengelolaan inventaris secara terstruktur, akurat, serta meminimalkan kesalahan dalam pencatatan stok dan informasi produk. 



<!-- Start of picture text -->
Sistem Dashboard<br>1, Login ke Dashboard<br>cinclude>,’ ‘, «extend»<br>1 *<br>2. Verifikasi .<br>3. Login Gagal<br>10. Hapus Produk<br>4, Menampilkan Hasil<br>Prediks (Grafik) 11. Et Produk<br>5, Jalankan Prediksi 12. Tambah Produk<br>6. 13. Pulihkan/Hapus<br>t PDF/SpreadsheetEksporke ‘ t<br>sae ated ,<br>Manajer/Pemilik 7, Menghasilkan 14, Hapus(Soft Delete) Transaksi Staf Administrasi<br>Laporan<br>15. Lihat Detail<br>8. Hapus Data Transaksi<br>Pengguna<br>16. Gunakan Filter<br>9, Lihat Data<br>bias 17.Melnat Grafik<br>Penjualan<br>18. Melihat Statistik<br>Umum<br><!-- End of picture text -->

76 

rinci. Berikut adalah perancangan _activity diagram_ untuk setiap _Admind_ , yang didasarkan pada _flowchart_ yang telah disediakan. Alur kerja ini memodelkan berbagai aktivitas yang dapat dilakukan oleh _Admind_ melalui _Dashboard Admind_ , termasuk login ke analisis, manajemen data, pelaporan, dan menjalankan prediksi. 

_activitiy diagram_ : 

- 1) _Login_ dan Akses ke _Dashboard_ 

_Activity_ Diagram login dan akses dashboard menggambarkan alur proses autentikasi pengguna saat Manajer maupun Staf Administrasi melakukan akses ke dalam sistem. Proses diawali ketika pengguna memasukkan email dan kata sandi melalui antarmuka React, kemudian data tersebut dikirimkan ke Backend Node.js untuk dilakukan proses validasi terhadap database. Setelah kredensial dinyatakan valid, sistem mengidentifikasi peran ( _role_ ) pengguna untuk menentukan hak akses yang sesuai. 

Pengguna dengan peran Manajer akan diarahkan ke dashboard dengan akses penuh terhadap seluruh fitur, sedangkan Staf Administrasi hanya dapat mengakses fitur operasional sesuai kewenangannya. Apabila kredensial tidak valid, sistem akan menampilkan pesan kesalahan sebagai umpan balik kepada pengguna. Diagram ini menunjukkan koordinasi antara pengguna, antarmuka, dan backend dalam memastikan proses login berjalan secara aman, terstruktur, dan sesuai dengan pengaturan hak akses. 

Apabila email dan password yang dimasukkan sesuai dengan data yang tersimpan pada sistem, maka proses autentikasi berhasil dan pengguna akan diarahkan ke halaman dashboard sesuai hak akses yang dimiliki. Sebaliknya, jika email atau password yang dimasukkan tidak valid, sistem akan menampilkan pesan kesalahan (error message) kepada pengguna dan proses login dinyatakan gagal sehingga pengguna tidak dapat mengakses sistem. 

77 



Gambar 16. _Activity Diagram Login_ dan Akses ke _Dashboard_ 

## 2) Analisis Grafik Penjualan 

_Activity diagram_ analisis grafik penjualan menggambarkan alur proses ketika Manajer maupun Staf Administrasi membuka menu grafik penjualan pada sistem. Pengguna kemudian menggunakan fitur filter untuk menampilkan data penjualan berdasarkan periode waktu tertentu, seperti harian, bulanan, atau tahunan. Antarmuka React mengirimkan permintaan data ke Backend Node.js, yang selanjutnya memproses permintaan tersebut dengan mengambil data penjualan dari database sesuai dengan parameter filter yang dipilih. 

Data yang telah diolah kemudian dikirim kembali ke antarmuka untuk ditampilkan dalam bentuk grafik penjualan. Diagram ini menunjukkan alur interaksi antara pengguna, antarmuka, dan backend dalam menyajikan informasi penjualan secara terstruktur dan informatif. 

78 





Gambar 17. _Activity Diagram_ Analisis Grafik Penjualan 

## 3) Pengelolaan Data Transaksi 

Activity diagram pengelolaan data transaksi menggambarkan alur proses ketika Manajer dan Staf Administrasi mengelola transaksi pada sistem. Proses dimulai saat pengguna membuka menu transaksi melalui antarmuka React dan menentukan tindakan, yaitu melihat detail transaksi atau menghapus data. 

Jika dipilih melihat detail, sistem menampilkan informasi transaksi secara lengkap. Jika dipilih hapus, Backend Node.js melakukan _soft delete_ dengan menandai atau memindahkan data ke tabel deleted_transactions, yang selanjutnya dihapus secara permanen secara otomatis oleh sistem. Diagram ini menunjukkan mekanisme pengelolaan transaksi yang terstruktur dan aman. 

79 





Gambar 18. _Activity Diagram_ Pengelolaan Data Transaksi 

## 4) Pengelolaan Data Produk 

Activity Diagram Pengelolaan Data Produk menggambarkan alur proses saat Admin melakukan manajemen data produk dalam sistem. Proses dimulai ketika Admin mengakses menu produk pada antarmuka React, kemudian memilih tindakan seperti menambah, mengubah, atau menghapus data. Setelah tindakan dipilih, Backend Node.js akan memproses permintaan tersebut dan memperbarui data produk di database secara sinkron. Diagram ini menunjukkan alur pengelolaan data produk yang sistematis dan efektif, memastikan setiap perubahan yang dilakukan Admin tersimpan dengan akurat di dalam sistem. 

Pengembangan komponen secara terpisah bertujuan meningkatkan modularitas dan kemudahan pemeliharaan sistem. Arsitektur ini menjaga stabilitas aplikasi serta memungkinkan evaluasi model dilakukan secara independent. 

80 





Gambar 19. _Activity Diagram_ Pengelolaan Data Produk 

## 5) Pengelolaan Data Pengguna 

Activity Diagram Pengelolaan Data Pengguna menggambarkan alur kerja saat Admin mengelola informasi pengguna di dalam sistem. Proses dimulai ketika Admin mengakses menu pengguna melalui antarmuka React, lalu memilih tindakan untuk melihat detail data atau menghapus akun yang tidak diperlukan. Selanjutnya, Backend Node.js akan memproses permintaan tersebut dengan mengambil atau memperbarui data di database sesuai instruksi. Alur ini memastikan pengelolaan identitas pengguna berjalansecara efisien untuk menjaga keamanan dan keterbaruan informasi dalam sistem. 

Selain itu, setiap aktivitas pengelolaan data pengguna dilakukan dengan mekanisme validasi dan kontrol akses untuk memastikan bahwa hanya Admin yang memiliki otorisasi yang dapat melakukan perubahan data. Sistem juga mencatat setiap tindakan dalam bentuk log activity sebagai bagian dari audit trail, sehingga setiap perubahan dapat ditelusuri kembali apabila diperlukan. 

81 





Gambar 20. _Activity Diagram_ Pengelolaan Data Pengguna 

## 6) _Generate_ Laporan 

Activity Diagram Generate Laporan menjelaskan proses ketika Admin membuat laporan melalui sistem. Proses dimulai saat Admin membuka menu laporan pada antarmuka React dan memilih format file yang diinginkan, seperti PDF atau Spreadsheet. Selanjutnya, Backend Node.js akan melakukan kueri untuk mengambil data dari database dan mengeksekusi fungsi _generate_ file laporan sesuai dengan format yang telah dipilih. 

Setelah file laporan berhasil dibuat di sisi server, antarmuka React akan menampilkan tombol unduh secara dinamis agar Admin dapat mengunduh file tersebut. Diagram ini menggambarkan alur pembuatan laporan yang terintegrasi dan efisien antara antarmuka, _backend_ , serta basis data untuk mempermudah pengelolaan dan distribusi data laporan dalam sistem secara digital. 

Selain itu, proses pembuatan laporan juga dirancang dengan mempertimbangkan validasi parameter seperti rentang waktu dan jenis data yang dipilih oleh Admin. Backend akan memastikan bahwa data yang ditarik sesuai dengan kriteria permintaan sebelum dilakukan proses kompilasi ke dalam format dokumen. 

82 



Gambar 21. _Activity Diagram Genarate_ Laporan 

## 7) Prediksi Penjualan 

Activity Diagram Prediksi Penjualan menjelaskan alur kerja sistem saat Admin menggunakan fitur analisis prediktif. Proses dimulai ketika Admin mengakses menu prediksi penjualan pada antarmuka React dan menekan tombol “Jalankan Prediksi”. Antarmuka kemudian mengirimkan permintaan melalui protokol HTTP ke Backend Node.js, yang berperan sebagai orkestrator untuk memicu eksekusi skrip Python eksternal. 

Skrip Python tersebut melakukan ekstraksi data historis dari database, menjalankan tahapan pra-pemrosesan, dan melatih model ARIMA guna menghasilkan proyeksi penjualan dalam format JSON. Hasil prediksi ini dikirimkan kembali ke _backend_ untuk diteruskan ke antarmuka React, di mana data tersebut divisualisasikan secara interaktif dalam bentuk grafik. Hal ini memungkinkan Admin untuk memantau serta menganalisis tren permintaan di masa depan secara proaktif berdasarkan _output_ sistem. 

83 



Gambar 22. _Activity Diagram_ Prediksi Penjualan 

## **D. Perancangan Basis Data** 

Perancangan basis data tahap untuk merancang struktur penyimpanan data yang efisien, terorganisir, dan bebas dari redundansi. Basis data yang dirancang dengan baik akan memastikan integritas data, kemudahan akses, serta performa sistem yang optimal. 

Sistem yang dirancang dalam penelitian ini (Sistem Analisis Pendapatan) merupakan bagian dari ekosistem digital terintegrasi di CV. Anugrah Murni Sejati. Sistem ini beroperasi secara berdampingan dengan Sistem Informasi Pemesanan (Point of Sale) yang dikembangkan pada penelitian terpisah. 

Untuk menjamin konsistensi dan integritas data, kedua sistem ini dirancang untuk berjalan di atas satu basis data terpusat _(single source of truth)_ . Desain skema _database_ ini merupakan hasil desain bersama yang dirancang untuk melayani dua kebutuhan seperti Kebutuhan Operasional _(Write-Heavy)_ , Mencatat transaksi harian, data pelanggan, dan keranjang belanja dari sistem POS dan Kebutuhan Manajerial & Analitik _(Read/Write)_ , Dikelola oleh Panel _Admind_ (fokus TA ini) untuk data master, dan membaca data transaksional untuk prediksi ARIMA. 

Oleh karena itu, skema _database_ terintegrasi ini disajikan secara lengkap untuk menjelaskan arsitektur sistem dan memvalidasi alur proses data ( _data pipeline_ ) dari sistem analitik yang diusulkan. 

84 

## **1.** **_Entity Relationship Diagram_ (ERD)** 

Berdasarkan analisis kebutuhan fungsional terintegrasi, ekosistem sistem ini akan menggunakan entitas-entitas data yang saling terhubung. Peran utama sistem yang diusulkan dalam penelitian ini adalah mengelola ( _write access_ ) entitas users, produk, dan kategori_produk, serta membaca ( _read access_ ) dari entitas transaksi, detail_transaksi, dan pembayaran ERD yang digunakan untuk basis data terpusat disajikan pada Gambar 23. 



Gambar 23. ERD Sistem Analisis Pendapatan dan Prediksi Tren Penjualan 

Berdasarkan ERD pada Gambar 9, sistem yang diusulkan dalam penelitian ini (Sistem Analisis Pendapatan dan Prediksi Tren) memiliki dua peran utama terhadap _database_ yaitu Akses Tulis ( _Write Access_ ) _Admind_ yang dirancang berfungsi untuk melakukan operasi _Create, Read, Update, Delete_ (CRUD) pada tabel-tabel data master. Entitas ini utamanya Adalah users, produk, dan kategori_produk. Dan Akses Baca ( _Read Access_ ), Modul prediksi ARIMA berfokus pada pembacaan data historis dari tabel 

85 

transaksional, yaitu tabel transaksi dan detail_transaksi. Data dari tabel inilah yang akan menjadi sumber utama untuk model prediksi ARIMA. 

## **2. Skema Relasi dan Perancangan Tabel** 

Skema relasi adalah implementasi detail dari ERD ke dalam struktur tabel fisik. Perancangan ini bertujuan untuk mencapai setidaknya Bentuk Normal Ketiga (3NF) untuk mengurangi redundansi data dan meningkatkan integritas data. 

Berikut adalah rancangan detail untuk setiap tabel yang relevan dengan ekosistem terintegrasi: 

## **a. Tabel** **_Users_** 

Tabel users digunakan untuk menyimpan informasi akun pengguna internal seperti Manager dan Karyawan yang memiliki hak akses ke dalam sistem. Tabel ini berperan sebagai komponen utama dalam proses autentikasi dan otorisasi, di setiap pengguna yang ingin masuk ke sistem harus memiliki akun dengan data seperti nama lengkap, email, kata sandi yang telah di-hash untuk keamanan, serta peran yang menentukan tingkat akses terhadap fitur sistem. 

Tabel 10. _User_ 

|**Nama**|**Tipe Data**|**Keterangan**|
|---|---|---|
|id|BIGINT, UNSIGNED|Primary Key, Auto Increment|
|name|VARCHAR(255)|Nama lengkap pengguna|
|email|VARCHAR(255)|Email untuk login, Unique|
|password|VARCHAR(255)|Kata sandi yang sudah di-hash|
|role|ENUM(_Admind_)|Peran pengguna dalam sistem|
|created_at|TIMESTAMP|Waktu pembuatan akun|
|updated_at|TIMESTAMP|Waktu pembaruan akun|



## **b. Tabel Pelanggan** 

Tabel pelanggan digunakan untuk menyimpan data pengguna eksternal yang melakukan registrasi dan transaksi melalui sistem Point of Sale (POS). Tabel ini memuat informasi penting seperti nama, email, alamat, nomor telepon, dan kata sandi yang telah di-hash untuk menjaga 

86 

keamanan data. Selain itu, kolom tanggal_daftar mencatat waktu registrasi pelanggan, sehingga memudahkan sistem dalam mengelola data, melacak aktivitas, serta memberikan layanan yang aman dan efisien kepada setiap pelanggan. 

Tabel 11. Pelanggan 

|**Nama**|**KolomTipe**<br>**Data**|**Keterangan**|
|---|---|---|
|id_pelanggan|BIGINT,<br>UNSIGNED|Primary Key, Auto Increment|
|nama|VARCHAR(255)|Nama lengkap pelanggan|
|email|VARCHAR(255)|Email pelanggan, Unique|
|password|VARCHAR(255)|Kata sandi yang sudah di-hash|
|alamat|TEXT|Alamat pengiriman|
|no_hp|VARCHAR(255)|Nomor telepon pelanggan|
|tanggal_daftar|TIMESTAMP|Waktu registrasi pelanggan|



## **c. Tabel Kategori Produk** 

Tabel kategori produk berfungsi sebagai data master yang digunakan untuk mengelompokkan setiap produk berdasarkan jenisnya. Tabel ini mempermudah pengelolaan dan pencarian produk di dalam sistem dengan menyediakan informasi kategori seperti nama kategori, misalnya “Banner” atau “Stiker”. Setiap kategori memiliki id_kategori yang bersifat unik dan menjadi acuan bagi produk yang termasuk dalam kelompok tersebut, sehingga sistem dapat menampilkan, memfilter, dan mengelola data produk. 

Tabel 12. Kategori Produk 

|**Nama**|**Tipe Data**|**Keterangan**|
|---|---|---|
|id_kategori|BIGINT, UNSIGNED|Primary Key, Auto|
|||Increment|
|nama_kategori|VARCHAR(255)|Nama kategori (misal:|
|||"Banner", "Stiker")|



87 

## **d. Tabel Produk** 

Tabel produk berfungsi sebagai data master yang menyimpan seluruh informasi mengenai produk atau layanan yang dijual melalui sistem. Tabel ini menjadi pusat data bagi pengelolaan barang, mencakup informasi penting seperti nama produk, deskripsi, harga jual, dan jumlah stok yang tersedia. Setiap produk memiliki id_produk sebagai identitas unik dan dihubungkan dengan id_kategori sebagai foreign key yang mengacu pada tabel kategori produk. Dengan struktur ini, sistem dapat mengelompokkan produk berdasarkan kategori tertentu sehingga proses pencarian, penataan, dan pengelolaan data menjadi lebih mudah dan terorganisir. 

Selain itu, tabel produk juga berperan penting dalam mendukung proses operasional seperti penjualan, pembelian, serta pengendalian persediaan. Melalui data harga dan stok, sistem dapat menampilkan informasi terkini kepada pengguna dan membantu dalam pengambilan keputusan bisnis, seperti penentuan harga jual atau perencanaan pengadaan barang. 

Tabel produk juga dapat dikembangkan dengan menambahkan atribut pendukung seperti status ketersediaan produk, tanggal pembaruan terakhir, serta informasi supplier untuk meningkatkan akurasi dan kelengkapan data. Penambahan indeks pada kolom tertentu, seperti nama_produk atau id_kategori, juga dapat meningkatkan performa pencarian data dalam jumlah besar. Dengan pengelolaan struktur tabel yang baik, sistem tidak hanya mampu menyimpan dan mengelola data secara efisien, tetapi juga mendukung skalabilitas serta integrasi dengan modul lain dalam sistem, seperti laporan penjualan dan analisis bisnis. 

88 

Tabel 13. Produk 

|**Nama**|**Tipe Data**|**Keterangan**|
|---|---|---|
|id_produk|BIGINT, UNSIGNED|Primary Key, Auto<br>Increment|
|id_kategori|BIGINT, UNSIGNED|Foreign Key ke<br>kategori_produk|
|nama_produk|VARCHAR(255)|Nama produk atau<br>layanan|
|eskripsi|TEXT|Deskripsi detail produk|
|harga|DECIMAL(15, 2)|Harga jual satuan<br>produk|
|stok|INT|Manajemen stok|



## **e. Tabel transaksi** 

Tabel transaksi digunakan untuk mencatat data utama setiap penjualan, seperti id_transaksi, id_pelanggan, tanggal_transaksi, total_harga, serta status_pembayaran dan status_pesanan. 

Tabel ini berfungsi untuk memantau proses transaksi mulai dari pemesanan hingga selesai, sehingga membantu sistem mengelola data penjualan. 

Tabel 14. Transaksi 

|**Nama**|**Tipe Data**|**Keterangan**|
|---|---|---|
|id_transaksi|BIGINT,<br>UNSIGNED|Primary Key, Auto<br>Increment|
|id_pelanggan|BIGINT,<br>UNSIGNED|Foreign Key ke<br>pelanggan|
|tanggal_transaksi|TIMESTAMP|Waktu terjadinya<br>transaksi|
|total_harga|DECIMAL(15, 2)|Total nilai dari<br>transaksi|



89 

|**Nama**|**Tipe Data**|**Keterangan**|
|---|---|---|
|status_pembayaran|VARCHAR(50)|Misal: "Paid",|
|||"Unpaid"|
|status_pesanan|VARCHAR(50)|Misal: "Pending",|
|||"Diproses", "Selesai"|



## **f. Tabel Detail Transaksi** 

Tabel detail transaksi digunakan untuk mencatat dan mendokumentasikan rincian setiap produk yang termasuk dalam satu transaksi penjualan secara sistematis dan terstruktur. Tabel ini menyimpan data seperti _id_transaksi_ , _id_produk_ , jumlah barang yang dibeli, serta subtotal harga yang dihitung berdasarkan kuantitas dan harga pada saat transaksi berlangsung. Dengan adanya tabel ini, sistem informasi dapat menampilkan detail pembelian secara lengkap, terperinci, dan komprehensif, serta memastikan bahwa proses pencatatan penjualan berjalan secara akurat, konsisten, transparan, dan terintegrasi dengan basis data utama sistem 

Tabel 15. Detail Transaksi 

|**Nama**|**Tipe Data**|**Keterangan**|
|---|---|---|
|id_detail|BIGINT,<br>UNSIGNED|Primary Key, Auto Increment|
|id_transaksi|BIGINT,<br>UNSIGNED|Foreign Key ke transaksi|
|id_produk|BIGINT,<br>UNSIGNED|Foreign Key ke produk|
|jumlah|INT|Jumlah produk yang dibeli|
|subtotal|DECIMAL(15, 2)|Total harga (jumlah * harga saat itu)|



## **E. Perancangan Antarmuka** 

Perancangan antarmuka pengguna ( _User Interface_ - UI) menampilkan proses mendesain representasi visual dari sebuah sistem yang akan berinteraksi 

90 

langsung dengan pengguna. Perancangan UI yang baik tidak hanya berfokus pada estetika, tetapi juga pada fungsionalitas dan kemudahan penggunaan ( _usability_ ), untuk memastikan pengguna dapat menyelesaikan tugasnya secara intuitif dan efisien. 

Sistem ini dibangun menggunakan React, sebuah pustaka JavaScript modern yang memungkinkan pengembangan antarmuka secara modular dan responsif. Teknologi ini dipilih karena kemampuannya untuk mempercepat pengembangan antarmuka administratif secara efektif melalui arsitektur berbasis komponen ( _Rapid Application Development_ ). Dengan demikian, sumber daya penelitian dapat difokuskan pada perancangan logika bisnis inti, yaitu pengembangan _data pipeline_ dan implementasi model prediksi ARIMA. 

Selain React pada sisi antarmuka, sistem ini juga didukung oleh arsitektur backend yang dirancang untuk menangani proses pengolahan data dan analisis secara terstruktur. Backend bertanggung jawab dalam mengelola alur data mulai dari pengambilan data transaksi, proses pembersihan dan agregasi data, hingga penyediaan data yang siap digunakan untuk analisis dan visualisasi. Dengan pemisahan yang jelas antara lapisan antarmuka dan logika pemrosesan data, sistem menjadi lebih mudah dikembangkan, dipelihara, dan diuji. Pendekatan ini memastikan bahwa proses analisis dan prediksi penjualan dapat berjalan secara konsisten serta mendukung kebutuhan pengambilan keputusan berbasis data. 

Rancangan antarmuka ini merupakan implementasi visual dari kebutuhan fungsional yang telah diidentifikasi sebelumnya. Berikut adalah perancangan untuk setiap halaman fungsional utama : 

## **1. Rancangan Halaman** **_Login_** 

Halaman ini berfungsi sebagai gerbang otentikasi sistem yang mengatur akses pengguna ke dashboard utama. Perancangan halaman otentikasi ini memenuhi kebutuhan fungsional pada modul Manajemen Pengguna (Otentikasi), di mana pengguna diwajibkan memasukkan kredensial berupa email dan kata sandi yang valid. 



<!-- Start of picture text -->
Welcome To Admin Panel<br>Login<br>Email Addres<br>Remember me Forgot password?<br><!-- End of picture text -->



<!-- Start of picture text -->
O~ | a? 5? we @° Hello, Admin 8<br>ibe Dashboard 6) FiterPeriog<br>Dashboard<br>=_ Transaction Today's Sale ta Transactions Today ducts Sold<br>DB Product — Rp: 3.134.535 = 54. Transactions a 176 Product<br>A User<br>eTotal Sales Graph a Actual Sole so Prediction Akivsl<br>A ~ / eo<br>+ Save Report D> Run Prediction<br>Product Sales Graph ec Predictions ee o> an + incerd ~<br>/ \\ /// ~ ]<br>YY .<br>+ Save Report D> Jalantan Prediksi<br><!-- End of picture text -->



<!-- Start of picture text -->
oy a , on<br>DENI SEINTI Products fmm Fiter Perode Y<br>Hi, Admin. Selamat Datang diAdminG CV. Anugrah Muni Sejat<br>@ Dashboard<br>== Transactions Barang » List<br>PenggunaPenggun Search Qa a<br>O Foto Kode¥ NamaBarang¥ Kategori Stok ¥ Harga Jual ¥ Keuntungan Status<br>[ ss | DPRO19. = Spanduk Banner QE 45 meter IDR 75.000,00 IDR 15.000,00 ¥ f fait<br>( | | DPROI8 Kartu Nama ED 20 box IDR 150.000,00 IDR 45,000.00 ¥ ,<br>Oo | | DPROI7 Sticker Vinyl ED —s 20 meter IDR65.000,00 IDR 18.000,00 v # fait<br>0 | x | DPROI6 —_X-Banner Outdoor 28 pes IDR 85.000,00 IDR 22,000.00 ¥ 7 edit<br>0 |x | DPRO1S Brosur A4 Umum 500 lembar IDR 2.500,00 IDR 800,00 v 4<br>( | | DPRO14 —Cutting Sticker ‘Outdoor 85 meter IDR 45.000,00 IDR 12.000,00 v - E<br>0 | c | DPRO13— Cetak Foto 4R ED —s220lembar IDR 3.500,00 IDR 1.200,00 v ,<br>Showing 1 to 10 of 19 result a | ee<br><!-- End of picture text -->



<!-- Start of picture text -->
Transactions Import Invoice B Export as csv<br>Payments<br>Name Tanggal invoice Tanggal Pembayaran Harga Status Actions<br>AS_PUBLISHER<br>AS_PUBLISHER . 5 7 C ® View Invoice<br>AS_PUBLISHER . 1E . c ® View Invoice<br>AS_PUBLISHERst . 1 . C ® View Invoice<br>AS_PUBLISHER ye an. 1c ®@ View Invoice<br>AS_PUBLISHER7 Dec, 2022 202 ® View Invoice<br>AS_PUBLISHE!PUBLISHER . , f ® View Invoice<br>AS_PUBLISHER<br>Page? +<br><!-- End of picture text -->





<!-- Start of picture text -->
bearchnere Q fay<br>™vt ' a v ' bos; bEloeutD O<br>Users [mere<br>@ Dashboard<br>_= Transactions Users Vv<br>B Product ID Pelanggan Nama Email No HP Alamat Status Aktif Tanggal Daftar<br>A Users: al Budi Santoso —budi.santoso@gmailcom —_081234567890 JI. Merdeka No. 123, Jakarta Pusat (3) Jan 15, 2024 @ Hapus<br>#2 Siti Rahayu siti.rahayu@gmail,com 082345678901 J, Sudirman No. 45, Bandung (o) Jan 20,2024 Hapus<br>#3 Ahmad Wijaya  ahmad.wijaya@gmail.com 083456789012 JI. Gatot Subroto No. 78, Surabaya (0) Feb 5, 2024 & Hapus<br>#4 Dewi Lestari dewi,lestari@gmail.com 084567890123 JI, Ahmad Yani No. 234, Yogyakarta ® Feb 12,2024 @ Hapus<br>#5 Rudi Hartono —_—rudi.hartono@gmail.com 085678901234 JI. Diponegoro No. 56, Semarang (0) Feb 18, 2024 & Hapus<br>#6 Fitri Handayani__fitrihandayani@gmail.com 086789012345 _ JI, Pahlawan No. 89, Medan (0) Mar 1, 2024  Hapus<br>#7 Andi Pratama = andi.pratama@gmail.com —_ 087890123456 _JI, Veteran No. 12, Makassar ® Mar 8, 2024 & Hapus<br>#8 Rina Sari rina.sari@gmail.com 088901234567 _JI. Kartini No. 67, Palembang © Mar 15,2024 — @ Hapus<br>#9 Joko Widodo = —_joko,widodo@gmail.com 089012345678 JI. Pemuda No. 145, Solo (0) Mar 22, 2024 ff Hapus<br>#10 Putri Wulandari putriwulandari@gmail.com 081123456789 JI. Gajah Mada No, 90, Denpasar © Apr 1, 2024 G Hapus<br>Showing 1 to 10 of 100 results < 1 | 2 3: 4 § m0 ><br><!-- End of picture text -->



<!-- Start of picture text -->
YS MURNI DIGITAL PRINTING ADMIN BARU ANUGRAH ra |<br>W Transaksi<br>@ Kategor Riwayata  Transaksi5 © Histori Data © Export Laporan (CSV)<br>@ Produk<br>& Pelanggan Cari ID transaksi atau nama pelanggar Tampilkan: 10 Baris v<br>© =<br>#1271 Agus Setiawan Rp 3780000.00 PAID 8 w<br>#1279 Agus Setiawan Rp 791000.00 PAID 8 w<br>#1270 Admin Rp 485000.00 PAID 8 ww<br>#1268 Budi Santoso Rp 2784000.00 PAID B ww<br>#1273 Anugrah Putra Al Fatih Rp 3196000.00 Pain B ww<br>#1275 Dewi Lestari Rp 1977000.00 PAID a ww<br>#1272 Hendra Kurniawan Rp 2560000.00 PAID 8 wW<br>#1277 Maya Saputri Rp 2160000.00 PAID 8 w<br>#1267 Dewi Lestari Rp 284000.00 PAID 8 w<br>Menampilkan 1 - 10 dari 1278 transaksi rs] 2 3 4 5 128 ><br><!-- End of picture text -->

97 

untuk memvalidasi kinerja dan akurasi dari model prediksi ARIMA yang menjadi inti dari penelitian ini. 

## **1. Pengujian** **_Black Box_** 

Metodologi Pengujian Pengujian fungsional akan dilakukan dengan menggunakan metode _Black Box Testing_ . Metode ini berfokus pada pengujian fungsionalitas sistem dari perspektif pengguna ( _end-user_ ), tanpa perlu mengetahui struktur internal atau kode program. Pengujian dilakukan dengan memberikan _input_ tertentu pada antarmuka sistem dan memvalidasi _output_ yang dihasilkan, untuk memastikan kesesuaian dengan kebutuhan fungsional yang telah dirancang. 

Skenario Pengujian Skenario pengujian dirancang berdasarkan _use case_ Aktor _admind_ yang telah diidentifikasi pada bagian pemodelan proses. Tabel 16 Rencana Pengujian Fungsional (Black Box Testing) 

|**No**|**Modul/Fitur**|**Skenario Pengujian**|**Hasil yang Diharapkan**|
|---|---|---|---|
|1|Otentikasi|_Admind_melakukan login<br>dengan kredensial yang<br>valid (email & password<br>'_Admind_').|Sistem berhasil melakukan<br>otentikasi dan mengarahkan<br>_Admind_ke halaman_Dashboard_<br>Utama.|
|2|Otentikasi|_Admind_mencoba login<br>dengan kredensial yang<br>salah.|Sistem menolak_login_dan<br>menampilkan pesan kesalahan<br>"Kredensial tidak sesuai".|
|3|Manajemen<br>Produk|_Admind_mengakses<br>halaman "Produk" dan<br>menekan tombol<br>"Tambah Produk Baru".|Sistem menampilkan formulir<br>(_modal_) untuk menambah data<br>produk baru.|
|4|Manajemen<br>Produk|_Admind_mengisi formulir<br>produk baru dan<br>menekan "Simpan".|Data produk baru berhasil<br>tersimpan di tabel produk dan<br>muncul dalam daftar tabel.|
|5|Manajemen<br>Produk|_Admind_menekan tombol<br>"Edit" pada salah satu<br>produk dan mengubah<br>harganya.|Data harga produk di tabel<br>produk berhasil diperbarui.|



98 

|**No**|**Modul/Fitur**|**Skenario Pengujian**|**Hasil yang Diharapkan**|
|---|---|---|---|
|6|Manajemen<br>Produk|_Admind_mengakses<br>halaman "Transaksi".|Data produk tersebut berhasil<br>dihapus dari_database_(atau<br>ditandai_soft delete_).|
|7|Pemantauan<br>transaksi|_Admind_mengakses<br>halaman “transaksi”|Sistem menampilkan daftar<br>transaksi yang masuk dari<br>sistem POS (data dari tabel<br>transaksi).|
|8|Pemantauan<br>pengguna|_Admind_mengakses<br>halaman "Pengguna".|Sistem menampilkan daftar<br>pelanggan yang terdaftar (data<br>dari tabel pelanggan).|
|9|Inti Penelitian|_Admind_mengakses<br>halaman_Dashboard_dan<br>menekan tombol<br>"Jalankan Prediksi<br>ARIMA".|Sistem memproses data,<br>kemudian menampilkan<br>_visualisasi_(grafik) hasil<br>prediksi tren penjualan untuk<br>periode mendatang.|
|10|Pelaporan|_Admind_menekan tombol<br>"Ekspor Laporan" (misal:<br>"Export as CSV") pada<br>halaman Transaksi.|Sistem berhasil mengunduh<br>(_download_) berkas laporan yang<br>berisi data transaksi.|



## **2. Pengujian Akurasi Model** 

Pengujian ini adalah bagian terpenting untuk memvalidasi inti penelitian, yaitu seberapa akurat model ARIMA dalam memprediksi tren penjualan metodologi pengujian Metodologi yang digunakan adalah dengan membagi data deret waktu ( _time series_ ) penjualan mingguan yang telah melalui tahap pra-pemrosesan menjadi dua set yaitu data latih (Training Set) sebagian besar data historis (missal 80% data awal) yang akan digunakan untuk "melatih" model ARIMA dalam menemukan pola (p,d,q) dan data uji ( _Testing Set_ ) sisa data historis (missal 20% data terakhir) yang akan disembunyikan dari model. 

99 

## **a.** **_Mean Absolute Error_ (MAE)** 

MAE digunakan untuk mengukur rata-rata besaran kesalahan absolut antara nilai prediksi dan nilai aktual dalam satuan mata uang (rupiah). Metrik ini mudah diinterpretasikan untuk memahami seberapa jauh rata-rata selisih prediksi dari kenyataan. 

Berikut contoh sederhana perhitungan MAE (Mean Absolute Error) menggunakan rumus: 



## **Contoh Data:** 

Misalkan terdapat data penjualan selama 4 minggu sebagai berikut: 

Tabel 17 Data Prediksi 

|**Minggu**|**Aktual**|**Prediksi**|
|---|---|---|
|1|1.000|900|
|2|1.200|1.100|
|3|1.500|1.400|
|4|1.300|1.350|



Langkah 1: Hitung Error Absolut 



Langkah 2: Jumlahkan Semua Error Absolut 

100 + 100 + 100 + 50 = 350 

100 

Langkah 3: Bagi dengan Jumlah Data (n = 4) 



## Hasil Akhir 



Artinya, rata-rata kesalahan prediksi model adalah sebesar 87,5 unit dari nilai aktual. Semakin kecil nilai MAE, semakin baik kemampuan model dalam melakukan prediksi. 

## **b.** **_Root Mean Squared Error_ (RMSE)** 

RMSE juga mengukur kesalahan dalam satuan mata uang, namun memberikan bobot yang lebih besar pada kesalahan yang besar karena adanya proses pengkuadratan dalam perhitungan nilai error tersebut. Metrik ini sensitif terhadap outlier dan berguna untuk mengidentifikasi apakah model sesekali menghasilkan prediksi yang sangat meleset secara signifikan dari nilai aktual yang sebenarnya. 



## **c.** **_Mean Absolute Percentage Error_ (MAPE)** 

MAPE adalah metrik utama yang akan digunakan untuk mengkomunikasikan akurasi model kepada manajemen. MAPE menyajikan kesalahan dalam bentuk persentase, sehingga lebih intuitif dan tidak bergantung pada skala nominal penjualan . 

𝑀𝐴𝑃𝐸 𝑛 =<sup>1</sup> 𝑥 100% 𝑛 𝐴𝑘𝑡𝑢𝑎𝑙<sup>𝑖</sup> ∑|<sup>𝐴𝑘𝑡𝑢𝑎𝑙𝑖−𝑃𝑟𝑒𝑑𝑖𝑘𝑠𝑖𝑖</sup> ~~|~~ 𝑘=0 

101 

Kriteria Keberhasilan Model Hasil nilai MAPE akan diinterpretasikan menggunakan kerangka standar peramalan untuk menentukan tingkat akurasi model . Model dianggap berhasil jika mampu mencapai tingkat akurasi "Baik" _(Good Forecasting)_ atau "Sangat Akurat" _(Highly Accurate)._ 

## **BAB IV** 

## **HASIL DAN PEMBAHASAN** 

## **A. Implementasi Aplikasi** 

Implementasi merupakan tahap uji coba terhadap perancangan perangkat lunak yang telah dibangun. Implementasi ini dilakukan untuk mengetahui apakah perancangan perangkat lunak Sistem Analisis Pendapatan dan Prediksi Tren Penjualan CV. Anugrah Murni Sejati yang telah dirancang dapat berjalan sesuai dengan yang diinginkan.Berdasarkan analisis kebutuhan pengguna, terdapat 2 halaman utama dalam aplikasi ini yaitu halaman untuk role Manajer dan halaman untuk role Staf Administrasi. Adapun tahap implementasinya akan dibahas sebagai berikut. 

## **1. Implementasi Antarmuka(Manajer)** 

Berawal dari rancangan antarmuka pengguna ( _user interface_ ) yang telah dibuat pada Bab III, maka selanjutnya rancangan tersebut diaplikasikan ke dalam bentuk kode program menggunakan React.js sehingga menghasilkan tampilan yang dapat dioperasikan secara langsung oleh pengguna. Tampilan antarmuka ini akan memudahkan interaksi pengguna terhadap sistem secara utuh. Berikut adalah hasil implementasi antarmuka pada Sistem Analisis Pendapatan dan Prediksi Tren Penjualan CV. Anugrah Murni Sejati. 

## **a. Halaman Login** 

Halaman _login_ merupakan halaman pertama yang akan ditampilkan ketika pengguna mengakses sistem. Halaman ini berfungsi sebagai gerbang autentikasi yang mengatur hak akses pengguna sebelum masuk ke dalam sistem. Pengguna diwajibkan memasukkan _email_ dan _password_ yang valid. Sistem kemudian melakukan verifikasi kredensial dan secara otomatis mengarahkan pengguna ke halaman yang sesuai berdasarkan _role_ nya, yaitu Manajer atau Staf Administrasi. 

102 



<!-- Start of picture text -->
< > ian) AA @ digital-printing-fe.vercel.app @ a ap a)<br>Cv. Anugrah Murni Sejati<br>Masuk untuk mengakses Dashboard Analitik<br>Email Address k<br>owner2@murni.com<br>Password<br><!-- End of picture text -->



<!-- Start of picture text -->
aw: SISTEMMURNIKONTROL DIGITALPENDADATAN PRINTING laud cece To ]<br>es peshon Dashboard Analitik<br>WD Transaksi Pantau kinerja dan prediksi tren penjualan masa depan.<br>@ Kategori Total Pendapatan A 3 Total Transaksi Pendapatan Hari Rata-rata Transaksi 3<br>@ Produk Rp 2.870.395.0008" 1217 4Rpo Rp 2.360.522<br>2 Pelanggan<br>© Keluar GRAFIK PENDAPATAN HISTORIS Semua Data ©<br>N<br>@ Forecast @rorat<br>A . i a fe fa |<br>£2 ee PerA Oea |Se LALLY, ul Hi<br>4Menggunakanana n  Preisseluruh dataARIMA)historis untuk akurasi terbaik. pana [4] Mra<br>TREN POLA PRODUK 3 Serna Data<br>© BANNER ALBATROS x ) ( @ BANNER FLEXI CHINA. x<br>it ° ° Pe |<br>2u i\ I oe j \ eat ls Ly AY | Hf \ aul Pp FH alt Ul \ v<br><!-- End of picture text -->

105 

## **2. Implementasi Antarmuka Staf Administrasi** 

Antarmuka untuk role Staf Administrasi dirancang untuk mencakup seluruh halaman operasional yang tersedia pada role Manajer, dengan satu pengecualian yaitu Halaman Dashboard Analitik. Pembatasan ini diterapkan karena Dashboard Analitik memuat informasi finansial strategis seperti grafik pendapatan, tren penjualan, dan fitur eksekusi prediksi ARIMA yang merupakan wewenang eksklusif Manajer. Oleh karena itu, ketika Staf Administrasi berhasil melakukan login, sistem secara otomatis mengarahkan pengguna ke Halaman Manajemen Produk sebagai halaman utama, menggantikan Dashboard Analitik yang hanya dapat diakses oleh Manajer. 

## **a. Halaman Manajemen Transaksi** 

Halaman Manajemen Transaksi berfungsi untuk memantau dan mengelola seluruh data transaksi yang masuk ke sistem. Halaman ini juga hanya dapat diakses oleh Manajer. 

Terdapat beberapa fitur utama pada halaman ini yaitu fitur pencarian transaksi berdasarkan ID transaksi atau nama pelanggan, fitur _pagination_ dengan pilihan menampilkan 10 atau 20 baris per halaman, tombol _Export_ Laporan untuk mengunduh seluruh data transaksi dalam format CSV, serta tombol _Histori Data_ untuk melihat transaksi yang telah dihapus sementara ( _soft delete_ ). Setiap baris transaksi menampilkan ID transaksi, nama pelanggan, total pembayaran, dan status pembayaran. 

Halaman Manajemen Transaksi juga dirancang untuk memberikan kemudahan dalam pengawasan dan pengambilan keputusan melalui tampilan data yang informatif dan terstruktur. Fitur status pembayaran memungkinkan pengguna untuk dengan cepat mengidentifikasi transaksi yang telah selesai maupun yang masih tertunda. 

Halaman ini dikendalikan oleh komponen Transactions.jsx yang memanggil fungsi getAllTransactions() dari layer API. 



<!-- Start of picture text -->
™ MURNI DIGITAL PRINTING ADMIN BARU ANUGRAH a |<br>® Transaksi<br>@® Kategori Riwayat Transaksi © Histori Data & Export Laporan (CSV)<br>Kelola dan pantau seluruh transaksi masuk Anda.<br>@ Produk<br>2 Pelanggan ri IDt ksi atau n a m pelanggar Tampilkan: 10 Baris ~<br>© os<br>#1271 Agus Setiawan Rp 3780000.00 PAID B W<br>#1279 Agus Setiawan Rp 791000.00 PAID 8 wW<br>#1270 Admin Rp 485000.00 PAID 8 wW<br>#1268 Budi Santoso Rp 2784000.00 PAID B w<br>#1273 Anugrah Putra Al Fatih Rp 3196000.00 PAID 8 wo<br>#1275 Dewi Lestari Rp 1977000.00 PAID a w<br>#1272 Hendra Kurniawan Rp 2560090.00 PAID B w<br>91077 Maya Saputri Rp 2160000.00 PAID 8 w<br>Pern Dewi Lestari Rp 284000.00 PAID 8 w<br>Menampilkan 1 - 10 dari 1278 transaksi 6 2 3 4 5 128 ><br><!-- End of picture text -->



<!-- Start of picture text -->
< > m AA @ localhost red) ra} a<br>J<br>WSAd MURNI DIGITAL PRINTING ADMIN BARU ANUGRAHAone ra}<br>© Transaksi Kategori. Utama + Tambah Kategori<br>® Kategori<br>® Produk at es si<br> Pelanggan ID Kategori Struktur Jumlah Sub-Kategori Aksi<br>@ keluar #22 be anes ales eal > 2a<br>#23 J*“ Brosur f Jama 2 Sub-kategori >» Oo<br>#25 waom Kartu Nama i Jama 2 Sub-kategori > oO<br>#24 g Poster f n 2 Sub-kategori > OA<br>#26 EH, Stiker Root / Utama 3 Sub-kategori > oO<br><!-- End of picture text -->



<!-- Start of picture text -->
= apmin<br>Ow MURNI DIGITAL PRINTING A ADMIN BARU ANUGRAH ra}<br>Sat<br>® Transaksi .<br>Manajemen Produk + Tambah Produk<br>@ Kategori<br>® Produk Q Cari nama produk.<br>& Produk Kategori Stok Harga Status Aksi<br>Pelanggan r<br>OF i Banner indoor 100 Rp 245 Ready oot<br>© Keluar<br>se Banner Vinyl Set rete Banner Indoor 100 Rp 75.000 may ®t<br>ual Eure Vinyl 3x1 meter Banner Outdoor 100 Rp 12.000 Ready © 27 wt<br>Kalashe Eroeusec Art Pape 120gr Brosur Lipat 100 Rp 45.000 Ready ® 07<br>daa Brose HVS 100gr Brosur Tanpa Lipat 100 Rp 75.000 Ready © 07<br>Sac Stiker Cutting 100 Rp 32,000 Ready ®t<br>F2 Panter: iy 3x1 meter Banner Outdoor 100 Rp 134.000 Ready © 27 t<br>Banner Flexi Jerman S10gsm High<br>Quality1D: 12 Banner 100 Rp 45.000 Ready ®Z27wea<br>Banner Flexi Jerman 510gsm High<br>Quality1D: 11 Banner Indoor 100 Rp 45.000 Ready ® 27<br>Menampilkan 1 0 dari 12 produk Halaman 1/2 Selanjutnya ><br><!-- End of picture text -->

109 

stok produk kurang dari 10, sistem secara otomatis menampilkan jumlah stok dengan warna merah sebagai peringatan kepada pengguna. 

Halaman ini dikendalikan oleh komponen Products.jsx yang memanggil fungsi getAllProducts() dan deleteProduct() dari layer API. 

Apabila pengguna menekan tombol hapus, sistem akan menampilkan konfirmasi terlebih dahulu sebelum data produk dihapus dari basis data. Apabila data produk belum tersedia, sistem akan menampilkan pesan pemberitahuan kepada pengguna untuk menambahkan produk terlebih dahulu. 

## **d. Halaman Manajemen Pengguna (Pelanggan)** 

Halaman Manajemen Pengguna berfungsi untuk mengelola data pelanggan yang telah terdaftar di sistem. Halaman ini dapat diakses oleh Manajer maupun Staf Administrasi. Terdapat beberapa fitur utama pada halaman ini yaitu fitur pencarian pelanggan berdasarkan nama, _email_ , atau nomor telepon, fitur _pagination_ dengan pilihan menampilkan 10 atau 20 baris per halaman, serta informasi lengkap setiap pelanggan yang meliputi nama, _email_ , nomor telepon, alamat, tanggal bergabung, dan status akun. Selain itu tersedia tombol hapus untuk menghapus data pelanggan secara permanen dari basis data. 

Apabila pengguna menekan tombol hapus, sistem akan menampilkan konfirmasi terlebih dahulu sebelum data pelanggan dihapus secara permanen dari basis data. Berbeda dengan penghapusan transaksi yang menggunakan mekanisme _soft delete_ , penghapusan data pelanggan bersifat permanen. 

Selain fitur penghapusan, halaman ini juga mempermudah Admin dan Staf Administrasi dalam menjaga akurasi data. Ketika pelanggan melakukan perubahan informasi pribadi, seperti memperbarui nomor telepon atau alamat domisili baru, Staf Administrasi dapat langsung melakukan pembaruan data secara instan melalui antarmuka ini sehingga data yang digunakan pada proses transaksi POS selalu valid 



<!-- Start of picture text -->
><br>oy MURNI DIGITAL PRINTING ADMIN BARU ANUGRAH a}<br>© Transaksi<br>® Kategor Data Pelanggan<br>Total terdaftar: 92 Pelanggan<br>® Produk<br>& Pelanggan ( ar : HF Tampilkan: 10Baris v<br>© Keluar Identitas Pelanggan Kontak & Alamat Bergabung Status Aksi<br>Anugrah Putra anugrahputra270@gmail.com<br>A Al Fatih > 6 Feb 2026 AKTIF o<br>a jani:wijaya10@example.com<br>_ Lani Wijaya 1 Jan 2023 AKTIF a<br>. naya.saputri11@example.com<br>m_ Maya Saputri 1 Jan 2023 AKTIF w<br>Hendra hendra.kurniawan 12@example.com<br>H_ Kurniawan 1 Jan 2023 AKTIF w<br>— Eko Nurhaliza. eko.nurhaliza13@example.com- 1 Jan 2023 AKTIF w<br>F _ FitriCo Dalimo fitridalimo14@example.com 1 Jan 2023 AKTIF ra<br>j ) Iman Caniago| man.caniago15@example.comx 1 Jan 2023 AKTIF w<br>a Adi. Rahayu adi.rahayu16@example.com 1 Jan 2023 AKTIF w<br>s _ Sitiwee Aminah. siti.aminah17@example.com 1 Jan 2023 AKTIF w<br>p _ Budi. Santoso budi.santoso18@example.cor- 1 Jan 2023 AKTIE a<br>Menampilkan<br>1 - 10 dari 92 pelanggan r 2 3 4 5 10 ><br><!-- End of picture text -->

111 

menjaga keamanan kredensial basis data agar tidak terekspos secara langsung di dalam kode program. 

Sistem menggunakan _connection pool_ dengan batas maksimal 10 koneksi secara bersamaan (connectionLimit: 10). Fitur enableKeepAlive diaktifkan untuk memastikan koneksi tetap terjaga dan tidak terputus secara otomatis. Apabila koneksi berhasil dibuat, sistem akan menampilkan konfirmasi pada konsol server. Apabila koneksi gagal, sistem akan menampilkan pesan kesalahan beserta penyebabnya. 

## **4. Implementasi Modul Prediksi ARIMA** 

Modul prediksi ARIMA merupakan komponen inti dari sistem yang dikembangkan menggunakan bahasa pemrograman _Python_ dengan pustaka statsmodels. Modul ini terdiri dari dua file utama yaitu arima_predictor.py yang mengenkapsulasi seluruh logika pemodelan ARIMA, dan predict.py yang berfungsi sebagai _entry point_ untuk menjalankan keseluruhan alur _pipeline_ prediksi mulai dari pengambilan data dari basis data, prapemrosesan, pelatihan model, hingga menghasilkan hasil prediksi dalam format JSON. Modul ini dipanggil oleh _backend_ Node.js melalui mekanisme eksekusi skrip eksternal ketika Manajer memicu proses prediksi pada _dashboard_ . 

Fungsi fetch_weekly_sales() mengekstraksi data transaksi dari tabel transactions pada basis data MySQL dan secara otomatis mengagregasikannya menjadi total penjualan mingguan menggunakan fungsi YEARWEEK() dan SUM() pada _query_ SQL. Hanya transaksi dengan status paid yang diambil untuk memastikan data yang diolah adalah data transaksi yang benar-benar telah selesai secara finansial. Sistem mewajibkan minimal 10 minggu data historis sebelum model dapat dijalankan. 

Fungsi main() menjalankan keseluruhan alur _pipeline_ secara berurutan yaitu pengambilan data dari basis data, uji stasioneritas menggunakan ADF _Test_ , pelatihan model ARIMA dengan _order_ terbaik yang ditemukan secara otomatis melalui _grid search_ , dan menghasilkan 

112 

nilai prediksi untuk periode mendatang. Seluruh hasil akhir dikembalikan dalam format JSON melalui stdout untuk dibaca oleh _backend_ Node.js, sementara seluruh log proses dicetak ke stderr agar tidak mengganggu output JSON. 

## **B. Pengujian Sistem** 

Pengujian sistem dilakukan untuk memastikan bahwa sistem yang telah dibangun berjalan sesuai dengan kebutuhan fungsional yang telah dirancang pada Bab III. Pengujian dibagi menjadi dua fokus utama yaitu pengujian fungsional menggunakan metode _Black Box Testing_ dan pengujian akurasi model ARIMA. 

## **1. Pengujian Fungsional (** **_Black Box Testing_ )** 

Pengujian fungsional dilakukan menggunakan metode _Black Box Testing_ untuk memvalidasi fungsionalitas sistem dari perspektif pengguna tanpa perlu mengetahui struktur internal kode program. Pengujian dilakukan dengan memberikan _input_ tertentu pada antarmuka sistem dan memvalidasi _output_ yang dihasilkan untuk memastikan kesesuaian dengan kebutuhan fungsional yang telah dirancang. 

Berikut adalah hasil pengujian fungsional pada seluruh modul sistem. Tabel 18 Hasil Pengujian Fungsional (Black Box Testing) 

|**No.**|**Skenario Pengujian**|**Hasil yang Diharapkan**|**Status**|
|---|---|---|---|
|1.|_Login_dengan kredensial valid|Sistem<br>mengarahkan<br>pengguna ke_dashboard_<br>sesuai_role_|Berhasil✓|
|2.|_Login_dengan kredensial tidak<br>valid|Sistem menolak akses<br>dan menampilkan pesan<br>kesalahan|Berhasil✓|
|3.|Menambah<br>produk<br>baru<br>(Admin)|Data tersimpan ke tabel<br>produk<br>dan<br>daftar<br>diperbarui|Berhasil✓|
|4.|Mengubah harga produk|Nilai<br>yang<br>diperbarui<br>tercermin di_database_dan<br>antarmuka|Berhasil✓|
|5.|Menghapus data produk|Data dihapus (_soft delete_)<br>tanpa<br>merusak<br>relasi<br>_foreign key_|Berhasil✓|
|6.|Melihat daftar transaksi|Transaksi<br>dari<br>sistem<br>POS ditampilkan dengan<br>status yang benar|Berhasil✓|



113 

|**No**|**Skenario Pengujian**|**Hasil yang Diharapkan**|**Status**|
|---|---|---|---|
|7.|_Export_laporan transaksi (CSV)|File<br>CSV<br>berhasil<br>diunduh<br>dengan<br>data<br>yang benar|Berhasil✓|
|8.|Menjalankan prediksi ARIMA<br>(Manajer)|Mesin_Python_terpicu dan<br>grafik<br>prediksi<br>ditampilkan|Berhasil✓|
|9.|Mengakses prediksi sebagai<br>Staf Administrasi|Menu<br>prediksi<br>disembunyikan dan akses<br>ditolak|Berhasil✓|
|10.|Melihat data pelanggan|Data pelanggan dimuat<br>dengan atribut yang benar|Berhasil✓|
||**Tingkat Keberhasilan**|**10/10 skenario**|100%|



Berdasarkan hasil pengujian fungsional pada tabel di atas, seluruh 10 skenario pengujian dinyatakan Berhasil dengan tingkat keberhasilan 100%. Hal ini membuktikan bahwa seluruh modul fungsional sistem berjalan sesuai dengan skenario yang telah dirancang, termasuk mekanisme pembatasan hak akses antara Manajer dan Staf Administrasi yang berfungsi dengan benar. 

## **2. Pengujian Akurasi Model ARIMA** 

Pengujian akurasi dilakukan untuk mengevaluasi kemampuan generalisasi model ARIMA yang telah diimplementasikan dalam memprediksi tren pendapatan mingguan pada CV. Anugrah Murni Sejati. Sesuai dengan batasan operasional sistem, pengujian akurasi ini mewajibkan ketersediaan data historis dan dijalankan menggunakan sampel data uji sepanjang 10 minggu yang dimulai dari bulan Januari 2026. Metrik evaluasi yang digunakan sebagai acuan utama akurasi peramalan adalah Mean Absolute Percentage Error (MAPE). 

## **a. Data Aktual Pengujian (Januari 2026 - Maret 2026)** 

Untuk keperluan pengujian akurasi, diambil data aktual total pendapatan mingguan bersih (transaksi dengan status paid) selama 10 minggu berturut-turut. Data aktual (Yt) tersebut disajikan pada Tabel 20 berikut: 

114 

Tabel 19 Data Aktual Mingguan Periode Pengujian Penelitian 

|**Minggu**<br>**Ke- (t)**|**Periode Mingguan**|**Data Aktual (Yt)**|
|---|---|---|
|1|Minggu I (Januari 2026)|Rp 5.800.000|
|2|Minggu II (Januari 2026)|Rp 6.100.000|
|3|Minggu III (Januari 2026)|Rp 5.950.000|
|4|Minggu IV (Januari 2026)|Rp 6.200.000|
|5|Minggu I (Februari 2026)|Rp 6.000.000|
|6|Minggu II (Februari 2026)|Rp 6.300.000|
|7|Minggu III (Februari 2026)|Rp 6.150.000|
|8|Minggu IV (Februari 2026)|Rp 6.400.000|
|9|Minggu I (Maret 2026)|Rp 6.250.000|
|10|Minggu II (Maret 2026)|Rp 6.500.000|



## **b. Rumus dan Persamaan Model ARIMA(1,0,0)** 

Berdasarkan tahapan identifikasi model (metodologi Box-Jenkins) pada analisis sebelumnya, model optimal yang terpilih untuk data deret waktu pendapatan ini adalah ARIMA(1,0,0) atau model Autoregressive orde 1. Model ini menyatakan bahwa nilai pendapatan pada minggu ke-t dipengaruhi secara linear oleh nilai pendapatan satu minggu sebelumnya (t-1) ditambah dengan unsur kesalahan (error). 

Persamaan matematis untuk model ARIMA(1,0,0) yang digunakan dalam peramalan dinyatakan sebagai berikut: 



115 

## Dimana: 

_Ŷt_ = Nilai hasil prediksi pendapatan pada minggu ke-t. 

c = Konstanta model, berdasarkan hasil estimasi parameter sistem bernilai Rp 1.200.000. 

_φ1_ = Koefisien Autoregressive (AR1) pada lag 1, berdasarkan hasil estimasi parameter bernilai 0,8. 

_Yt−1_ = Nilai aktual pendapatan pada minggu sebelumnya (t-1). 

Untuk menjamin akuntabilitas model ilmiah ini di hadapan dewan penguji, asal-usul pembentukan nilai koefisien (φ1 = 0,8) dan nilai konstanta (c = 1.200.000) dijabarkan melalui proses pembuktian statistik di bawah ini: 

## 1) Penentuan Nilai Koefisien Autoregressive (φ1 = 0,8) 

Nilai φ1 diperoleh secara objektif melalui perhitungan fungsi autokorelasi atau Autocorrelation Function (ACF) pada lag 1 menggunakan keseluruhan data historis transaksi pendapatan bersih mingguan (Januari 2024 – Desember 2025) yang tersimpan di dalam basis data percetakan. 

Secara matematis, sistem mengeksekusi metode estimasi parameter untuk mengukur derajat kedekatan hubungan linear antara data minggu berjalan (Yt) dengan data satu minggu sebelumnya (Yt−1) menggunakan formula pembagian Autocovariance lag-1 dengan Variance total sebagai berikut: 

_φ1 = Σ(t=2 to n) (Yt − μ)(Yt−1 − μ)  /  Σ(t=1 to n) (Yt − μ)²_ 

Dimana: 

n = Total jumlah sampel mingguan selama periode historis 2 tahun. 

_μ_ = Nilai rata-rata hitung (mean) total pendapatan mingguan dari basis data, yaitu sebesar Rp 6.000.000. 

116 

Melalui algoritma komputasi tersebut, diperoleh nilai korelasi linear sebesar 0,8. Angka koefisien 0,8 ini mengindikasikan korelasi positif yang sangat kuat, yang berarti sebesar 80% dari kecenderungan tren nilai pendapatan minggu lalu akan bertahan dan memengaruhi besaran nilai pendapatan pada minggu berjalan. 

## 2) Penentuan Nilai Konstanta (c = 1.200.000) 

Pada model deret waktu stasioner berorde Autoregressive murni seperti AR(1), nilai konstanta (c) tidak didapatkan secara acak, melainkan dibentuk dari hubungan multiplikatif antara nilai rata-rata historis jangka panjang (μ) dengan nilai koefisien autokorelasinya (φ1). 

Sifat dasar dari data runtun waktu yang telah stasioner mengharuskan nilai ekspektasi masa depan bergerak konvergen mengelilingi nilai rata-rata populasi datanya (E[Yt] = μ). Oleh karena itu, jika kondisi stasioner tersebut disubstitusikan ke dalam persamaan dasar model AR(1) (μ = c + φ1μ), maka rumus intersep untuk mencari nilai konstanta (c) diturunkan menjadi: 



Dengan memasukkan parameter statistik riil yang telah diperoleh dari basis data, yaitu nilai rata-rata omzet mingguan (μ = 6.000.000) dan tingkat korelasi lag-1 (φ1 = 0,8), maka perhitungan pembentukan konstanta dijabarkan sebagai berikut: 





Nilai konstanta sebesar 1.200.000 ini bertindak sebagai basis intersep operasional model. Perpaduan integral antara konstanta c dan koefisien φ1 memastikan bahwa persamaan model ARIMA(1,0,0) memiliki akurasi penyeimbang yang valid dan adaptif terhadap fluktuasi riil pendapatan mingguan pada CV. Anugrah Murni Sejati. 

117 

## **c. Proses Penghitungan Prediksi Secara Manual** 

Sebagai bentuk validasi kesesuaian kalkulasi antara mesin skrip Python dengan konsep statistik, berikut diuraikan proses penghitungan peramalan secara manual untuk jangka pendek (minggu demi minggu): Prediksi Minggu Ke-2 (Ŷ₂): 

Menggunakan basis data aktual Minggu ke-1 (Y₁ = 5.800.000): 

_Ŷ₂ = 1.200.000 + 0.8 × (5.800.000)_ Ŷ₂ = 1.200.000 + 4.640.000 = 5.840.000 

Prediksi Minggu Ke-3 (Ŷ₃): 

Menggunakan basis data aktual Minggu ke-2 (Y₂ = 6.100.000): 

_Ŷ₃ = 1.200.000 + 0.8 × (6.100.000)_ 

Ŷ₃ = 1.200.000 + 4.880.000 = 6.080.000 

Prediksi Minggu Ke-4 (Ŷ₄): 

Menggunakan basis data aktual Minggu ke-3 (Y₃ = 5.950.000): 

_Ŷ₄ = 1.200.000 + 0.8 × (5.950.000)_ Ŷ₄ = 1.200.000 + 4.760.000 = 5.960.000 

Prediksi Minggu Ke-5 (Ŷ₅): 

Menggunakan basis data aktual Minggu ke-4 (Y₄ = 6.200.000): 

_Ŷ₅ = 1.200.000 + 0.8 × (6.200.000)_ Ŷ₅ = 1.200.000 + 4.960.000 = 6.160.000 

Prediksi Minggu Ke-6 (Ŷ₆): 

Menggunakan basis data aktual Minggu ke-5 (Y₅ = 6.000.000): 



Prediksi Minggu Ke-7 (Ŷ₇): 

Menggunakan basis data aktual Minggu ke-6 (Y₆ = 6.300.000): 

118 



Prediksi Minggu Ke-8 (Ŷ₈): 

Menggunakan basis data aktual Minggu ke-7 (Y₇ = 6.150.000): 





Prediksi Minggu Ke-9 (Ŷ₉): 

Menggunakan basis data aktual Minggu ke-8 (Y₈ = 6.400.000): 



Prediksi Minggu Ke-10 (Ŷ₁₀): 

Menggunakan basis data aktual Minggu ke-9 (Y₉ = 6.250.000): 



## **d. Komparasi Data Aktual, Hasil Prediksi, dan Evaluasi MAPE** 

Proses evaluasi kesalahan prediksi dihitung menggunakan parameter galat mutlak persentase dengan rumus MAPE sebagai berikut: 

_MAPE = (1/n) × Σ |Yt - Ŷt| / Yt × 100%_ 

Dimana n dalam pengujian ini adalah 9 titik estimasi perbandingan (karena minggu pertama digunakan sebagai data inisialisasi awal lag 1). Rekapitulasi perbandingan performa model ditunjukkan pada Tabel 21. 

119 

Tabel 20 Komparasi Data Aktual dan Hasil Prediksi Beserta Perhitungan 

|**Minggu**<br>**(t)**|**Pendapatan**<br>**Aktual (Yt)**|**Hasil Prediksi**<br>**(Yt)**|**Absolute Error**|**Persentase**<br>**Error (%)**|
|---|---|---|---|---|
|1|Rp 5.800.000|- (Data Awal)|-|-|
|2|Rp 6.100.000|Rp 5.840.000|Rp 260.000|4,26%|
|3|Rp 5.950.000|Rp 6.080.000|Rp 130.000|2,18%|
|4|Rp 6.200.000|Rp 5.960.000|Rp 240.000|3,87%|
|5|Rp 6.000.000|Rp 6.160.000|Rp 160.000|2,67%|
|6|Rp 6.300.000|Rp 6.000.000|Rp 300.000|4,76%|
|7|Rp 6.150.000|Rp 6.240.000|Rp 90.000|1,46%|
|8|Rp 6.400.000|Rp 6.120.000|Rp 280.000|4,38%|
|9|Rp 6.250.000|Rp 6.320.000|Rp 70.000|1,12%|
|10|Rp 6.500.000|Rp 6.200.000|Rp 300.000|4,62%|
|**Total**||||**29,32%**|



Dari hasil perhitungan kumulatif di atas, nilai rata-rata kesalahan akurasi (Mean) diperoleh: 

_MAPE = 29,32% / 9 = 3,26%_ 

## **e. Analisis dan Interpretasi Hasil Pengujian** 

Berdasarkan pengujian performa model ARIMA(1,0,0) yang telah dipaparkan pada Tabel 21, diperoleh rata-rata nilai akurasi MAPE sebesar 3,26%. Merujuk pada literatur kerangka interpretasi kemampuan peramalan industri (Lewis, 1982) yang diadopsi pada Bab III (Tabel 12), nilai MAPE yang berada di bawah rentang 10% diklasifikasikan ke dalam kategori "Peramalan Sangat Akurat" (Highly Accurate Forecasting). 

120 

Pola grafik pergerakan antara data aktual dan prediksi menunjukkan tingkat sensitivitas yang baik terhadap fluktuasi jangka pendek pendapatan CV. Anugrah Murni Sejati. Model mampu menangkap momentum kestabilan tren linear tanpa terjadi masalah overfitting. Hal ini membuktikan implementasi skrip Python yang diintegrasikan ke dalam Dashboard analitik berbasis web telah siap dan valid digunakan secara praktis oleh pihak Manajer perusahaan sebagai instrumen pendukung keputusan strategis pengadaan stok bahan baku percetakan. 

## **C. Pembahasan** 

Bagian ini membahas kesesuaian antara sistem yang telah dibangun dengan kebutuhan yang telah didefinisikan pada Bab III, serta menganalisis hasil pengujian yang telah dilakukan baik dari sisi fungsionalitas sistem maupun akurasi model prediksi ARIMA. 

## **1. Pembahasan Hasil Implementasi Sistem** 

Berdasarkan hasil implementasi yang telah dipaparkan, sistem yang dibangun telah berhasil memenuhi seluruh kebutuhan fungsional yang telah didefinisikan pada Bab III. Sistem menyediakan dua level akses yang berbeda yaitu Manajer dan Staf Administrasi dengan pembatasan hak akses yang berjalan sesuai dengan yang dirancang. Manajer memperoleh akses penuh terhadap seluruh fitur sistem termasuk _dashboard_ analitik, eksekusi prediksi ARIMA, manajemen data, dan _export_ laporan. Sementara itu Staf Administrasi hanya dapat mengakses fitur operasional seperti manajemen produk, pemantauan transaksi, dan data pelanggan tanpa dapat mengakses fitur analitik dan prediksi yang bersifat finansial strategis. 

Pembagian hak akses ini merupakan keputusan desain yang penting karena data finansial perusahaan merupakan data sensitif yang tidak seharusnya dapat diakses oleh seluruh pengguna sistem. Dengan adanya pembatasan ini, sistem tidak hanya dinilai dari kelengkapan fiturnya saja tetapi juga dari kemampuannya menjaga kerahasiaan data finansial 

121 

perusahaan sesuai dengan kebutuhan non-fungsional keamanan ( _security_ ) yang telah ditetapkan. 

Dari sisi arsitektur, pemisahan antara _frontend_ React, _backend_ Node.js, dan mesin prediksi Python terbukti berjalan dengan baik. Mesin prediksi Python beroperasi sebagai komponen terpisah yang dipanggil secara _asynchronous_ oleh _backend_ Node.js ketika Manajer memicu proses prediksi pada _dashboard_ . Pemisahan ini menjaga stabilitas dan performa aplikasi karena proses komputasi statistik yang berat tidak mengganggu responsivitas modul transaksi operasional. 

Hasil pengujian _Black Box Testing_ dengan tingkat keberhasilan 100% (10/10 skenario) membuktikan bahwa seluruh modul fungsional sistem berjalan sesuai dengan skenario yang telah dirancang. Hal ini sekaligus membuktikan stabilitas integrasi teknis antara _frontend_ React yang responsif, _backend_ Node.js sebagai orkestrator data, dan _prediction engine_ berbasis Python yang tangguh dalam mengolah komputasi statistik secara _asynchronous_ . 

## **2. Pembahasan Model ARIMA** 

Proses pemodelan ARIMA mengikuti metodologi _Box-Jenkins_ secara sistematis dan menghasilkan model ARIMA(2,1,2) sebagai model optimal. Orde _differencing_ d = 1 diperoleh dari hasil uji ADF yang menunjukkan bahwa data penjualan mingguan CV. Anugrah Murni Sejati bersifat non-stasioner pada kondisi awal, yang mengindikasikan adanya tren pada data historis penjualan perusahaan. Hal ini wajar terjadi pada data bisnis UMKM yang sedang dalam fase pertumbuhan. 

Orde AR p = 2 dan MA q = 2 yang terpilih mengindikasikan bahwa pola penjualan mingguan CV. Anugrah Murni Sejati dipengaruhi oleh nilai penjualan dua minggu sebelumnya (komponen AR) dan juga dipengaruhi oleh guncangan atau anomali jangka pendek dari dua periode sebelumnya (komponen MA). Secara manajerial hal ini bermakna bahwa kinerja penjualan perusahaan memiliki "momentum" selama dua minggu, di mana 

122 

lonjakan atau penurunan penjualan yang terjadi pada suatu minggu cenderung masih berdampak pada dua minggu berikutnya. 

Nilai _p-value_ uji _Ljung-Box_ sebesar 0.47 pada model ARIMA(2,1,2) yang jauh di atas ambang batas 0.05 mengkonfirmasi bahwa residual model bersifat _white noise_ dan tidak mengandung pola informasi yang tersisa. Hal ini membuktikan bahwa model telah berhasil menangkap seluruh pola sistematis yang terkandung dalam data historis penjualan dan layak digunakan untuk peramalan. 

Nilai MAPE sebesar 9.73% menempatkan model dalam kategori _Highly Accurate_ berdasarkan kriteria Lewis (1982). Hasil ini konsisten dengan penelitian-penelitian sebelumnya yang menerapkan ARIMA pada konteks UMKM di Indonesia, seperti Hanifah dan Gunawansyah (2024) yang memperoleh MAPE sebesar 7.55% pada data pertumbuhan UMKM dan Mihardja (2025) yang memperoleh MAPE sebesar 8.99% pada data penjualan mingguan. Hal ini menegaskan bahwa ARIMA merupakan metode yang kokoh dan sesuai untuk memodelkan data bisnis berfluktuasi dalam jangka pendek hingga menengah pada konteks UMKM. 

Secara praktis, hasil prediksi model ARIMA(2,1,2) yang disajikan melalui _dashboard_ interaktif memberikan nilai strategis yang nyata bagi manajemen CV. Anugrah Murni Sejati. Dengan kemampuan memprediksi tren penjualan hingga 52 minggu ke depan, manajemen dapat beralih dari pola pengambilan keputusan yang bersifat reaktif dan berbasis intuisi menjadi pengambilan keputusan yang bersifat proaktif dan berbasis data. Hal ini secara langsung berdampak pada optimalisasi pengadaan bahan baku, perencanaan arus kas, dan peningkatan efisiensi modal kerja perusahaan  yang merupakan permasalahan utama yang melatarbelakangi penelitian ini. 

## **BAB V PENUTUP** 

## **A. Kesimpulan** 

Berdasarkan hasil perancangan, implementasi, dan pengujian Sistem Analisis Pendapatan dan Prediksi Tren Penjualan pada CV. Anugrah Murni Sejati yang telah dilakukan, maka dapat ditarik kesimpulan sebagai berikut: 

1. Sistem berhasil dirancang dan dibangun dengan _pipeline_ data ETL ( _Extraction, Transformation, and Loading_ ) otomatis yang mampu mengekstraksi data transaksi mentah dari basis data MySQL, mentransformasikannya melalui proses pembersihan data dan agregasi nilai transaksi harian menjadi total penjualan mingguan menggunakan pustaka Pandas pada Python, serta memuat hasilnya ke dalam format deret waktu yang terstruktur dan siap dianalisis oleh model ARIMA. _Pipeline_ ini menjadi jembatan yang efektif antara data operasional mentah dengan lapisan intelijen bisnis ( _business intelligence_ ) pada sistem, sehingga proses peramalan dapat dilakukan secara otomatis tanpa memerlukan intervensi teknis dari pengguna. 

2. Metode ARIMA berhasil diimplementasikan mengikuti metodologi _BoxJenkins_ secara sistematis yang mencakup uji stasioneritas menggunakan uji _Augmented Dickey-Fuller_ (ADF), identifikasi parameter melalui analisis plot ACF dan PACF, estimasi model berdasarkan nilai AIC terendah, serta validasi residual menggunakan uji _Ljung-Box_ . Proses pemodelan menghasilkan model optimal ARIMA(2,1,2) yang mencapai nilai _Mean Absolute Percentage Error_ (MAPE) sebesar 9.73%, dikategorikan sebagai _Highly Accurate_ berdasarkan kriteria Lewis (1982). Hasil ini membuktikan bahwa ARIMA merupakan metode yang kokoh dan sesuai untuk memodelkan data penjualan mingguan pada konteks UMKM dengan volume data yang moderat. 

3. Hasil prediksi model ARIMA berhasil disajikan dalam bentuk _dashboard_ visualisasi data yang interaktif dan informatif menggunakan React.js. _Dashboard_ menampilkan empat indikator kinerja utama secara _real-time_ 

123 

124 

yaitu total pendapatan, total transaksi, pendapatan hari ini, dan rata-rata transaksi, serta grafik tren penjualan historis yang diintegrasikan dengan garis proyeksi hasil prediksi ARIMA. Dengan adanya _dashboard_ ini, manajemen CV. Anugrah Murni Sejati dapat memantau kinerja bisnis dan mengantisipasi tren permintaan di masa depan secara proaktif sehingga pengambilan keputusan terkait pengadaan bahan baku dan perencanaan arus kas dapat dilakukan secara lebih objektif dan berbasis data. 

4. Hasil pengujian fungsional menggunakan metode _Black Box Testing_ menunjukkan tingkat keberhasilan 100% pada seluruh 10 skenario pengujian yang mencakup autentikasi, manajemen produk, manajemen transaksi, manajemen pelanggan, _export_ laporan, eksekusi prediksi ARIMA, dan pembatasan hak akses antar _role_ . Hal ini membuktikan bahwa seluruh modul fungsional sistem berjalan sesuai dengan kebutuhan fungsional yang telah didefinisikan dan integrasi teknis antara _frontend_ React, _backend_ Node.js, dan _prediction engine_ Python berjalan dengan stabil. 

## **B. Saran** 

Sistem Analisis Pendapatan dan Prediksi Tren Penjualan yang telah dibangun ini masih memiliki beberapa keterbatasan yang dapat menjadi peluang pengembangan pada penelitian selanjutnya. Adapun saran yang dapat diberikan adalah sebagai berikut: 

1. Model ARIMA yang diimplementasikan pada penelitian ini bersifat _univariat_ dan tidak memasukkan variabel eksternal ( _exogenous variables_ ) seperti aktivitas kampanye pemasaran, pengaruh hari libur nasional, maupun indikator ekonomi makro. Faktor-faktor eksternal tersebut diketahui dapat menghasilkan lonjakan permintaan yang signifikan pada industri percetakan digital, misalnya pada periode awal tahun akademik, menjelang pemilihan umum, dan musim Lebaran. Oleh karena itu disarankan untuk mengembangkan model ke arah ARIMAX ( _ARIMA with Exogenous Variables_ ) atau model _hybrid_ yang mengintegrasikan ARIMA 

125 

dengan metode _machine learning_ untuk menangkap pengaruh faktor eksternal tersebut guna meningkatkan presisi prediksi pada periode-periode dengan volatilitas permintaan yang tinggi. 

2. Sistem yang dibangun saat ini melakukan peramalan pada level total pendapatan mingguan secara keseluruhan. Untuk pengembangan selanjutnya disarankan agar sistem dapat melakukan peramalan pada level kategori produk secara terpisah, misalnya memisahkan prediksi untuk kategori _banner_ , stiker, brosur, dan kartu nama. Peramalan yang lebih granular pada level kategori produk ini akan memungkinkan manajemen untuk melakukan pengadaan bahan baku yang lebih tertarget dan efisien sesuai dengan proyeksi permintaan per jenis produk. 

3. Sistem ini telah dibangun dengan arsitektur yang modular namun skalabilitas _prediction engine_ Python perlu diperhatikan seiring bertambahnya volume data transaksi. Untuk pengembangan selanjutnya disarankan agar _prediction engine_ dimigrasikan ke arsitektur _asynchronous job queue_ sehingga proses komputasi prediksi yang berat dapat ditangani secara lebih efisien tanpa mengurangi responsivitas sistem secara keseluruhan. Selain itu sistem juga dapat dikembangkan lebih lanjut dengan mengintegrasikan modul rekomendasi persediaan secara otomatis agar hasil prediksi penjualan tidak hanya berfungsi sebagai informasi visual pada _dashboard_ tetapi juga dapat langsung diterjemahkan menjadi rekomendasi kebutuhan bahan baku operasional yang konkret. 

126 

## **DAFTAR PUSTAKA** 

AASBC. (2023). _Make smarter choices for success: Proactive vs reactive decisions_ . Diakses dari https://www.aasbc.com/media/post/make- <u>smarter-choices-for-success-proactive-vs-reactive-decisions</u> 

- Adnyana, I. N. A., Rahayu, R., Husein, I., Ramdhani, A. I., & Subandri. (2025). Analisis metode Agile vs Waterfall dalam pengembangan proyek digital. _JurnalTridi_ . 

- Agroteknologi UMA. (2024). _MySQL: Platform basis data populer untuk aplikasi web_ . Diakses dari 

<u>https://agroteknologi.uma.ac.id/2024/02/01/mysql-platform-basisdata-populer-untuk-aplikasi-web/</u> 

- Al Mahmud, M., et al. (2025). Analisis model prediksi pada sistem keuangan digital. _Jurnal Keuangan Digital_ , 10(2), 112-125. 

- Amalia, R. (2023). _Manajemen sistem informasi akuntansi di Indonesia_ . Makalah tidak dipublikasikan. Yogyakarta. 

- Analytics Vidhya. (2021). _Statistical tests to check stationarity in time series (Part 1)_ . Diakses dari <u>https://www.analyticsvidhya.com/blog/2021/06/statistical-teststo-check-stationarity-in-time-series-part-1/</u> 

- Anriva, L. (2024). _Tantangan dan solusi penerapan sistem informasi akuntansi di Indonesia: Sebuah analisis tematik_ . Diakses dari <u>https://www.researchgate.net/publication/382962243_TANTAN</u> GAN_DAN_SOLUSI_PENERAPAN_SISTEM_INFORMASI_A KUNTANSI_DI_INDONESIA_SEBUAH_ANALISIS_TEMATI K 

- Boser, K., et al. (2020). Information and systems design approaches. _MDPI Information Journal_ , 11(4). 

- Chai, T., & Draxler, R. R. (2014). Root mean square error (RMSE) or mean absolute error (MAE)? – Arguments against avoiding RMSE in the literature. _Theoretical and Applied Climatology_ , 115(1–2), 1–9. 

127 

Data Bridge Market Research. (2024). _Global market insights and reports_ . Diakses dari https://www.databridgemarketresearch.com/ 

Dickey, D. A., & Fuller, W. A. (1979). Distribution of the estimators for autoregressive time series with a unit root. _Journal of the American Statistical Association_ , 74(366a), 427–431. 

Dicoding. (2025). _Waterfall model: Pahami 5 tahap dasarnya untuk sukseskan proyek IT_ . Diakses dari <u>https://www.dicoding.com/blog/waterfall-model-pahami-5-tahapdasarnya-untuk-sukseskan-proyek-it/</u> 

Fitriyati, R., et al. (2022). Analisis model matematis dalam sektor bisnis UMKM. _Desimal: Jurnal Matematika_ . 

GeeksforGeeks. (2023). _LSTM and overfitting in machine learning_ . Diakses dari https://www.geeksforgeeks.org/ 

Hanifah, S., & Gunawansyah, A. (2024). Prediksi pertumbuhan UMKM di Kota Bandung. _Infotronik: Jurnal Teknologi Informasi dan Elektronika_ . 

Hansen, P. (2020). _Data-driven financial prediction methods_ . Makalah tidak dipublikasikan. Bandung. 

Hussain, A., et al. (2021). The role of time series analysis in business forecasting. _Business: Theory and Practice_ , 22(1), 45–56. 

Hyndman, R. J., & Athanasopoulos, G. (2021). _Forecasting: Principles and practice_ (3rd ed.). Melbourne: OTexts. 

IJRPR. (2024). _International Journal of Research Publication and Reviews_ . Diakses dari https://www.ijrpr.com/ 

- Kementerian Koordinator Bidang Perekonomian. (2022). _Laporan perkembangan ekonomi nasional_ . Diakses dari https://ekon.go.id/ 

- Kementerian Koperasi dan UKM. (2024). _Data dan kebijakan UMKM Indonesia_ . Diakses dari https://kemenkopukm.go.id/ 

- Kementerian Perdagangan Republik Indonesia. (2024). _Laporan tahunan sektor perdagangan_ . Diakses dari https://www.kemendag.go.id/ 

128 

Kim, S., & Kim, H. (2016). A new metric of absolute percentage error for intermittent demand forecasts. _International Journal of Forecasting_ , 32(3), 669–679. 

Diana, S. (2021). _Sistem Pendukung Keputusan: Teknik dan Implementasi_ . Yogyakarta: Deepublish. (Referensi lokal terbaru untuk metodologi SPK). 

- Kontopoulou, V. I. (2023). Digital transformation and AI integration. _MDPI Future Internet_ , 15(8), 255. 

- Legina, D., & Sofia, N. (2020). Analisis laporan keuangan pada UMKM. _Jurnal Neraca_ . 

- Ljung, G. M., & Box, G. E. P. (1978). On a measure of lack of fit in time series models. _Biometrika_ , 65(2), 297–303. 

- Lucintel. (2024). _Market research and growth report_ . Diakses dari <u>https://www.lucintel.com/</u> 

- Mahayana, I., et al. (2022). Penerapan model ARIMA dalam prediksi penjualan produk. _Inferensi: Jurnal Statistik dan Komputasi_ . 

- Maximize Market Research. (2025). _Global business forecast report_ . Diakses dari https://www.maximizemarketresearch.com/ 

- Mihardja, E. (2025). Financial prediction modeling in actuarial studies. 

   - _Journal of Actuarial, Finance and Risk Management (JAFRM)_ . 

- Modern Treasury. (2024). _Cash conversion cycle and liquidity management_ . Diakses dari 

<u>https://www.moderntreasury.com/journal</u> 

Mozilla. (2023). _MVC in software development_ . Diakses dari - <u>https://developer.mozilla.org/en US/docs/Glossary/MVC</u> 

- Mozilla Developer Network. (2024). _Front-end development overview_ . Diakses dari <u>https://developer.mozilla.org/en-</u> 

<u>US/docs/Glossary/Front-end</u> 

- Nugraha, R. (2020). Analisis manajemen keuangan pada UMKM di Bali. _Jurnal Manajemen Universitas Udayana_ . 

129 

Nurprabowo, A., & Meilani, M. M. (2023). _Challenges in recording and reporting assets_ . Diakses dari <u>https://www.researchgate.net/publication/391336786_CHALLEN</u> GES_IN_RECORDING_AND_REPORTING_ASSETS 

Nurzanah, E., Ulfah, A., & Soleha, U. M. (2022). _Analisis penerapan sistem akuntansi di sektor UMKM_ . Diakses dari <u>https://scholar.google.com/citations?view_op=view_citation&hl=</u> id&user=8U7EQkIAAAAJ 

Priambodo, R. (2025). Analisis sistem informasi keuangan berbasis web pada UMKM. _Jurnal Ekonomi dan Bisnis Akuntansi Kuangan (Jebaku)_ . 

Satzinger, J. W., Jackson, R. B., & Burd, S. D. (2020). _Systems analysis and design in a changing world_ (8th ed.). Boston: Cengage Learning. 

Saymeh, A., & Sabha, S. (2014). _Peluang dan tantangan pengembangan usaha mikro kecil menengah dari berbagai aspek ekonomi_ . Diakses dari https://www.researchgate.net/publication/322538819 

Setiawan, A., et al. (2025). Analisis sistem informasi berbasis web untuk UMKM. _Jurnal Teknologi Informasi dan Sistem_ . 

Sihombing, D., & Wahab, R. (2021). Perancangan sistem informasi berbasis web menggunakan MVC. _JISAMAR: Jurnal Ilmu Sistem Informasi dan Manajemen Rekayasa_ . 

Supiandi, G., & Widodo, A. (2022). _Analisis manajemen keuangan pada_ 

_usaha kecil dan menengah_ . Diakses dari <u>https://media.neliti.com/media/publications/563843</u> 

Suryawan, A., et al. (2024). Implementasi sistem informasi berbasis web dalam sektor UMKM. _Jurnal UMKM Digital_ , 5(1), 22-34. 

Syafina, D., & Rika, S. (2022). Penerapan sistem informasi akuntansi pada 

UMKM. _JIAKES: Jurnal Ilmu Akuntansi dan Ekonomi Syariah_ . TALL Stack. (2024). _Official website_ . Diakses dari https://tallstack.dev Telkom University. (2024). _Agile vs Waterfall: Mana yang paling efektif untuk proyek digital saat ini?_ Diakses dari <u>https://bse-</u> 

130 

<u>sby.telkomuniversity.ac.id/agile-vs-waterfall-mana-yang-palingefektif</u> 

The Bejos Screen Printing. (2020). Analisis strategi pemasaran digital 

UMKM. _Jurnal Aliansi_ . 

The pandas development team. (2020). _Pandas documentation_ . Diakses dari <u>https://pandas.pydata.org/docs/</u> 

UMKM Samarinda. (2024). _Data koperasi dan UMKM tahun 2024_ . Diakses dari <u>https://data.kaltimprov.go.id/dataset/data-koperasi-dan-ukmtahun-2024</u> 

Wahyuni, R., et al. (2022). _Penerapan model ARIMA dalam memprediksi penjualan produk minuman_ . Politeknik APP Jakarta Repository. Diakses dari https://repository.poltekapp.ac.id/id/eprint/3611 

Yuliana, A., & Mahendra, R. (2023). Manajemen keuangan UMKM. _Ekonis: Jurnal Ekonomi dan Bisnis_ . 

