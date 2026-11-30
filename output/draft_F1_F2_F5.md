# Draf isi proposal — F.1, F.2, F.5

Semua angka di bawah berasal dari eksekusi `notebooks/01_pipeline_eda_outlier.ipynb` pada berkas `StressLevelDataset.csv` yang diunduh 30 November 2026.

---

## F.1. Sumber dan Deskripsi Data

Data yang digunakan pada project ini adalah data sekunder publik yang diperoleh dari platform Kaggle dengan judul *Student Stress Factors: A Comprehensive Analysis*, dipublikasikan oleh pengguna bernama **rxnach** pada tahun 2023 dan dapat diakses melalui tautan https://www.kaggle.com/datasets/rxnach/student-stress-factors-a-comprehensive-analysis [6]. Data diunduh pada 30 November 2026 menggunakan pustaka `kagglehub` sehingga diperoleh versi terbaru (versi 1) dari dataset tersebut. Dataset terdiri atas satu berkas tunggal berformat CSV bernama `StressLevelDataset.csv` berukuran ±48 KB tanpa berkas pendamping, sehingga seluruh informasi yang dianalisis bersumber dari satu tabel yang sama.

Secara struktural, dataset memuat **1.100 observasi (baris)** dan **21 kolom** yang terbagi menjadi **20 variabel prediktor (fitur)** dan **1 variabel target** bernama `stress_level`. Setiap baris merepresentasikan satu responden mahasiswa, sedangkan setiap kolom prediktor merepresentasikan satu indikator kondisi psikologis, fisiologis, lingkungan, akademik, atau sosial yang dialami responden. Pemeriksaan awal menunjukkan bahwa dataset **tidak memiliki nilai hilang (missing value)**, **tidak memiliki baris duplikat**, dan **tidak memiliki kolom konstan**, sehingga seluruh 1.100 observasi dapat digunakan tanpa proses penyaringan maupun imputasi.

Variabel target `stress_level` merupakan label kategorik dengan **tiga tingkat stres** yang tersusun secara ordinal, yaitu 0 (rendah), 1 (sedang), dan 2 (tinggi). Distribusi ketiga kelas tersebut **hampir seimbang**, dengan rincian 373 observasi (33,9%) pada kelas 0, 358 observasi (32,5%) pada kelas 1, dan 369 observasi (33,5%) pada kelas 2. Rasio antara kelas terbesar dan terkecil hanya sebesar 1,04 : 1. Kondisi ini menguntungkan karena model klasifikasi tidak akan bias terhadap kelas mayoritas, sehingga teknik penyeimbangan data seperti *oversampling*, *undersampling*, atau SMOTE tidak diperlukan, dan nilai akurasi dapat dibandingkan secara langsung dengan metrik *macro-average* Precision, Recall, serta F1-Score.

Dari sisi skala pengukuran, sebagian besar fitur merupakan **skala ordinal diskret 0–5** dengan enam nilai unik yang merepresentasikan tingkat intensitas (misalnya `noise_level` 0–5, `study_load` 0–5, `bullying` 0–5). Beberapa fitur memiliki rentang yang lebih lebar, yaitu `anxiety_level` (0–21), `depression` (0–27), dan `self_esteem` (0–30), sementara `mental_health_history` bersifat biner (0/1), `blood_pressure` berskala ordinal 1–3, dan `social_support` berskala ordinal 0–3. Perbedaan rentang antar fitur ini menjadi pertimbangan penting pada tahap standardisasi. Ke-20 fitur prediktor dikelompokkan ke dalam lima dimensi, yaitu psikologis, fisiologis, lingkungan, akademik, dan sosial, masing-masing sebanyak empat fitur. Metadata lengkap seluruh variabel disajikan pada Tabel 2.

**Tabel 2. Metadata seluruh variabel pada dataset Student Stress Factors**

