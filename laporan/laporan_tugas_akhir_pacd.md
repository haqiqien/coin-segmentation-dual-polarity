# Draf Lengkap Laporan Tertulis Tugas Akhir PACD (F4-1 s.d. F4-12)

> [!TIP]
> **Status Draf: 100% Lengkap (Siap Ekspor ke Google Docs → PDF).** Seluruh 12 bagian wajib (**F4-1 s.d. F4-12**), identitas resmi, tautan repository GitHub, tabel angka terverifikasi dari `hasil/`, serta seluruh **8 gambar resolusi tinggi** (`00_diagram_pipeline.png` dan `01` s.d. `07`) sudah terisi utuh. Panjang isi Bagian 1 s.d. 10 ditakar di kisaran **10 halaman** (A4, margin 2,5 cm, 11 pt, spasi 1,15, aman di rentang **6 s.d. 12 halaman**; Bagian 11 s.d. 12 di luar hitungan).

---

<!-- ======================== HALAMAN 1 (F4-1) ======================== -->

# 1. Halaman Judul dan Identitas

<div align="center">

**LAPORAN PROYEK AKHIR**  
**ANALISIS DAN PENGOLAHAN CITRA DIGITAL**

<br/>

## PENGHITUNGAN DAN ANALISIS UKURAN KOIN PADA CITRA DIGITAL: PERBANDINGAN OTSU GLOBAL THRESHOLDING, LOCAL ADAPTIVE THRESHOLDING, ADAPTIVE + SHAPE FILTERING, DAN DUAL-POLARITY ADAPTIVE + SHAPE FILTERING

*(Studi Kasus A: Penghitungan dan Pengukuran Objek)*

<br/>

**Disusun oleh:**  
**Juyus Muhammad Adinulhaq**  
NIM: `25/572923/PPA/07202`

<br/>

**Dosen Pengampu:** Dr. Raden Sumiharto, S.Si., M.Kom.  
**Program Studi:** Magister Ilmu Komputer  
**Fakultas / Universitas:** Fakultas Matematika dan Ilmu Pengetahuan Alam, Universitas Gadjah Mada  
**Semester / Tahun:** Semester 2 / 2026

</div>

---

<!-- ======================== HALAMAN 2 (F4-2 & F4-3) ======================== -->

# 2. Abstrak

Penghitungan jumlah dan pengukuran ukuran koin secara otomatis pada citra digital merupakan studi kasus klasik dalam analisis objek, tetapi penerapannya pada foto nyata kerap gagal ketika mengandalkan *global thresholding* tunggal. Faktor lingkungan seperti pencahayaan tidak merata, bayangan pemotret, *specular reflection* logam, koin dwilogam, dan latar bertekstur kasar menyebabkan metode sederhana menghasilkan banyak objek palsu atau kehilangan sebagian besar koin. Proyek ini merancang *pipeline* pengolahan citra digital klasik berbasis Python (`scikit-image`) untuk menghitung jumlah sekaligus mengukur ukuran relatif koin pada dataset publik *Coins Counting* v1 (Roboflow Universe, lisensi CC BY 4.0) yang mencakup **145 citra** dan **1.731 anotasi koin** Baht Thailand. Empat metode segmentasi progresif dibandingkan secara sistematis: **M1 (*Otsu global thresholding*)**, **M2 (*local adaptive thresholding*)**, **M3 (*adaptive* + *shape filtering*)**, dan **M4 (*dual-polarity adaptive* + *shape filtering*)** yang dirancang berdasarkan umpan balik diagnosis kegagalan polaritas tunggal M3. Evaluasi bebas *data leakage* (*hold-out* 43 citra `valid + test`) dengan *Hungarian 1-to-1 matching* menunjukkan M4 unggul konsisten dengan `F1 = 0,796` (`MAE = 3,26`) dibandingkan M1 (`F1 = 0,533`), M2 (`F1 = 0,418`), dan M3 (`F1 = 0,731`). Setelah *parameter tuning* khusus pada 60 citra latih acak (`sigma = 3,0`, `block_size = 151`, `offset = 0,03`), kinerja M4 pada *hold-out* meningkat menjadi **`F1 = 0,814`**, **`MAE = 2,79`**, `Precision = 0,902`, `Recall = 0,742`, dan `23,26%` tepat. Pada aspek pengukuran ukuran (`n = 1.166` koin terdeteksi benar), *equivalent diameter* hasil segmentasi berkorelasi sangat kuat terhadap pendekatan kotak *ground truth* (**`r = 0,9414`**, **`MAE_rel = 3,88%`**, `bias_rel = -1,40%`). Kendala tersisa berpusat pada *solidity* rendah (`21,08%`) akibat bayangan pekat dan koin dwilogam, yang membuka ruang pengembangan koreksi latar, ruang warna HSV/CIELAB, serta *Hough Circle Transform*.

**Kata kunci:** penghitungan koin, pengukuran objek, *dual-polarity adaptive thresholding*, *shape filtering*, evaluasi *hold-out*.

---

# 3. Pendahuluan

## 3.1 Latar Belakang
Penghitungan jumlah dan pengukuran dimensi objek kecil (seperti koin, biji-bijian, komponen elektronik, maupun partikel) merupakan permasalahan fundamental dalam analisis dan pengolahan citra digital. Pada lingkungan laboratorium yang terkendali dengan latar seragam dan pencahayaan merata, pemisahan objek dari latar dapat diselesaikan secara sederhana melalui *global thresholding* diikuti *connected component labeling*. Namun, pada foto dunia nyata yang diambil menggunakan kamera ponsel secara *handheld*, kondisi ideal tersebut jarang terpenuhi. Gradien pencahayaan yang tajam, bayangan tangan atau perangkat pemotret yang jatuh tepat di atas objek, *specular reflection* permukaan logam, sifat dwilogam pada koin tertentu, serta latar bertekstur seperti karpet atau serat kayu sering kali meruntuhkan asumsi *histogram bimodal*. Akibatnya, *global thresholding* gagal mendeteksi koin di area gelap, sementara *local adaptive thresholding* tanpa penyaringan cenderung memecah tekstur latar menjadi puluhan objek palsu (*false positive*).

