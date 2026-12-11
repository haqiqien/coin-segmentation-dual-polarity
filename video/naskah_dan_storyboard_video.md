# Naskah Bicara & Storyboard Video Laporan Proyek Akhir PACD (F5-2)

> **Identitas Proyek:**
> - **Judul:** Penghitungan dan Analisis Ukuran Koin pada Citra Digital: Perbandingan Otsu Global Thresholding, Local Adaptive Thresholding, Adaptive + Shape Filtering, dan Dual-Polarity Adaptive + Shape Filtering *(Kasus A)*
> - **Pembicara:** Juyus Muhammad Adinulhaq (`25/572923/PPA/07202`), Magister Ilmu Komputer, FMIPA UGM
> - **Dosen Pengampu:** Dr. Raden Sumiharto, S.Si., M.Kom.
> - **Slide Pendamping:** [Presentasi_PACD_Juyus_UGM.pptx](./Presentasi_PACD_Juyus_UGM.pptx) *(13 slide widescreen 16:9 template resmi UGM WIDE-v2, Speaker Notes tertanam, + ruang kosong kanan bawah untuk rekaman wajah)*
> - **Notebook Demo:** [koin_counting_ramping.ipynb](../koin_counting_ramping.ipynb) *(Cell 4, Cell 15, Cell 27, & Cell 29 Demo Cepat ~7 detik)*
> - **Target Durasi Total:** **~9,5 s.d. 10,5 menit** *(zona hijau **8 s.d. 12 menit**, ~1.080 kata narasi lisan pada tempo santai dan antusias 120 s.d. 130 kata/menit ditambah jeda transisi, perpindahan layar, & eksekusi demo langsung Cell 29)*

---

## Panduan Pembawaan (Gaya Presentasi S2 yang Natural)

1. **Sampaikan seperti sedang memaparkan temuan riset yang menarik secara mengalir, jelas, dan komunikatif, bukan sekadar membaca teks secara kaku.**
2. **Tersenyum saat mulai bicara.** Artikulasi yang hangat membuat suara terdengar cerah, tenang, dan meyakinkan sepanjang rekaman.
3. **Variasikan 3 ritme intonasi:**
   - **Penasaran / Transisi Masalah** (nada sedikit naik di ujung kalimat): *"Namun, apakah sesederhana itu ketika koin difoto langsung menggunakan kamera HP?"*, *"Mengapa M3 bisa mendeteksi nol koin pada 16 foto ini?"*
   - **Temuan Kunci** (jeda 1 detik lalu tekan kata kunci): *"Ternyata kontur merah di sisi kanan atas itu melingkari bayangan HP, bukan koinnya!"*
   - **Reflektif & Terbuka** (tenang, objektif, dan solutif): *"Tentu M4 belum sepenuhnya sempurna, dan analisis kegagalan ini memberi wawasan penting untuk pengembangan berikutnya."*
4. **Tips teknis rekaman:** Gunakan *Presenter View* pada [Presentasi_PACD_Juyus_UGM.pptx](./Presentasi_PACD_Juyus_UGM.pptx) (atau letakkan dokumen ini di samping layar), tempatkan overlay kamera wajah di **pojok kanan bawah di atas bar `ugm.ac.id`** (ruang aman `x = 76% s.d. 99%`, `y = 65% s.d. 92%` sudah dikosongkan bersih di semua 13 slide), dan besarkan zoom browser Jupyter/Colab ke **125% s.d. 150%** agar kode & angka di Cell 29 terbaca tajam saat *screen recording*.

---

## Ringkasan Peta Waktu & Storyboard (8 Segmen Wajib Panduan Bagian 12)