| No | Fitur | Dimensi | Deskripsi | Tipe dan rentang |
|---|---|---|---|---|
| 1 | `anxiety_level` | Psikologis | Tingkat kecemasan yang dirasakan responden | Ordinal, 0–21 (22 nilai) |
| 2 | `self_esteem` | Psikologis | Tingkat harga diri responden | Ordinal, 0–30 (31 nilai) |
| 3 | `mental_health_history` | Psikologis | Riwayat gangguan kesehatan mental (0 = tidak ada, 1 = ada) | Biner, 0–1 |
| 4 | `depression` | Psikologis | Tingkat gejala depresi yang dialami responden | Ordinal, 0–27 (28 nilai) |
| 5 | `headache` | Fisiologis | Intensitas keluhan sakit kepala | Ordinal, 0–5 (6 nilai) |
| 6 | `blood_pressure` | Fisiologis | Kategori tekanan darah responden | Ordinal, 1–3 (3 kategori) |
| 7 | `sleep_quality` | Fisiologis | Kualitas tidur responden | Ordinal, 0–5 (6 nilai) |
| 8 | `breathing_problem` | Fisiologis | Intensitas keluhan gangguan pernapasan | Ordinal, 0–5 (6 nilai) |
| 9 | `noise_level` | Lingkungan | Tingkat kebisingan lingkungan tempat tinggal | Ordinal, 0–5 (6 nilai) |
| 10 | `living_conditions` | Lingkungan | Kondisi tempat tinggal responden | Ordinal, 0–5 (6 nilai) |
| 11 | `safety` | Lingkungan | Rasa aman terhadap lingkungan sekitar | Ordinal, 0–5 (6 nilai) |
| 12 | `basic_needs` | Lingkungan | Tingkat keterpenuhan kebutuhan dasar | Ordinal, 0–5 (6 nilai) |
| 13 | `academic_performance` | Akademik | Tingkat performa akademik responden | Ordinal, 0–5 (6 nilai) |
| 14 | `study_load` | Akademik | Beban studi yang dirasakan | Ordinal, 0–5 (6 nilai) |
| 15 | `teacher_student_relationship` | Akademik | Kualitas hubungan dengan dosen atau guru | Ordinal, 0–5 (6 nilai) |
| 16 | `future_career_concerns` | Akademik | Tingkat kekhawatiran terhadap karier masa depan | Ordinal, 0–5 (6 nilai) |
| 17 | `social_support` | Sosial | Dukungan sosial yang diterima responden | Ordinal, 0–3 (4 nilai) |
| 18 | `peer_pressure` | Sosial | Tekanan yang berasal dari teman sebaya | Ordinal, 0–5 (6 nilai) |
| 19 | `extracurricular_activities` | Sosial | Tingkat keterlibatan dalam kegiatan ekstrakurikuler | Ordinal, 0–5 (6 nilai) |
| 20 | `bullying` | Sosial | Pengalaman menjadi korban perundungan | Ordinal, 0–5 (6 nilai) |
| 21 | `stress_level` | **Target** | Tingkat stres (0 = rendah, 1 = sedang, 2 = tinggi) | Ordinal, 0–2 (3 kelas) |

Perlu ditegaskan bahwa dataset pada Kaggle **tidak menyertakan data dictionary resmi** berupa berkas terpisah. Deskripsi pada Tabel 2 disusun berdasarkan nama variabel dan diverifikasi terhadap rentang serta jumlah nilai unik yang benar-benar muncul pada data, sehingga konsisten dengan isi berkas. Namun, definisi operasional rinci untuk setiap skor, seperti instrumen kuesioner yang digunakan, arti tiap titik skala, serta batas kategori pada `blood_pressure`, tidak didokumentasikan oleh penyedia data. Keterbatasan ini perlu dinyatakan karena memengaruhi kedalaman interpretasi hasil, khususnya pada analisis *feature importance* yang akan dilakukan pada tahap pemodelan.

Berkas data yang digunakan tidak memuat informasi identitas personal seperti nama, nomor induk mahasiswa, alamat, maupun lokasi institusi, sehingga tidak terdapat risiko pelanggaran privasi individu pada tahap analisis. Dataset dipublikasikan secara terbuka untuk keperluan penelitian dan pembelajaran; namun demikian, lisensi penggunaan tidak dicantumkan secara eksplisit pada berkas unduhan sehingga perlu diverifikasi pada halaman resmi Kaggle sebelum hasil analisis dipublikasikan lebih lanjut. Dataset juga tidak mencantumkan periode pengumpulan data, jumlah populasi asal, maupun metode *sampling* yang digunakan, sehingga kedua hal tersebut tidak dapat dijelaskan lebih rinci pada laporan ini.

---

## F.2. Eksplorasi dan Persiapan Data

### F.2.1 Pemeriksaan Kualitas Data