## 3.2 Rumusan Masalah
Berdasarkan tantangan tersebut, permasalahan utama yang diselesaikan dalam proyek ini adalah bagaimana merancang *pipeline* pengolahan citra digital klasik yang andal untuk menghitung jumlah serta mengukur ukuran relatif koin pada citra foto nyata dengan latar bertekstur dan pencahayaan tidak merata, sekaligus membuktikan secara objektif kelebihan, batas kegagalan, dan efektivitas perbaikan antarvariasi metode segmentasi tanpa *data leakage*.

## 3.3 Tujuan dan Pertanyaan Analisis
Proyek ini bertujuan membangun dan mengevaluasi *pipeline* penghitungan serta pengukuran koin berbasis Python (`scikit-image`) dengan membandingkan empat metode segmentasi progresif (**M1 *Otsu global thresholding***, **M2 *Local adaptive thresholding***, **M3 *Adaptive + shape filtering***, dan **M4 *Dual-polarity adaptive + shape filtering***). Secara khusus, eksperimen dirancang untuk menjawab tiga pertanyaan analisis berikut:
1. Metode segmentasi mana yang menghasilkan performa penghitungan (`MAE`, bias, `% tepat`), deteksi (`Precision`, `Recall`, `F1`), dan akurasi pengukuran ukuran relatif terbaik pada data uji *hold-out*?
2. Bagaimana pengaruh variasi tingkat kecerahan rata-rata dan gradien kemerataan pencahayaan terhadap kinerja masing-masing metode?
3. Pada tahapan apa koin paling banyak gagal terdeteksi oleh metode polaritas tunggal (M3), sejauh mana perbaikan *dual-polarity* (M4) mengatasi kegagalan tersebut, dan keterbatasan apa yang masih tersisa?

## 3.4 Kontribusi Proyek
Kontribusi utama proyek ini mencakup: (1) perancangan *pipeline* pengolahan citra klasik yang terstruktur dan reproduksibel dari tahap akuisisi hingga evaluasi bebas *data leakage*; (2) pembuktian empiris siklus umpan balik evaluasi → perbaikan metode, di mana diagnosis kegagalan `polaritas_terang()` pada M3 melahirkan M4 *dual-polarity* yang memangkas citra gagal total dari `16` menjadi `0` dan menaikkan `F1` *hold-out* hingga `0,814`; serta (3) analisis kuantitatif pengukuran ukuran koin (*equivalent diameter*, luas, perimeter, dan bentuk) disertai pemetaan transparan seluruh kasus gagal.

---

<!-- ======================== HALAMAN 3 (F4-4) ======================== -->

# 4. Dataset

## 4.1 Sumber, Lisensi, dan Statistik Dataset
Eksperimen menggunakan dataset publik **Coins Counting Computer Vision Dataset** versi v1 (*"Roboflow Instant 1 [Eval]"*) yang dipublikasikan oleh TryAnnotation pada Roboflow Universe (dibuat 16 Desember 2025; diekspor dan diakses pada **27 November 2026**) dengan lisensi terbuka **CC BY 4.0**. *Preprocessing* bawaan dari Roboflow hanya berupa *Auto-Orient* dengan penghapusan metadata EXIF tanpa perubahan resolusi, konversi warna, ataupun augmentasi buatan.

**Tabel 1.** Statistik dataset per *split* dan peranannya dalam protokol eksperimen (*sumber: `hasil/deskripsi_dataset_per_split.csv`*).

| Split | Jumlah Citra | Total Koin (GT) | Rata-rata Koin/Citra | Min s.d. Maks Koin | Peran dalam Eksperimen |
| :--- | :---: | :---: | :---: | :---: | :--- |
| `train` | 102 | 1.224 | 12,00 | 12 s.d. 12 | Estimasi rentang luas, diagnosis penolakan, & *grid search* parameter (`60` citra acak) |
| `valid` | 29 | 339 | 11,69 | 3 s.d. 12 | Gabungan **data uji *hold-out*** (`43` citra, bebas *data leakage*) |
| `test` | 14 | 168 | 12,00 | 12 s.d. 12 | Gabungan **data uji *hold-out*** (`43` citra, bebas *data leakage*) |
| **Total** | **145** | **1.731** | **11,94** | **3 s.d. 12** | **Resolusi: 139 citra `4032×3024` & 6 citra `3024×4032` piksel (12 MP)** |

## 4.2 Karakteristik Visual dan Lima Tantangan Data
Berdasarkan inspeksi visual langsung, pemeriksaan histogram, serta ekstraksi statistik pada seluruh 145 citra (kecerahan rata-rata `0,387 ± 0,120` dengan rentang `0,150 s.d. 0,628`; kontras `0,194 ± 0,042`; gradien pencahayaan kiri ke kanan `0,103 ± 0,083` hingga `0,404`), diidentifikasi lima tantangan utama:
1. **Latar bertekstur dan bermotif kontras tinggi:** Ditemukan lima variasi latar, yaitu karpet merah gelap berpola bintik kasar (paling dominan), meja kayu berserat, kain bermotif kucing hitam putih berkontras tajam, meja gelap mengilap (*glossy*), dan kain tenun abu-abu/krem terang. Pada latar hitam putih, sebagian koin lebih terang daripada area latar di bawahnya, sedangkan koin lain pada foto yang sama justru lebih gelap daripada area latar putih.
2. **Pencahayaan tidak merata dan bayangan pemotret:** Pola nama berkas `IMG_4971` s.d. `IMG_5121` dan siluet bayangan perangkat menunjukkan pengambilan *handheld* memakai ponsel. Bayangan tangan/ponsel sering jatuh langsung menutupi koin sehingga intensitasnya turun mendekati latar.
3. **Pantulan logam dan sifat dwilogam koin:** Koin terverifikasi sebagai enam denominasi **Baht Thailand** (`0.25-Bath`: 288, `0.5-Bath`: 288, `1-Bath`: 433, `2-Bath`: 145, `5-Bath`: 288, `10-Bath`: 289). Koin perak/emas memantulkan *specular reflection*, sedangkan koin 10 Baht (`10-Bath`) bersifat dwilogam (cincin perak, inti kuningan) sehingga rentan tersegmentasi sebagian (*partial segmentation*).
4. **Variasi perspektif dan kedekatan objek:** Beberapa foto diambil agak miring sehingga proyeksi koin sedikit elips (median rasio aspek kotak GT `0,98`; persentil ke-5 s.d. ke-95 sebesar `0,76 s.d. 1,26`). Sebagian besar koin terpisah (hanya terdapat 35 pasangan kotak GT bersinggungan pada 29/145 citra) sehingga tantangan dominan bukan tumpukan koin, melainkan pemisahan koin dari tekstur latar dan bayangan.
5. **Kualitas dan keterbatasan *ground truth*:** Label asli berupa poligon segmentasi YOLOv8 dikonversi menjadi kotak pembatas rapat (*tight bounding box*). Ditemukan 1 citra validasi dengan anotasi tidak lengkap (`valid/IMG_5075`: secara visual memuat 12 koin, tetapi hanya 3 yang diberi label GT), dan seluruh dataset tidak menyertakan objek kalibrasi skala fisik (mm).