| Segmen | Waktu | Durasi | Tampilan Layar | Fokus Cerita |
| :---: | :---: | :---: | :--- | :--- |
| **1** | `00:00 s.d. 00:45` | 45 dtk | **Slide 1** | Identitas + pembuka masalah kondisi ideal vs bayangan HP |
| **2** | `00:45 s.d. 02:00` | 1m 15d | **Slide 2** | Masalah nyata foto HP, tujuan, & 3 pertanyaan utama |
| **3** | `02:00 s.d. 03:00` | 1m 00d | **Slide 3** | Eksplorasi 145 foto (CC BY 4.0), 5 latar, motif kucing, & temuan `IMG_5075` |
| **4** | `03:00 s.d. 05:00` | 2m 00d | **Slide 4 → 5** | Diagram pipeline 6 komponen, pencegahan *data leakage*, & evolusi M1 s.d. M4 |
| **5** | `05:00 s.d. 07:30` | 2m 30d | **Slide 6 → Notebook** | **Demo langsung Cell 29 (~7 dtk)** pada 2 foto kontras + ringkasan *hold-out* |
| **6** | `07:30 s.d. 09:30` | 2m 00d | **Slide 7 → 8 → 9 → 10** | Hold-out `0,533→0,814`, diagnosis M3→M4, tuning `σ=3,0`, & ukuran `r=0,941` |
| **7** | `09:30 s.d. 10:35` | 1m 05d | **Slide 11 → 12** | Analisis kasus gagal (`21,1%` *solidity* rendah), 3 kesimpulan, & 3 pengembangan |
| **8** | `10:35 s.d. 10:55` | 20 dtk | **Slide 13** | Referensi resmi (CC BY 4.0, Otsu 1979, `scikit-image`), GitHub, & penutup |

---

## Naskah Bicara Lengkap per Segmen

### SEGMEN 1: Pembukaan & Identitas (`00:00 s.d. 00:45` | ~115 kata)

- **Layar:** **Slide 1** (*"Menghitung Koin Itu Mudah… Sampai Terkena Bayangan!"*)
- **Aksi kursor:** Pada paragraf keempat, arahkan kursor ke perbandingan visual di sebelah kanan (`0/12` vs `11/12` koin).

> **[sopan, cerah, tersenyum, tempo hangat]**  
> Assalamu'alaikum warahmatullahi wabarakatuh. Sebelumnya terima kasih atas waktu dan kesempatannya, Pak Raden. Perkenalkan, saya **Juyus Muhammad Adinulhaq**, NIM **25/572923/PPA/07202**, dari Magister Ilmu Komputer FMIPA UGM. Pada kesempatan kali ini, saya izin mempresentasikan proyek akhir mengenai penghitungan dan analisis ukuran koin pada citra digital.  
>
> **[nada penasaran, mengalir natural]**  
> Dalam pembelajaran pengolahan citra digital, penghitungan koin sering dijadikan contoh klasik yang terlihat sederhana. Cukup menggunakan *Otsu global thresholding*, objek koin langsung terpisah dari latar.  
>
> Namun, apakah sesederhana itu ketika koin difoto langsung menggunakan kamera HP di atas karpet merah, meja kayu, dan terkena bayangan tangan?  
>
> **[antusias, arahkan kursor ke sisi kanan]**  
> Ternyata hasilnya penuh kejutan. Pada perbandingan di sebelah kanan, metode yang sebelumnya akurat justru mendeteksi **nol koin**. Melalui satu perbaikan sederhana, yaitu pendekatan ***dual-polarity***, hasil deteksinya langsung meningkat menjadi **11 dari 12 koin**. Mari kita bahas proses analisisnya dari awal.

---

### SEGMEN 2: Permasalahan & Tujuan (`00:45 s.d. 02:00` | ~130 kata)

- **Layar:** **Slide 2** (*"Kondisi Ideal vs Foto HP Dunia Nyata"*)
- **Aksi kursor:** Arahkan ke panel kiri, geser ke panel kanan, lalu tunjuk 3 nomor pertanyaan di bagian bawah.