Tahap pertama yang dilakukan adalah pemeriksaan kualitas data untuk memastikan bahwa dataset layak dianalisis sebelum masuk ke tahap pemodelan. Pemeriksaan mencakup keberadaan nilai hilang, baris duplikat, kolom konstan, kesesuaian tipe data, serta kesesuaian rentang nilai dengan instrumen pengukuran. Hasil pemeriksaan dirangkum pada Tabel 3.

**Tabel 3. Hasil pemeriksaan kualitas data**

| Aspek yang diperiksa | Hasil | Tindakan |
|---|---|---|
| Nilai hilang (*missing value*) | 0 sel dari 23.100 sel (0%) | Tidak diperlukan imputasi |
| Baris duplikat | 0 baris | Tidak diperlukan penghapusan |
| Kolom konstan | 0 kolom | Seluruh fitur dipertahankan |
| Tipe data | Seluruh 21 kolom bertipe numerik | Tidak diperlukan *encoding* |
| Rentang nilai | Seluruh nilai berada dalam batas instrumen | Tidak ditemukan nilai mustahil |
| Distribusi kelas target | 373 / 358 / 369 (seimbang) | Tidak diperlukan *resampling* |

Karena seluruh kolom telah bertipe numerik dan tidak ada variabel kategorik berskala nominal, tahap *one-hot encoding* maupun *label encoding* tidak diperlukan. Dengan demikian, dataset dapat langsung digunakan pada tahap eksplorasi dan pemodelan tanpa proses pembersihan yang bersifat destruktif.

### F.2.2 Statistik Deskriptif dan Bentuk Distribusi

Eksplorasi dilanjutkan dengan penghitungan statistik deskriptif untuk mengetahui pusat, sebaran, dan bentuk distribusi setiap fitur. Seluruh fitur memiliki nilai kemiringan (*skewness*) yang sangat kecil, yaitu berada pada rentang **−0,40 hingga +0,27**. Nilai `self_esteem` memiliki kemiringan paling negatif (−0,40), sedangkan `headache` memiliki kemiringan paling positif (+0,27). Karena seluruh nilai |skewness| berada di bawah 0,5, distribusi setiap fitur dapat dikategorikan **mendekati simetris** dan nilai rata-rata relatif berdekatan dengan median.

Implikasi dari temuan ini adalah **transformasi untuk mereduksi kemiringan distribusi**, seperti transformasi logaritma, akar kuadrat, atau Box–Cox, **tidak diperlukan**. Selain itu, tidak ditemukan fitur dengan distribusi berekor panjang yang berpotensi mendominasi proses pelatihan model, sehingga standardisasi (z-score) sudah memadai untuk menyetarakan skala antar fitur.

### F.2.3 Distribusi Target dan Pola Korelasi Antar Fitur

Sebagaimana telah dijelaskan pada F.1, distribusi variabel target `stress_level` bersifat seimbang sehingga tidak memerlukan penanganan khusus. Eksplorasi korelasi dilakukan dengan menghitung koefisien korelasi Pearson antara setiap fitur numerik dan variabel target. Lima fitur dengan korelasi absolut tertinggi adalah `self_esteem` (**−0,756**), `bullying` (**+0,751**), `sleep_quality` (**−0,749**), `future_career_concerns` (**+0,743**), dan `anxiety_level` (**+0,737**). Tanda negatif pada `self_esteem`, `sleep_quality`, dan `academic_performance` menunjukkan bahwa semakin tinggi nilai fitur tersebut, semakin rendah tingkat stres yang dialami, sedangkan tanda positif pada `bullying`, `anxiety_level`, dan `depression` menunjukkan hubungan yang searah dengan peningkatan tingkat stres.

Selain korelasi terhadap target, pemeriksaan juga dilakukan terhadap korelasi antar fitur prediktor. Ditemukan **tujuh pasang fitur dengan |r| > 0,7**, yaitu `anxiety_level`–`sleep_quality` (0,710), `anxiety_level`–`future_career_concerns` (0,717), `anxiety_level`–`bullying` (0,710), `self_esteem`–`future_career_concerns` (0,713), `depression`–`future_career_concerns` (0,707), `blood_pressure`–`social_support` (0,753), serta `future_career_concerns`–`bullying` (0,711). Temuan ini mengindikasikan adanya **multikolinearitas** antar prediktor. Konsekuensinya, model Logistic Regression yang sensitif terhadap korelasi antar prediktor berpotensi menghasilkan koefisien yang tidak stabil, sehingga standardisasi fitur dan regularisasi L2 (*ridge*) perlu diterapkan. Sebaliknya, Random Forest relatif tidak terganggu oleh multikolinearitas karena mekanisme pemilihan subset fitur secara acak pada setiap percabangan.