![Distribusi kecerahan rata-rata dan gradien pencahayaan dataset](../hasil/01_statistik_dataset.png)  
*Gambar 1. Distribusi kecerahan rata-rata citra (kiri) dan gradien pencahayaan kiri ke kanan (kanan) pada 145 citra dataset.*

![Contoh citra asli beserta kotak ground truth dan histogram intensitas](../hasil/02_contoh_dan_histogram.png)  
*Gambar 2. Enam contoh citra asli dengan kotak ground truth merah (atas) dan histogram intensitas grayscale masing-masing (bawah), memperlihatkan beragam latar dan sebaran intensitas non-bimodal.*

---

<!-- ======================== HALAMAN 4 s.d. 5 (F4-5 & F4-6) ======================== -->

# 5. Metodologi

## 5.1 Arsitektur *Pipeline* Pengolahan Citra
Rancangan sistem mengikuti enam komponen wajib *pipeline* pengolahan citra digital dengan siklus umpan balik evaluasi menuju perbaikan metode, sebagaimana ditunjukkan pada Gambar 3.

![Diagram Alir Pipeline Pengolahan Citra Digital M1 sampai M4](../hasil/00_diagram_pipeline.png)  
*Gambar 3. Diagram alir pipeline pengolahan citra (6 komponen wajib panduan, jalur pencegahan data leakage split train vs hold-out, serta umpan balik diagnosis M3 ke M4 Dual-Polarity).*

## 5.2 Tahap *Preprocessing* dan Pembersihan Morfologi
1. **Pengecilan ukuran (*resizing*):** Setiap citra beresolusi 12 MP diperkecil secara proporsional sehingga sisi terpanjang bernilai `MAX_SIDE = 800 px` (menghasilkan `800×600` atau `600×800 px`) menggunakan interpolasi anti-aliasing `PIL.Image` (`Resampling.LANCZOS`). Langkah ini menstandarkan skala ukuran elemen struktur morfologi sekaligus mempercepat waktu komputasi secara signifikan.
2. **Konversi *grayscale* dan *Gaussian blur*:** Citra RGB diubah ke intensitas tunggal rentang `[0, 1]`, lalu dihaluskan dengan *Gaussian blur* (`sigma = 1,5` bawaan) guna meredam tekstur halus dan ukiran permukaan koin agar *mask* segmentasi tidak berlubang.
3. **Deteksi polaritas otomatis (untuk M1 s.d. M3):** Karena dataset mencakup latar gelap maupun terang, polaritas objek diperkirakan otomatis melalui perbandingan median piksel tepi citra terhadap rata-rata intensitas seluruh citra (`polaritas_terang = median(tepi) < mean(blur)`).
4. **Pembersihan morfologi:** Setiap *mask* biner diproses berurutan melalui *morphological opening* (elemen struktur cakram `r = 3 px`) untuk memutus serabut *noise* tipis, *fill holes* (`binary_fill_holes`) untuk menutup lubang pantulan di dalam koin, serta pembuangan serpihan kecil di bawah batas mutlak (`0,05%` luas citra) dan batas relatif (`0,3 ×` luas median objek bila terdapat ≥ 3 komponen). Koin yang menyentuh tepi citra tetap dipertahankan karena kotak GT juga mencakupnya.

## 5.3 Perbandingan Empat Metode Segmentasi Progresif (M1 s.d. M4)
Empat metode inti disusun sebagai rantai sebab akibat, di mana tiap metode dirancang untuk menjawab keterbatasan utama metode sebelumnya (Tabel 2).

**Tabel 2.** Ringkasan mekanisme, parameter utama, dan rasionalitas pemilihan metode M1 s.d. M4.

| Kode | Metode | Mekanisme Inti & Parameter Bawaan | Masalah yang Dijawab / Karakteristik |
| :--- | :--- | :--- | :--- |
| **M1** | Otsu Global Thresholding | *Global thresholding* tunggal (Otsu, 1979) pada citra ter-blur + pembersihan morfologi | *Baseline* klasik; sensitif terhadap gradien pencahayaan dan bayangan |
| **M2** | Local Adaptive Thresholding | `threshold_local` metode Gaussian (`block_size = 151 px`, `offset = 0,03`) + pembersihan morfologi | Menjawab kelemahan M1 terhadap pencahayaan tak rata (*recall* naik), namun latar bertekstur ikut tersegmentasi |
| **M3** | Adaptive + Shape Filtering | M2 diikuti *shape filtering* berbasis luas (`855 s.d. 21.947 px²`), `solidity ≥ 0,85`, dan `eccentricity ≤ 0,90` | Menjawab lonjakan *false positive* M2 (*precision* naik tajam), namun bergantung pada ketepatan polaritas tunggal |
| **M4** | Dual-Polarity Adaptive + Shape Filtering | Menjalankan *local thresholding* + pembersihan + *shape filtering* pada kedua polaritas (`blur > loc + offset` dan `blur < loc - offset`), lalu menggabungkan kandidat terurut dari *solidity* tertinggi dengan penolakan duplikat bila tumpang tindih (`overlap > 0,30`) | **Umpan balik diagnosis M3:** mengatasi kegagalan `polaritas_terang()` akibat bayangan dan latar berkontras ganda tanpa menambah parameter latih baru |