> **[mengalir santai, arahkan kursor ke sisi kiri]**  
> Seperti di sisi kiri, pada kondisi laboratorium ideal, latarnya polos dan **histogramnya bimodal**, jadi *Otsu global thresholding* saja langsung beres.  
>
> **[nada lebih hidup, geser kursor ke sisi kanan]**  
> Tapi begitu masuk ke foto HP dunia nyata di sebelah kanan, **tantangannya jauh lebih kompleks**. Latarnya tidak polos, mulai dari karpet merah berbintik, meja kayu berserat, sampai kain bermotif kucing hitam putih. Belum lagi bayangan tangan yang jatuh tepat di atas koin, serta koin 10 Baht yang bersifat **dwilogam** (cincin luarnya perak, tengahnya kuningan) sehingga mudah terpecah saat disegmentasi. Akhirnya muncul dilema: *global thresholding* membuat sebagian koin hilang, sedangkan *local thresholding* justru mengira tekstur karpet sebagai puluhan koin palsu.  
>
> **[mantap, arahkan kursor ke panel bawah]**  
> Karena itu, saya merancang *pipeline* pengolahan citra klasik berbasis `scikit-image` untuk menjawab **tiga pertanyaan di bawah**: metode mana yang paling **tahan** di uji *hold-out* untuk menghitung dan mengukur koin, bagaimana ketahanannya terhadap variasi pencahayaan, serta mengapa koin bisa terlewat dan bagaimana cara memperbaikinya?

---

### SEGMEN 3: Dataset & Akuisisi Citra (`02:00 s.d. 03:00` | ~115 kata)

- **Layar:** **Slide 3** (*"Karakteristik Dataset: 145 Foto, 1.731 Koin Dunia Nyata"*)
- **Aksi kursor:** Sorot foto bermotif kucing hitam putih pada kolom keempat beserta histogram di bawahnya, lalu arahkan ke ringkasan di bagian kanan bawah (`valid/IMG_5075`).

> **[antusias dan jelas saat memaparkan temuan data]**  
> Dataset yang digunakan adalah **Coins Counting** v1 oleh TryAnnotation di Roboflow Universe berlisensi **CC BY 4.0**, diakses pada 27 November 2026, berisi **145 foto 12 megapiksel** dengan total **1.731 koin** tanpa augmentasi.  
>
> Dari hasil eksplorasi data, ada tiga temuan penting. Pertama, koin terdiri atas enam denominasi **Baht Thailand** pada **lima jenis latar berbeda**, termasuk kain bermotif kucing hitam putih seperti pada kolom keempat di bagian atas. Histogram *grayscale* di bawahnya hampir tidak pernah berbentuk *bimodal*.  
>
> Kedua, koin jarang saling bersentuhan, hanya 35 pasang, sehingga tantangan utamanya berasal dari tekstur latar dan bayangan.  
>
> **[nada tenang dan tajam]**  
> Ketiga, ditemukan satu kasus *label noise* pada `valid/IMG_5075`: secara visual terlihat 12 koin, namun *ground truth* hanya mencatat 3 koin. Agar evaluasi bebas *data leakage*, **102 citra `train`** dipakai khusus untuk kalibrasi dan *tuning*, sedangkan **43 citra `valid` dan `test`** dikunci sebagai ***hold-out*** murni.

---

### SEGMEN 4: Metodologi & Pipeline (`03:00 s.d. 05:00` | ~230 kata)

#### Bagian 4A: Pipeline & Pencegahan Data Leakage (`03:00 s.d. 03:45` | **Slide 4**)
- **Aksi kursor:** Ikuti aliran diagram dari kiri (Input) ke kanan (Evaluasi), tunjuk jalur umpan balik di bagian atas, lalu arahkan ke ringkasan pencegahan *data leakage* di kanan tengah dan evaluasi di bagian bawah.