### F.2.4 Deteksi dan Penanganan Outlier

Deteksi outlier dilakukan menggunakan tiga pendekatan yang saling melengkapi, yaitu metode **Interquartile Range (IQR) dengan pengali 1,5**, metode **z-score dengan ambang |z| > 3**, dan metode **jarak Mahalanobis** untuk mendeteksi outlier multivariat dengan ambang χ²₀,₉₇₅ sebesar 83,1. Hasil ketiga pendekatan dirangkum pada Tabel 4.

**Tabel 4. Hasil deteksi outlier dengan tiga pendekatan**

| Pendekatan | Kriteria | Jumlah temuan | Sebaran |
|---|---|---|---|
| IQR 1,5× | Di luar Q1 − 1,5·IQR atau Q3 + 1,5·IQR | 400 sel pada 3 kolom | `noise_level` 173 (15,7%), `study_load` 165 (15,0%), `living_conditions` 62 (5,6%) |
| Z-score | \|z\| > 3 pada minimal satu fitur | 0 baris | Tidak ada |
| Mahalanobis | d² > 34,17 (χ²₀,₉₇₅; 20 derajat bebas) | 200 baris (18,2%) | Merata: 73 baris kelas 0, 58 baris kelas 1, 69 baris kelas 2 |

Hasil deteksi univariat menunjukkan bahwa hanya tiga kolom yang memiliki nilai di luar pagar IQR, sedangkan 17 kolom lainnya tidak memiliki outlier sama sekali. Hal ini terjadi karena sebagian besar fitur berskala ordinal pendek (0–5) sehingga rentang antar kuartilnya melebar dan pagar IQR menjadi sangat lebar. Sebaliknya, metode z-score tidak menemukan satu pun observasi ekstrem, yang konsisten dengan nilai skewness yang kecil pada F.2.2. Metode Mahalanobis menandai 200 observasi (18,2%) yang menyimpang secara multivariat, namun sebarannya hampir merata pada ketiga kelas (73, 58, dan 69 baris) sehingga tidak menunjukkan pola yang terkait dengan tingkat stres tertentu. Tingginya proporsi tersebut merupakan konsekuensi wajar dari adanya multikolinearitas antar fitur, yang membuat matriks kovarians mendekati singular dan jarak Mahalanobis membesar secara sistematis.

Berdasarkan hasil tersebut, **outlier diputuskan untuk dipertahankan (tidak dihapus dan tidak di-*winsorize*)** dengan tiga pertimbangan. Pertama, seluruh fitur berskala ordinal dan tidak ada nilai yang berada di luar batas instrumen, sehingga nilai ekstrem yang terdeteksi merupakan **kategori ujung yang sah**, bukan kesalahan pencatatan. Kedua, flag IQR pada `noise_level` dan `study_load` justru **berkorelasi kuat dengan kelas target**: 213 dari 369 observasi kelas 2 (57,7%) memiliki setidaknya satu nilai ekstrem, dibandingkan hanya 14,2% pada kelas 0 dan 11,5% pada kelas 1. Dengan demikian, menghapus observasi tersebut berarti menghilangkan justru pola yang paling informatif untuk membedakan tingkat stres tinggi. Ketiga, penghapusan 400 sel atau 200 baris berisiko mengubah distribusi kelas yang saat ini sudah seimbang.

Sebagai konsekuensi dari keputusan tersebut, **standardisasi z-score** diterapkan agar fitur dengan rentang besar seperti `self_esteem` (0–30) dan `depression` (0–27) tidak mendominasi fitur berskala 0–5, khususnya pada SVM dan Logistic Regression yang sensitif terhadap skala. Selain itu, evaluasi model akan menggunakan **metrik rata-rata makro (*macro-average*)** agar performa pada setiap kelas dinilai secara setara.

### F.2.5 Tahapan Persiapan Data yang Diterapkan

Berdasarkan seluruh temuan di atas, tahapan persiapan data yang akan diterapkan pada project ini adalah sebagai berikut.