**Pencegahan *data leakage*:** Batas luas *shape filtering* (`A_MIN = 855 px²`, `A_MAX = 21.947 px²`) diestimasi semata-mata dari distribusi diameter kotak GT pada split **`train`** (`102` citra; persentil ke-2 s.d. ke-98 sebesar `47 s.d. 129 px` diberi margin ±30% menjadi luas lingkaran ekivalen), tanpa melibatkan split `valid` maupun `test`.

**Variasi pembanding lain yang diuji tetapi tidak dipertahankan:** Pada tahap eksplorasi awal, tiga variasi lain turut diuji pada himpunan *hold-out* 43 citra: (a) *Adaptive + Watershed* (`MAE = 67,07`, `Precision = 0,125`, `F1 = 0,217`), yang gagal parah karena menerapkan pemisahan *watershed* pada *mask* yang masih dipenuhi tekstur latar memicu *over-segmentation* masif, padahal koin pada dataset ini jarang bersentuhan; (b) *Otsu + shape filtering* (`F1 = 0,574`); serta (c) *M3 + morphological closing* (`F1 = 0,691`). Ketiganya tidak melampaui kinerja M3 (`F1 = 0,731`) sehingga tidak dimasukkan ke empat metode utama agar analisis tetap tajam dan proporsional.

## 5.4 Ekstraksi Fitur, Pengukuran Objek, dan Metrik Evaluasi
Untuk setiap komponen hasil segmentasi, `regionprops` mengekstraksi luas $A$ (`px²`), *equivalent diameter* $d_{\text{pred}} = \sqrt{4A/\pi}$ (`px`), perimeter (`px`), *solidity* ($A / A_{\text{convex}}$), *eccentricity*, dan *centroid*. Karena `144` dari `145` citra berisi tepat `12` koin, evaluasi jumlah semata (`MAE`, bias, `% tepat`) berpotensi menipu ketika objek palsu secara kebetulan menutupi koin yang terlewat. Oleh karena itu, deteksi dinilai melalui *Hungarian 1-to-1 matching* (`linear_sum_assignment`) antara *centroid* prediksi dan pusat kotak GT dengan syarat jarak Euclidean ≤ setengah sisi terpendek kotak GT. Dari pencocokan tersebut dihitung:

$$\text{Precision} = \frac{TP}{TP + FP}, \qquad \text{Recall} = \frac{TP}{TP + FN}, \qquad F_1 = \frac{2 \cdot \text{Precision} \cdot \text{Recall}}{\text{Precision} + \text{Recall}}$$

Akurasi pengukuran ukuran pada seluruh objek terdeteksi benar ($TP$) diukur menggunakan korelasi Pearson $r$, *relative error* rata-rata absolut $\text{MAE}_{\text{rel}} = \frac{1}{n}\sum |d_{\text{pred}} - d_{\text{gt}}| / d_{\text{gt}}$, serta bias relatif terhadap diameter pendekatan kotak GT ($d_{\text{gt}} = (w + h)/2$).

---

# 6. Implementasi

## 6.1 Perangkat Lunak dan Lingkungan Eksekusi
Seluruh *pipeline* diimplementasikan dalam satu notebook final reproduksibel [koin_counting_ramping.ipynb](../koin_counting_ramping.ipynb) (`31` sel, `16` sel kode terverifikasi *Restart & Run All* tanpa galat) dengan mekanisme deteksi otomatis lingkungan lokal maupun Google Colab. Pustaka Python yang digunakan meliputi `scikit-image 0.26.0` (segmentasi, morfologi, `regionprops`), `scipy 1.18.1` (`binary_fill_holes`, *Hungarian matching*), `numpy 2.4.4`, `pandas 3.0.3`, `matplotlib 3.11.2`, dan `Pillow` (pembacaan serta pengecilan citra cepat). Dua versi eksperimen terdahulu diarsipkan terpisah di folder `arsip/` agar struktur proyek tetap bersih.

## 6.2 Langkah Eksperimen dan *Parameter Tuning* M4
Eksperimen dijalankan melalui empat tahap berurutan:
1. **Evaluasi menyeluruh (`145` citra):** Memproses seluruh citra untuk M1 s.d. M4 pada parameter bawaan (`sigma = 1,5`, `block_size = 151`, `offset = 0,03`) guna memperoleh gambaran global, tabel per kondisi kecerahan & pencahayaan, serta ekstraksi fitur ukuran M4.
2. **Diagnosis kegagalan polaritas dan penolakan per koin:** Menganalisis pengaruh `polaritas_terang()` pada seluruh 145 citra serta memeriksa nasib tiap koin GT pada split `train` (`1.224` koin) untuk M3 dan M4.
3. ***Parameter tuning* (*grid search*) khusus latih (`60` citra acak, `seed = 0`):** Menguji `24` kombinasi parameter M4 (`sigma ∈ {1,5; 3,0}`, `block_size ∈ {101, 151, 201, 301}`, `offset ∈ {0,03; 0,05; 0,07}`) dengan aturan pengaman *anti-overfitting* `MARGIN = 0,02` (parameter bawaan hanya diganti bila `F1` latih meningkat minimal `0,02`). Hasil *grid search* menunjukkan parameter bawaan mencapai `F1 latih = 0,782` (`MAE = 3,18`), sedangkan kombinasi terbaik **`sigma = 3,0`, `block_size = 151`, `offset = 0,03`** mencapai **`F1 latih = 0,805`** (`MAE = 2,95`; selisih **`+0,023 ≥ 0,02`**), sehingga diputuskan mengganti parameter untuk pengujian *hold-out*.
4. **Evaluasi final *hold-out* (`43` citra `valid + test`) & Sel Demo Cepat:** Menguji seluruh M1 s.d. M4 dan M4 hasil *parameter tuning* sekali pada himpunan *hold-out*, dilengkapi Cell 29 (*Demo Cepat 2 Citra*, berjalan ~7 detik) untuk kebutuhan demonstrasi langsung pada video laporan.