> **[runtut, jernih, tempo terjaga]**  
> Berikut arsitektur *pipeline* yang dirancang, terdiri atas enam tahap utama dari input citra hingga evaluasi, dilengkapi siklus umpan balik di bagian atas untuk perbaikan metode.  
>
> Pada tahap *preprocessing*, setiap foto 12 megapiksel diperkecil ke sisi terpanjang **800 piksel** menggunakan `PIL LANCZOS` agar skala morfologi seragam dan komputasi lebih cepat. Citra kemudian dikonversi ke *grayscale*, dihaluskan dengan *Gaussian blur* (`sigma = 1,5`), lalu dibersihkan melalui *morphological opening* (`r = 3`) untuk memutus *noise* tipis, *fill holes* untuk menutup lubang di dalam koin, serta penghapusan fragmen kecil.  
>
> **[nada mantap, arahkan ke sisi kanan dan bagian bawah]**  
> Untuk mencegah *data leakage*, batas luas koin (`855` sampai `21.947` piksel persegi) dan *parameter tuning* hanya menggunakan data `train`. Karena 144 dari 145 foto berisi 12 koin, evaluasi menggunakan ***Hungarian 1-to-1 matching*** agar deteksi palsu tidak menutupi koin yang terlewat.

#### Bagian 4B: Evolusi 4 Metode M1 s.d. M4 (`03:45 s.d. 05:00` | **Slide 5**)
- **Aksi kursor:** Geser perlahan dari M1 ke M2, M3, hingga M4, lalu arahkan ke ringkasan eksperimen pembanding di bagian bawah.

> **[mengalir progresif dari M1 menuju M4]**  
> Keempat metode inti disusun secara progresif untuk menjawab kelemahan tahap sebelumnya.  
>
> **M1, *Otsu global thresholding***, berperan sebagai *baseline* yang cepat dan sederhana, tetapi langsung gagal ketika citra terkena bayangan.  
>
> **M2, *local adaptive thresholding***, menggunakan `threshold_local` Gaussian (`block size 151`, `offset 0,03`) yang menghitung ambang berbeda di tiap area lokal. *Recall* meningkat tinggi, namun tekstur karpet ikut terdeteksi sebagai puluhan objek palsu. Sebagai pembanding, saya juga menguji *Watershed*, tetapi memicu *over-segmentation* pada tekstur latar hingga MAE melonjak ke `67,1`; begitu pula *Otsu* dengan *shape filtering* serta *morphological closing* yang hasilnya masih di bawah M3.  
>
> **M3, *adaptive* dengan *shape filtering***, menyaring hasil M2 berdasarkan rentang luas dari `train`, `solidity` minimal `0,85`, dan `eccentricity` maksimal `0,90`. *Precision* naik tajam ke **97,7%**, namun beberapa foto justru terdeteksi **nol koin**.  
>
> **[nada antusias saat memperkenalkan M4]**  
> Dari temuan tersebut lahirlah **M4, *dual-polarity adaptive* dengan *shape filtering***, yang memproses kandidat koin **terang dan gelap sekaligus**, lalu menggabungkannya dari *solidity* tertinggi dengan batas `overlap` maksimal `0,30`, sepenuhnya berbasis pengolahan citra klasik tanpa *machine learning*.

---

### SEGMEN 5: Demonstrasi Program Langsung (`05:00 s.d. 07:30` | 2 menit 30 detik | ~230 kata)

- **Layar:** Mulai di **Slide 6** (`05:00 s.d. 05:15`), lalu **PINDAH KE JUPYTER / COLAB** menampilkan [koin_counting_ramping.ipynb](../koin_counting_ramping.ipynb) (`05:15 s.d. 07:30`).
- **Persiapan sebelum klik rekam:** Pastikan notebook sudah terbuka, Cell 0 s.d. 27 sudah dijalankan sebelumnya (agar Cell 29 langsung jalan ~7 detik), dan zoom browser **125% s.d. 150%**.