1. **Pemisahan fitur dan target**: 20 kolom prediktor dipisahkan dari kolom `stress_level` sebagai variabel target.
2. **Pembagian data**: dataset dibagi menjadi data latih (80%, 880 observasi) dan data uji (20%, 220 observasi) menggunakan *stratified random sampling* dengan `random_state = 42` agar proporsi ketiga kelas tetap terjaga pada kedua bagian.
3. **Standardisasi z-score**: diterapkan pada SVM dan Logistic Regression, dengan parameter `mean` dan `standard deviation` **dihitung hanya dari data latih** kemudian diterapkan pada data uji untuk mencegah *data leakage*. Random Forest tidak memerlukan standardisasi karena berbasis pemilihan *threshold* per fitur.
4. **Validasi silang**: *5-fold stratified cross-validation* diterapkan pada data latih untuk memperoleh estimasi performa yang lebih stabil dan mengurangi ketergantungan pada satu pembagian data.
5. **Tanpa imputasi, tanpa *encoding*, tanpa *resampling*, dan tanpa penghapusan outlier**, sesuai justifikasi pada F.2.1 dan F.2.4.

Seluruh proses tersebut diimplementasikan menggunakan bahasa pemrograman Python dengan pustaka `pandas` dan `numpy` untuk manipulasi data serta `scikit-learn` untuk standardisasi, pembagian data, dan pemodelan.

### F.2.6 Catatan Keterbatasan Data

Perlu dicatat bahwa hampir seluruh fitur memiliki korelasi terhadap target pada kisaran 0,7, sementara antarfitur juga saling berkorelasi cukup tinggi secara seragam. Pola korelasi yang sangat teratur seperti ini lebih lazim ditemukan pada data hasil pembangkitan sintetis daripada data survei lapangan, yang biasanya memiliki korelasi lebih lemah dan tidak seragam. Oleh karena itu, hasil klasifikasi pada project ini perlu diposisikan sebagai **demonstrasi metodologis** penerapan algoritma klasifikasi, bukan sebagai estimasi prevalensi stres pada populasi mahasiswa sesungguhnya. Keterbatasan ini akan dibahas kembali pada bagian kesimpulan.

---

## F.5. Diagram Alir Project

Pelaksanaan project ini digambarkan sebagai flowchart dengan tiga jenis simbol, yaitu **terminator** (oval) untuk menandai awal dan akhir proses, **process** (persegi panjang) untuk tahapan pengolahan, dan **decision** (belah ketupat) untuk titik pengambilan keputusan bercabang. Alur utama terdiri atas sepuluh tahapan yang dikelompokkan ke dalam tiga fase, dengan dua titik keputusan di dalamnya.

**Fase pertama (persiapan data)** mencakup pengumpulan data dari Kaggle dan pemeriksaan kualitas data. Pada titik keputusan pertama, apabila ditemukan nilai hilang, baris duplikat, atau kolom konstan, alur bercabang ke tahap perbaikan data berupa imputasi atau penghapusan sebelum kembali ke alur utama; apabila kualitas data sudah memadai, alur berlanjut langsung ke *Exploratory Data Analysis* dan deteksi outlier. **Fase kedua (pemodelan)** diawali titik keputusan kedua: apabila outlier ditemukan, alur bercabang ke keputusan untuk mempertahankannya karena merupakan kategori ujung skala ordinal dan bukan kesalahan pengukuran, kemudian kembali ke alur utama menuju pra-pemrosesan berupa pembagian data 80:20 secara *stratified* dan standardisasi z-score. Setelah itu dilakukan pelatihan tiga algoritma klasifikasi, yaitu Random Forest, Support Vector Machine, dan Logistic Regression. **Fase ketiga (evaluasi dan interpretasi)** mencakup penghitungan metrik Accuracy, Precision, Recall, dan F1-Score melalui *5-fold cross-validation*, analisis *feature importance* untuk mengidentifikasi faktor paling dominan, serta penarikan kesimpulan dan penyusunan laporan.

Setiap tahapan bersifat berurutan dan bergantung pada hasil tahap sebelumnya; sebagai contoh, keputusan mengenai penanganan outlier menentukan konfigurasi standardisasi pada tahap pra-pemrosesan, dan hasil evaluasi menjadi dasar penarikan kesimpulan. Alur lengkap beserta kedua percabangan tersebut disajikan pada Gambar 1.

> **Sisipkan gambar:** `output/gambar1_diagram_alir.png`
>
> **Gambar 1.** Diagram alir pelaksanaan project klasifikasi tingkat stres mahasiswa.