---

<!-- ======================== HALAMAN 6 s.d. 7 (F4-7) ======================== -->

# 7. Hasil

## 7.1 Visualisasi Perbandingan Segmentasi M1 s.d. M4
Gambar 4 menampilkan hasil segmentasi keempat metode pada tiga kondisi latar yang kontras: karpet merah gelap (baris atas), meja kayu berserat (tengah), dan kain tenun terang dengan bayangan tangan (bawah). Pada latar meja kayu, M1 (*Otsu global thresholding*) menggabungkan sebagian serat kayu menjadi kontur tak beraturan, sementara M2 (*local adaptive thresholding*) mendeteksi seluruh koin namun memecah latar karpet dan serat kayu menjadi `60 s.d. 65` objek palsu. *Shape filtering* pada M3 dan M4 langsung menghilangkan hampir seluruh *noise* latar hingga menghasilkan deteksi tepat `12/12` pada meja kayu dan `10/12` pada karpet gelap. Pada kain terang berbayangan (baris bawah), koin yang tertutup bayangan pekat tetap menjadi tantangan bagi seluruh metode, memperlihatkan batas *local thresholding*.

![Perbandingan segmentasi M1 sampai M4 pada tiga variasi latar](../hasil/03_perbandingan_segmentasi.png)  
*Gambar 4. Perbandingan visual hasil segmentasi M1 s.d. M4 (kontur kuning) terhadap citra asli (GT = 12) pada tiga latar berbeda.*

## 7.2 Performa Penghitungan dan Deteksi Objek
Hasil utama proyek dilaporkan pada himpunan uji ***hold-out* (`43` citra `valid + test`)** yang tidak pernah digunakan untuk estimasi rentang luas maupun *parameter tuning* (Tabel 3), dilengkapi ringkasan seluruh `145` citra beserta *relative error* ukuran pada Tabel 4.

**Tabel 3.** Evaluasi utama pada himpunan uji ***hold-out* (`43` citra `valid + test`)** (*sumber: `hasil/evaluasi_holdout.csv`*).

| Metode | n_citra | MAE | Bias | % Tepat | Precision | Recall | F1-Score |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| M1 Otsu global thresholding | 43 | 5,279 | -0,209 | 9,30% | 0,538 | 0,529 | 0,533 |
| M2 Local adaptive thresholding | 43 | 21,674 | +21,628 | 4,65% | 0,283 | 0,801 | 0,418 |
| M3 Adaptive + shape filtering | 43 | 4,791 | -4,744 | 13,95% | **0,977** | 0,584 | 0,731 |
| M4 Dual-polarity + shape filtering | 43 | 3,256 | -2,791 | 20,93% | 0,920 | 0,702 | 0,796 |
| **M4 Tuned (`σ=3,0, b=151, off=0,03`)** | **43** | **2,791** | **-2,093** | **23,26%** | 0,902 | **0,742** | **0,814** |

**Tabel 4.** Ringkasan performa deteksi dan *relative error* ukuran pada **seluruh `145` citra** (*sumber: `hasil/tabel_ringkasan_metode.csv`*).

| Metode | MAE | Bias | % Tepat | Precision | Recall | F1 | MAE_rel Ukuran | n_objek TP |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| M1 Otsu global thresholding | 5,455 | -0,945 | 9,66% | 0,501 | 0,462 | 0,481 | 19,95% | 799 |
| M2 Local adaptive thresholding | 23,152 | +22,779 | 1,38% | 0,264 | 0,768 | 0,393 | 16,06% | 1.330 |
| M3 Adaptive + shape filtering | 5,152 | -5,110 | 12,41% | **0,967** | 0,553 | 0,703 | 3,97% | 957 |
| **M4 Dual-polarity + shape filtering** | **3,331** | **-3,110** | **16,55%** | 0,911 | **0,674** | **0,775** | **3,88%** | **1.166** |

Sebaran jumlah prediksi per citra dan perbandingan skor deteksi divisualisasikan pada Gambar 5. Terlihat jelas bahwa M2 memiliki sebaran prediksi sangat lebar (median `23`, outlier hingga `106`), M1 sering meleset ke kedua arah meskipun bias rata-ratanya tampak kecil (`-0,95`), M3 memiliki median `8` tetapi berekor turun hingga `0`, sedangkan M4 paling rapat mendekati garis acuan `GT = 12` dengan median `9` dan `F1` tertinggi (`0,775` global; `0,796 s.d. 0,814` *hold-out*).

![Distribusi prediksi per metode dan perbandingan metrik Precision Recall F1](../hasil/04_prediksi_vs_gt.png)  
*Gambar 5. (a) Distribusi jumlah objek terdeteksi per metode terhadap acuan GT = 12 dan (b) perbandingan Precision, Recall, serta F1-Score pada 145 citra.*

## 7.3 Hasil Pengukuran Ukuran, Luas, dan Perimeter Koin (M4)
Pada `1.166` koin yang terdeteksi benar oleh M4 di seluruh dataset (*sumber: `hasil/ringkasan_fitur_ukuran_M4.csv`*), *equivalent diameter* prediksi (rerata `75,62 ± 20,38 px`, median `73,08 px`) sangat selaras dengan diameter pendekatan kotak GT (rerata `76,77 ± 19,79 px`, median `74,01 px`). Korelasi Pearson mencapai **`r = 0,9414`** dengan **`MAE_rel = 3,88%`** dan **`bias_rel = -1,40%`** (sedikit lebih kecil dari kotak GT karena *morphological opening* radius 3 px mengikis tipis tepi *mask*). Distribusi luas memiliki median `4.194 px²` (`885 s.d. 20.261 px²`), median perimeter `251,6 px` (`115,4 s.d. 699,5 px`), median *solidity* `0,981`, dan median *eccentricity* `0,568` (Gambar 6).

![Analisis diameter prediksi vs GT serta distribusi luas dan perimeter koin M4](../hasil/07_analisis_ukuran_koin.png)  
*Gambar 6. (a) Scatter equivalent diameter prediksi M4 terhadap diameter kotak GT (n = 1.166, r = 0,941), (b) distribusi luas koin, dan (c) distribusi perimeter koin.*