#### 5A: Pengantar Demo di Slide 6 (`05:00 s.d. 05:15`)
> **[semangat mengajak]**  
> Agar tidak hanya melihat hasil di slide, mari kita buka notebook final `koin_counting_ramping.ipynb` dan jalankan programnya secara langsung pada dua foto *hold-out* yang kontras.

#### 5B: Screen Recording di Notebook (`05:15 s.d. 07:30`)
1. **[05:15 s.d. 05:45] Tunjukkan Cell 4 & Cell 15 sebentar:**
   > **[gulir pelan ke Cell 4 lalu Cell 15]**  
   > Pada Cell 4, seluruh parameter utama disimpan terpusat: `MAX_SIDE = 800`, `SIGMA = 1,5`, `BLOCK_SIZE = 151`, `OFFSET = 0,03`, dan `OVERLAP_MAX = 0,30`. Kemudian pada Cell 15 terdapat fungsi inti M4, `seg_adaptif_dual_bentuk`, yang menjalankan pembersihan morfologi dan *shape filtering* pada dua polaritas, mengurutkan kandidat dari *solidity* tertinggi, lalu membuang duplikat yang tumpang tindih.

2. **[05:45 s.d. 06:05] Gulir ke Cell 29 (*Demo Cepat 2 Citra*) dan klik RUN:**
   > **[klik Run pada Cell 29; isi waktu tunggu ~7 detik dengan narasi lancar]**  
   > Sekarang saya jalankan **Cell 29**. Program memproses dua foto uji *hold-out*, yaitu `IMG_5056` yang bersih dan `IMG_5049` yang berbayangan, menggunakan M1 sampai M4 sekaligus menghitung jumlah dan *equivalent diameter* rata-ratanya. Dalam beberapa detik, hasilnya langsung tampil.

3. **[06:05 s.d. 07:05] Bedah Output Teks & Gambar `08_demo_video_2citra.png` di Cell 29:**
   > **[arahkan kursor ke baris atas: `IMG_5056`]**  
   > Pada baris atas (`IMG_5056` dengan 12 koin), M1 mendeteksi 11 dari 12 koin, M2 melonjak menjadi **59 objek** akibat tekstur karpet, sedangkan M3 dan M4 mendeteksi **tepat 12 dari 12 koin** dengan *equivalent diameter* rata-rata **77,2 piksel**.  
   >
   > **[nada lebih hidup, pindah ke baris bawah: `IMG_5049`]**  
   > Sementara pada baris bawah (`IMG_5049`) yang tertutup bayangan, M1 gagal dengan `TP = 0`, M2 hanya `TP = 2`, dan **M3 mendeteksi nol koin**. Pada panel paling kanan, **M4 *Dual-Polarity*** berhasil memulihkan **10 dari 12 koin** dengan kontur rapi dan *equivalent diameter* rata-rata **83,7 piksel**.

4. **[07:05 s.d. 07:30] Gulir cepat ke Cell 27 (Tabel Hold-out & Daftar Berkas `hasil/`):**
   > **[gulir sebentar ke Cell 27]**  
   > Seluruh 145 citra, *grid search* pada 60 citra latih, serta evaluasi *hold-out* 43 citra di Cell 27 sudah diverifikasi melalui *Restart and Run All* tanpa error, lengkap dengan berkas CSV dan visualisasi di folder `hasil/`. Mari kita kembali ke slide untuk membahas evaluasi lengkapnya.

*(Pindah kembali ke **Slide 7** tepat di `07:30`!)*

---

### SEGMEN 6: Hasil & Evaluasi (`07:30 s.d. 09:30` | 2 menit | ~240 kata)

#### 6A: Hasil Utama Hold-out 43 Citra (`07:30 s.d. 08:05` | **Slide 7**)
- **Aksi kursor:** Sorot grafik distribusi di bagian atas (`04_prediksi_vs_gt.png`), lalu telusuri kolom F1 pada tabel di bawah dari baris pertama hingga baris terakhir.