---

<!-- ======================== HALAMAN 8 s.d. 9 (F4-8) ======================== -->

# 8. Evaluasi

## 8.1 Analisis Progresi Antarmetode dan Efek *Parameter Tuning*
Perbandingan pada Tabel 3 menegaskan rantai sebab akibat yang terukur:
- **M1 → M2:** Penggantian *Otsu global thresholding* menjadi *local adaptive thresholding* berhasil meningkatkan *Recall hold-out* secara tajam dari `0,529` ke `0,801` (+27,2 poin) karena ambang menyesuaikan gradien pencahayaan lokal. Namun, *Precision* turun drastis dari `0,538` menjadi `0,283` sehingga `MAE` melonjak ke `21,67` akibat tekstur karpet dan serat kayu ikut tersegmentasi.
- **M2 → M3:** *Shape filtering* dan batas luas mengeliminasi hampir seluruh *false positive* latar, mengangkat *Precision* ke puncak `0,977` dan `F1` dari `0,418` ke `0,731`. Meskipun demikian, *Recall* turun drastis ke `0,584` (`bias = -4,74`), menandakan hampir separuh koin tidak terdeteksi.
- **M3 → M4 (*Dual-Polarity*):** Dengan menghapus asumsi polaritas tunggal, *Recall hold-out* melonjak +11,8 poin (`0,584 → 0,702`) dan `MAE` turun dari `4,79` ke `3,26` (`F1 = 0,796`) sementara *Precision* tetap sangat tinggi (`0,920`).
- **M4 → M4 *Tuned* (`sigma = 3,0`):** Kenaikan `+0,023` `F1` pada subset latih terbukti **menggeneralisasi secara nyata ke data *hold-out***: `F1` meningkat menjadi **`0,814`**, `Recall` naik ke **`0,742`**, `MAE` turun menjadi **`2,79`**, dan persentase citra tepat naik menjadi **`23,26%`**. Secara fisis, *Gaussian blur* lebih besar (`sigma = 3,0`) menghaluskan perbedaan intensitas antara cincin perak dan inti kuningan pada koin dwilogam 10 Baht serta ukiran timbul, sehingga *mask* lebih utuh dan lebih banyak koin lolos ambang `solidity ≥ 0,85`.

## 8.2 Evaluasi Menurut Kondisi Kecerahan dan Kemerataan Pencahayaan
Karena `144` dari `145` citra memuat tepat `12` koin, pengelompokan kondisi berbasis jumlah koin (*kerapatan*) tidak memiliki variasi yang valid. Sebagai gantinya, performa dianalisis menurut dua faktor lingkungan yang benar-benar bervariasi lebar: tingkat kecerahan rata-rata (`gelap`: `0,150 s.d. 0,341`, `sedang`: `0,343 s.d. 0,427`, `terang`: `0,427 s.d. 0,628`) dan gradien pencahayaan kiri ke kanan (`rata`, `agak miring`, `tidak rata`), sebagaimana dirangkum pada Tabel 5.

**Tabel 5.** MAE penghitungan pada seluruh 145 citra menurut tingkat kecerahan dan gradien pencahayaan (*sumber: `hasil/mae_per_kecerahan.csv` & `hasil/mae_per_pencahayaan.csv`*).

| Kategori Kondisi | Subkelompok | M1 Otsu | M2 Local Adaptive | M3 Adaptive + Shape | **M4 Dual-Polarity** |
| :--- | :--- | :---: | :---: | :---: | :---: |
| **Kecerahan Rata-rata** | Gelap (`n=49`) | 6,98 | 32,96 | 5,55 | **3,61** |
| | Sedang (`n=48`) | 5,13 | 16,25 | 5,67 | **3,52** |
| | Terang (`n=48`) | 4,23 | 20,04 | 4,23 | **2,85** |
| **Gradien Pencahayaan** | Rata (`n=49`) | 4,45 | 22,82 | 5,04 | **3,29** |
| | Agak miring (`n=48`) | 7,40 | 30,38 | 4,98 | **3,48** |
| | Tidak rata (`n=48`) | 4,54 | 16,27 | 5,44 | **3,23** |

Tabel 5 membuktikan bahwa **M4 unggul konsisten pada seluruh subkondisi**. Ketika M1 mengalami lonjakan kesalahan tajam pada citra gelap (`MAE = 6,98`) dan pencahayaan agak miring (`MAE = 7,40`), M4 menjaga galat rendah dan sangat stabil terhadap gradien pencahayaan (`3,23 s.d. 3,48`) maupun citra gelap (`3,61`).

## 8.3 Analisis Kasus Gagal dan Bukti Umpan Balik Diagnosis (M3 → M4)
Gambar 7 memperlihatkan tiga citra dengan kesalahan deteksi (`FP + FN`) terbesar untuk tiap metode. M1 dan M2 gagal karena *false positive* masif dari tekstur karpet (`67 s.d. 106` objek), M3 gagal total (`pred = 0 s.d. 1`) tepat pada citra berbayangan tangan/ponsel, sedangkan kasus terburuk M4 (`pred = 5 s.d. 7`) terjadi pada kain bermotif kucing hitam putih berkontras ekstrem dan bayangan tajam yang membelah koin menjadi dua bagian.

![Tiga kasus gagal terburuk per metode M1 sampai M4](../hasil/05_kasus_gagal.png)  
*Gambar 7. Tiga citra dengan jumlah kesalahan (FP + FN) terbesar pada setiap metode M1 s.d. M4 (kontur prediksi kuning, kotak GT merah).*

Investigasi langsung terhadap `polaritas_terang()` pada seluruh 145 citra mengungkap akar kegagalan M3:
- Pada **82 citra** dengan `polaritas_terang() == True`, M3 bekerja baik dengan rata-rata `TP = 9,22` (median `10,0`, hanya `1` citra nol prediksi).
- Namun, pada **63 citra** dengan `polaritas_terang() == False` (umumnya akibat bayangan gelap di tengah citra yang menurunkan `blur.mean()` di bawah `median(tepi)`), M3 anjlok ke rata-rata **`TP = 3,19`** (median **`2,0`**) dan **`15` citra gagal total (`pred = 0`)** karena sistem justru mensegmentasi area bayangan gelap sebagai objek (kontur merah raksasa pada baris atas Gambar 8).
- **M4 (*Dual-Polarity*)** memulihkan kelompok 63 citra tersebut ke rata-rata **`TP = 6,30`** (median **`6,0`**, meningkat 3× lipat) dan menurunkan citra gagal total di seluruh dataset dari **`16` menjadi `0`**.