> **[semangat, tegas, mudah diikuti]**  
> Berikut hasil evaluasi lengkap pada **43 citra *hold-out*** yang benar-benar bebas *data leakage*. Pada grafik di bagian atas, distribusi prediksi M2 melambung tinggi karena *noise* latar, sementara M3 dan M4 jauh lebih rapat di sekitar *ground truth* 12 koin.  
>
> Pada tabel di bawah, M1 memperoleh `F1 = 0,533` dan M2 di `0,418`. M3 meningkatkan *Precision* menjadi **97,7%** dengan `F1 = 0,731`, lalu **M4 *Dual-Polarity*** naik ke **`0,796`** dengan `MAE = 3,26`. Setelah *parameter tuning* pada data latih di baris terakhir, **`F1` *hold-out* mencapai `0,814`** dengan **`MAE = 2,79`**, *Precision* `90,2%`, dan *Recall* `74,2%`.

#### 6B: Diagnosis Kegagalan M3 → M4 (`08:05 s.d. 08:40` | **Slide 8**)
- **Aksi kursor:** Arahkan ke kontur merah bayangan HP pada baris atas (`06_diagnosis_penolakan.png`), turunkan ke baris bawah (`12/12` & `11/12`), lalu sorot ringkasan angka di sisi kanan.

> **[nada antusias dan fokus pada temuan utama]**  
> Bagian ini menjadi temuan kunci dari analisis kegagalan. Mengapa M3 bisa mendeteksi **nol koin** pada 16 foto seperti contoh pada baris atas?  
>
> **[jeda 1 detik, nada tegas dan jelas]**  
> Ketika *mask*-nya diperiksa, penyebabnya langsung terlihat jelas. Kontur merah di sisi kanan atas sebenarnya melingkari bayangan HP. Bayangan tersebut menurunkan intensitas rata-rata citra hingga lebih gelap daripada tepi foto, sehingga fungsi `polaritas_terang()` **terbalik** dan M3 justru menganggap bayangan sebagai objek koin.  
>
> Ketika **M4 *Dual-Polarity*** diterapkan pada tiga foto yang sama di baris bawah, deteksinya langsung meningkat dari **`0/12`** menjadi **`12/12`**, **`11/12`**, dan **`11/12`**. Kasus gagal total turun dari **16 menjadi nol**, dan koin yang hilang di pusat turun dari **23,5% menjadi 6,6%**.

#### 6C: Parameter Tuning `σ = 3,0` & Stabilitas Pencahayaan (`08:40 s.d. 09:05` | **Slide 9**)
- **Aksi kursor:** Arahkan ke penjelasan di sisi kiri bawah (`σ = 3,0`), lalu sorot kolom M4 pada kedua tabel di sebelah kanan.

> **[jelas dan analitis]**  
> Selanjutnya pada tahap *parameter tuning*, *grid search* terhadap 24 kombinasi pada 60 citra latih memilih `sigma = 3,0`, yang menaikkan F1 latih sebesar `+0,023` melampaui ambang margin `0,02` dan meningkatkan F1 *hold-out* ke **`0,814`**. Secara fisik, *Gaussian blur* yang sedikit lebih kuat meratakan ukiran logam dan menyatukan cincin dwilogam koin 10 Baht agar lolos syarat *solidity*.  
>
> Pada dua tabel di sebelah kanan, **M4 *Dual-Polarity*** juga paling stabil di semua tingkat kecerahan dengan MAE `2,85` sampai `3,61`, maupun pada berbagai gradien pencahayaan dengan MAE `3,23` sampai `3,48`.

#### 6D: Akurasi Pengukuran Ukuran Objek (`09:05 s.d. 09:30` | **Slide 10**)
- **Aksi kursor:** Arahkan ke garis ideal `y = x` di sisi kiri grafik (`07_analisis_ukuran_koin.png`) dan ringkasan metrik di bagian bawah.

> **[tenang, jelas, dan transparan]**  
> Untuk **1.166 koin** yang terdeteksi benar oleh M4, nilai *equivalent diameter* hasil prediksi menempel rapat pada garis ideal `y = x` di sisi kiri, dengan korelasi **`r = 0,9414`**, ***relative error* hanya `3,88%`**, dan bias `-1,40%` karena *morphological opening* mengikis tipis tepi *mask* koin, dengan median luas `4.194` piksel persegi serta perimeter `252` piksel. Karena dataset tidak menyertakan objek kalibrasi fisik, seluruh ukuran dilaporkan secara transparan dalam satuan piksel.

---

### SEGMEN 7: Kasus Gagal, Kesimpulan, & Pengembangan (`09:30 s.d. 10:35` | 1 menit 5 detik | ~165 kata)

#### 7A: Analisis Kasus Gagal & Keterbatasan (`09:30 s.d. 10:05` | **Slide 11**)
- **Aksi kursor:** Arahkan ke kolom paling kanan pada visualisasi di sebelah kiri (`05_kasus_gagal.png`), lalu geser ke grafik distribusi penyebab kegagalan di sebelah kanan (`21,1%` *solidity* rendah).

> **[objektif, tenang, dan reflektif]**  
> Tentu M4 belum sepenuhnya sempurna, dan analisis kegagalan ini memberi wawasan penting tentang keterbatasannya. Pada kolom paling kanan gambar di sebelah kiri, M4 masih kesulitan saat menghadapi kain bermotif kucing hitam putih berkontras ekstrem serta bayangan tajam yang membelah koin di tengah.  
>
> Grafik di sebelah kanan menunjukkan penyebab utamanya secara kuantitatif: sisa kegagalan terbesar M4 adalah ***solidity* rendah sebesar `21,1%`**. Koin sebenarnya terdeteksi sebagian, tetapi bentuknya terpotong sehingga ditolak oleh *shape filtering*, ditambah satu kasus *label noise* pada `valid/IMG_5075`.

#### 7B: 3 Kesimpulan & 3 Arah Pengembangan (`10:05 s.d. 10:35` | **Slide 12**)
- **Aksi kursor:** Arahkan ke tiga poin kesimpulan di sisi kiri, lalu bergeser ke tiga rencana pengembangan di sisi kanan.

> **[hangat, mantap, optimis]**  
> Sebagai penutup, terdapat tiga kesimpulan utama dari eksperimen ini.  
>
> Pertama, **M4 *Dual-Polarity*** unggul secara konsisten pada uji *hold-out* hingga mencapai **`F1 = 0,814`** dengan `MAE = 2,79`, serta stabil pada berbagai variasi pencahayaan.  
>
> Kedua, analisis kegagalan terbukti sangat menentukan: mengidentifikasi masalah polaritas terbalik langsung menurunkan kasus gagal total dari 16 menjadi nol.  
>
> Ketiga, pengukuran ukuran koin akurat secara relatif dengan korelasi **`r = 0,941`** dan ***relative error* `3,88%`**.  
>
> Untuk mengatasi sisa `21,1%` kasus *solidity* rendah, tiga arah pengembangan berikutnya adalah koreksi latar *top-hat* atau *rolling-ball* sebelum *thresholding*, pemanfaatan ruang warna *HSV* atau *CIELAB* untuk memisahkan kilap logam dari bayangan, serta *Hough Circle Transform* bersama objek kalibrasi fisik agar ukuran dapat dinyatakan dalam milimeter.

---

### SEGMEN 8: Referensi, Kredit, & Penutup (`10:35 s.d. 10:55` | 20 detik | ~55 kata)

- **Layar:** **Slide 13** (*"Referensi, Kredit Dataset, & Repository Terbuka"*)
- **Aksi kursor:** Arahkan ke daftar referensi utama dan tautan *repository* GitHub di bagian bawah.