**Tabel 6.** Diagnosis nasib `1.224` koin GT pada data latih: M3 vs M4 (*sumber: `hasil/diagnosis_koin_latih.csv`*).

| Status / Penyebab Penolakan Koin GT | M3 Polaritas Tunggal (%) | M4 Dual-Polarity (%) | Perubahan |
| :--- | :---: | :---: | :---: |
| **Diterima (terdeteksi benar)** | 54,08% | **66,18%** | **+12,10 poin** |
| Tidak ada komponen di pusat koin | 23,53% | **6,62%** | **-16,91 poin** |
| Ditolak: *solidity* rendah (`< 0,85`) | 15,77% | 21,08% | +5,31 poin *(sisa utama)* |
| Ditolak: terlalu kecil (`< 855 px²`) | 5,72% | 4,90% | -0,82 poin |
| Ditolak: terlalu besar (`> 21.947 px²`) | 0,65% | 0,98% | +0,33 poin |
| Ditolak: terlalu lonjong (`eccentricity > 0,90`) | 0,25% | 0,25% | 0,00 poin |

![Diagnosis kegagalan polaritas M3 versus pemulihan oleh M4 Dual-Polarity](../hasil/06_diagnosis_penolakan.png)  
*Gambar 8. Bukti langsung umpan balik evaluasi: baris atas menampilkan diagnosis M3 pada 3 citra berbayangan (polaritas_terang=False, pred=0/12; kontur merah mengelilingi bayangan), baris bawah menampilkan pemulihan deteksi oleh M4 (11 s.d. 12/12) pada tiga citra yang persis sama.*

---

<!-- ======================== HALAMAN 10 (F4-9 & F4-10) ======================== -->

# 9. Diskusi

## 9.1 Interpretasi *Trade-off* dan Makna Temuan
Perbandingan M3 dan M4 memperlihatkan *trade-off* klasik antara *Precision* dan *Recall*. M3 sangat konservatif (`Precision = 0,977`), cocok bila kesalahan deteksi palsu tidak dapat ditoleransi, tetapi kehilangan lebih dari 40% koin. M4 mengorbankan sedikit *Precision* (turun wajar ke `0,902 s.d. 0,920` karena sebagian pola melingkar pada kain bermotif ikut lolos di salah satu polaritas) demi lonjakan besar *Recall* (`0,584 → 0,742` setelah *parameter tuning*) dan pengurangan bias penghitungan lebih dari separuh (`-4,74 → -2,09` koin/citra). Hasil diagnosis Tabel 6 juga menjelaskan mengapa peningkatan `sigma` dari `1,5` ke `3,0` sangat efektif: begitu masalah polaritas selesai (`tidak ada komponen pusat` turun drastis dari `23,53%` ke `6,62%`), hambatan terbesar bergeser ke *solidity* rendah (`21,08%`), yang sebagian teratasi oleh *Gaussian blur* yang lebih kuat.

## 9.2 Keterbatasan Sistem
1. **Koin terpotong bayangan dan dwilogam (`solidity rendah = 21,08%`):** *Local thresholding* tetap kesulitan ketika tepi bayangan membelah tepat di tengah koin atau ketika koin tembaga gelap berada di dalam bayangan pekat di atas karpet merah.
2. **Tanpa referensi skala fisik dan pendekatan kotak GT:** Pengukuran ukuran terbatas pada satuan piksel/relatif (belum dapat dikonversi ke mm/mm²) karena tidak ada objek acuan berskala di dalam citra, sementara kotak GT sedikit membesar pada sudut foto miring.
3. ***Label noise* dataset:** Anotasi tidak lengkap pada `valid/IMG_5075` (3 label dari 12 koin visual) menyebabkan prediksi benar terhadap koin tak berlabel tercatat sebagai *false positive* pada metrik *hold-out*.

## 9.3 Rekomendasi Pengembangan
Untuk meningkatkan *Recall* melampaui `0,85` tanpa mengorbankan *Precision*, pengembangan lanjutan yang disarankan meliputi: (1) *preprocessing* koreksi latar non-seragam (*morphological top-hat/bottom-hat* atau *rolling-ball background subtraction*) sebelum *thresholding*; (2) pemanfaatan ruang warna **HSV/CIELAB** untuk memisahkan koin logam bersaturasi rendah/kuning keemasan dari karpet merah gelap dan bayangan netral; serta (3) integrasi deteksi tepi berbentuk lingkaran (*Hough Circle Transform*) guna memulihkan koin yang konturnya terputus bayangan.

---

# 10. Kesimpulan

1. Pada evaluasi *hold-out* bebas *data leakage* (`43` citra `valid + test`), **M4 (*Dual-Polarity Adaptive + Shape Filtering*)** merupakan metode terbaik dengan `F1 = 0,796` (`MAE = 3,26`) pada parameter bawaan, dan meningkat setelah *parameter tuning* khusus latih (`sigma = 3,0`, `block_size = 151`, `offset = 0,03`) menjadi **`F1 = 0,814`**, **`MAE = 2,79`**, `Precision = 0,902`, `Recall = 0,742`, serta **`23,26%` tepat**, jauh mengungguli M1 *Otsu global thresholding* (`F1 = 0,533`), M2 *Local adaptive thresholding* (`F1 = 0,418`), dan M3 *Adaptive + shape filtering* polaritas tunggal (`F1 = 0,731`).
2. Pengujian berdasarkan kondisi citra membuktikan M4 unggul dan paling stabil di seluruh tingkat kecerahan (`MAE 2,85 s.d. 3,61`) maupun gradien pencahayaan (`MAE 3,23 s.d. 3,48`). Diagnosis polaritas membuktikan bahwa perancangan M4 sebagai umpan balik dari M3 berhasil menghilangkan seluruh citra gagal total (`16 → 0`) dan menekan kegagalan ketiadaan komponen pusat dari `23,53%` menjadi `6,62%`.
3. Ekstraksi fitur ukuran M4 pada `1.166` koin menghasilkan estimasi *equivalent diameter* yang sangat andal terhadap kotak GT (**`r = 0,9414`**, **`MAE_rel = 3,88%`**, `bias_rel = -1,40%`, median luas `4.194 px²`, median perimeter `251,6 px`), dengan keterbatasan satuan masih dalam piksel/relatif akibat ketiadaan acuan skala fisik.
4. Tantangan utama yang tersisa adalah penolakan akibat **`solidity rendah` (`21,08%`)** pada koin berbayangan tajam dan dwilogam, yang direkomendasikan untuk diatasi melalui koreksi pencahayaan latar (*top-hat* / *rolling-ball*), fitur warna HSV/CIELAB, dan *Hough Circle Transform*.