> **[ramah, sopan, tersenyum]**  
> Seluruh eksperimen ini mengacu pada dataset terbuka *Coins Counting* oleh TryAnnotation berlisensi **CC BY 4.0**, makalah Otsu 1979, serta pustaka `scikit-image`, SciPy, NumPy, dan Matplotlib. Kode dan notebook finalnya juga tersedia secara terbuka di *repository* GitHub saya.  
>
> Terima kasih banyak, Pak Raden dan teman-teman, atas perhatiannya. Mohon maaf apabila ada kekurangan. Wassalamu'alaikum warahmatullahi wabarakatuh.

---

## Cheatsheet Penguasaan Kode & Konsep (Bekal F5-3, Bobot Rubrik 20%)

Gunakan ringkasan cepat ini sebelum merekam agar setiap penjelasan *mengapa* dan *bagaimana* keluar secara alami dari pemahaman Anda sendiri:

1. **Mengapa `MAX_SIDE = 800 px` pakai `PIL LANCZOS`?**  
   Foto asli berukuran 12 MP (`4032×3024`). Mengecilkan ke sisi terpanjang 800 px membuat ukuran elemen morfologi (`disk(3)`, `block_size=151`) konsisten terhadap ukuran koin di semua foto, sekaligus mempercepat pemrosesan ~6× tanpa merusak tepi koin.
2. **Mengapa `Gaussian blur` dilakukan sebelum thresholding, dan mengapa `sigma = 3,0` lebih baik dari `1,5`?**  
   Permukaan koin penuh ukiran relief dan koin 10 Baht punya dua logam berbeda warna (perak dan kuningan). *Blur* meratakan variasi mikro di dalam koin agar *mask* tidak berlubang atau terpotong; pada *grid search* latih, `sigma = 3,0` membuat koin dwilogam lebih menyatu sehingga lebih banyak lolos `solidity ≥ 0,85`.
3. **Mengapa memakai *Hungarian 1-to-1 matching* (`linear_sum_assignment`) dan bukan hanya MAE jumlah?**  
   Karena `144/145` foto memiliki tepat 12 koin. Jika sebuah metode melewatkan 4 koin asli tapi mendeteksi 4 bintik karpet palsu, MAE-nya terlihat sempurna (`0`), padahal deteksinya salah. *Hungarian matching* memastikan setiap prediksi benar-benar berada di dalam radius koin *ground truth*.
4. **Mengapa tidak memakai *Watershed* di 4 metode utama?**  
   Karena data audit membuktikan hanya ada 35 pasangan kotak koin bersinggungan dari 1.731 koin (~2%). Menerapkan *watershed* di atas *mask* M2 yang penuh tekstur karpet justru memicu *over-segmentation* pada *noise* latar menjadi rata-rata 67 objek palsu per foto (`MAE = 67,1`, `F1 = 0,217`).
5. **Bagaimana tepatnya `seg_adaptif_dual_bentuk` (M4) menghindari koin terhitung dua kali?**  
   M4 mengambil semua komponen yang lolos *shape filtering* dari kedua *mask* (`blur > loc + offset` dan `blur < loc - offset`), mengurutkannya dari `solidity` tertinggi (yang paling bulat & utuh diutamakan), lalu hanya menerima kandidat baru jika irisan pikselnya dengan objek yang sudah diterima tidak melebihi `30%` luasnya (`OVERLAP_MAX = 0,30`).
6. **Bagaimana jaminan bahwa evaluasi bebas *data leakage*?**  
   Rentang luas filter (`855` sampai `21.947 px²`) dihitung **hanya** dari split `train` (102 citra), dan *grid search* 24 kombinasi parameter hanya dijalankan pada 60 citra `train` acak (`seed = 0`) dengan aturan pengaman `MARGIN = 0,02`. Gabungan `valid + test` (43 citra) tidak pernah dipakai untuk kalibrasi apa pun dan hanya diuji **sekali** di Cell 27.