---

<!-- ================ DI LUAR BATAS 6 s.d. 12 HALAMAN (F4-11 & F4-12) ================ -->

# 11. Daftar Pustaka

1. Harris, C. R., Millman, K. J., van der Walt, S. J., Gommers, R., Virtanen, P., Cournapeau, D., Wieser, E., Taylor, J., Berg, S., Smith, N. J., Kern, R., Picus, M., Hoyer, S., van Kerkwijk, M. H., Brett, M., Haldane, A., del Río, J. F., Wiebe, M., Peterson, P., ... & Oliphant, T. E. (2020). Array programming with NumPy. *Nature*, 585(7825), hal. 357 s.d. 362. https://doi.org/10.1038/s41586-020-2649-2
2. Hunter, J. D. (2007). Matplotlib: A 2D graphics environment. *Computing in Science & Engineering*, 9(3), hal. 90 s.d. 95. https://doi.org/10.1109/MCSE.2007.55
3. Otsu, N. (1979). A Threshold Selection Method from Gray-Level Histograms. *IEEE Transactions on Systems, Man, and Cybernetics*, 9(1), hal. 62 s.d. 66. https://doi.org/10.1109/TSMC.1979.4310076
4. TryAnnotation. (2025). *Coins Counting Computer Vision Dataset* [Open Source Dataset, v1 "Roboflow Instant 1 [Eval]"]. Roboflow Universe. https://universe.roboflow.com/tryannotation-gakce/coins-counting-q775h/dataset/1 (diakses 27 November 2026). Lisensi: CC BY 4.0.
5. van der Walt, S., Schönberger, J. L., Nunez-Iglesias, J., Boulogne, F., Warner, J. D., Yager, N., Gouillart, E., Yu, T., & the scikit-image contributors. (2014). scikit-image: image processing in Python. *PeerJ*, 2, e453. https://doi.org/10.7717/peerj.453
6. Virtanen, P., Gommers, R., Oliphant, T. E., Haberland, M., Reddy, T., Cournapeau, D., Burovski, E., Peterson, P., Weckesser, W., Bright, J., van der Walt, S. J., Brett, M., Wilson, J., Millman, K. J., Mayorov, N., Nelson, A. R. J., Jones, E., Kern, R., Larson, E., ... & SciPy 1.0 Contributors. (2020). SciPy 1.0: fundamental algorithms for scientific computing in Python. *Nature Methods*, 17(3), hal. 261 s.d. 272. https://doi.org/10.1038/s41592-019-0686-2

---

# 12. Lampiran

## Lampiran A: Berkas Kode Final dan Tautan Repository
- **Notebook final:** `koin_counting_ramping.ipynb` (`31` sel, seluruh `16` sel kode terverifikasi *Restart & Run All* lokal tanpa error, mencakup sel demo cepat 2 citra pada Cell 29).
- **Berkas pendukung:** `hasil/` (`00_diagram_pipeline.png/.svg`, `8` visualisasi PNG & `9` tabel CSV), `README.md`, `requirements.txt`, dan arsip eksperimen awal pada `arsip/`.
- **Tautan Repository GitHub:** https://github.com/haqiqien/coin-segmentation-dual-polarity

## Lampiran B: Cuplikan Kode Inti Pipeline M1 s.d. M4 (`koin_counting_ramping.ipynb`, Cell 15)
```python
def seg_adaptif_dual_bentuk(blur, a_min, a_max, block=BLOCK_SIZE, offset=OFFSET,
                            min_area_frac=MIN_AREA_FRAC, overlap_max=OVERLAP_MAX):
    """M4: threshold adaptif + filter bentuk pada kedua polaritas, lalu gabung tanpa duplikat."""
    loc = filters.threshold_local(blur, block_size=int(block) | 1, method="gaussian")
    min_area = min_area_frac * blur.size
    kandidat = []
    for mask_raw in (blur > loc + offset, blur < loc - offset):
        m = bersihkan(mask_raw, min_area)
        lab = saring_bentuk(measure.label(m), a_min, a_max)
        for p in measure.regionprops(lab):
            kandidat.append((p.solidity, p.area, lab == p.label))
    kandidat.sort(key=lambda x: (-x[0], -x[1]))
    out = np.zeros(blur.shape, dtype=int)
    idx = 0
    for sol, area, mask in kandidat:
        if np.sum((out > 0) & mask) / area > overlap_max:
            continue
        idx += 1
        out[mask] = idx
    return out

def jalankan(gray, metode, sigma=SIGMA, block=BLOCK_SIZE, offset=OFFSET):
    blur = filters.gaussian(gray, sigma=sigma)
    if "dual-polaritas" in metode:
        return seg_adaptif_dual_bentuk(blur, A_MIN, A_MAX, block=block, offset=offset)
    terang = polaritas_terang(blur)
    mask = seg_otsu(blur, terang) if "Otsu" in metode else seg_adaptif(blur, terang, block, offset)
    mask = bersihkan(mask, MIN_AREA_FRAC * gray.size)
    lab = measure.label(mask)
    if "filter bentuk" in metode:
        lab = saring_bentuk(lab, A_MIN, A_MAX)
    return lab
```
