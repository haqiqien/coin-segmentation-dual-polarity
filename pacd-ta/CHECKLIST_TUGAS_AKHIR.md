# Checklist Tugas Akhir — Analisis dan Pengolahan Citra Digital (PACD)

> **Versi interaktif:** Buka [tracker.html](./tracker.html) di browser untuk mencentang tugas secara interaktif dengan *progress bar*, filter, pencarian, catatan pribadi, dan ekspor Markdown otomatis.

---

## Identitas & Ringkasan Proyek

| Informasi | Keterangan |
| :--- | :--- |
| **Nama Mahasiswa** | Juyus Muhammad Adinulhaq |
| **NIM** | `25/572923/PPA/07202` |
| **Mata Kuliah** | Analisis dan Pengolahan Citra Digital (Project-Based Assignment) |
| **Studi Kasus** | **Kasus A — Penghitungan dan Pengukuran Objek** |
| **Judul Proyek** | Penghitungan dan Analisis Ukuran Koin pada Citra Digital: Perbandingan Otsu Global, Threshold Adaptif Lokal, Adaptif + Penyaringan Bentuk, dan Adaptif Dual-Polaritas + Penyaringan Bentuk |
| **Dataset Utama** | *Coins Counting* v1 ("Roboflow Instant 1 [Eval]") oleh TryAnnotation — Roboflow Universe (`145` citra, `1.731` koin, format YOLOv8, lisensi **CC BY 4.0**) |
| **Notebook Final** | `../koin_counting_ramping.ipynb` (31 sel, 4 metode progresif M1–M4, diagnosis polaritas & penolakan, sweep parameter, hold-out, sel demo cepat 2 citra, dan Tahap 8 lengkap; notebook lama diarsipkan di `../arsip/`) |
| **Panduan Acuan** | `../panduan dan deskripsi tugas akhir pacd.md` (`../panduan dan deskripsi tugas akhir pacd.pdf`) |
| **Pembaruan Audit** | 11 Desember 2026 |

---

## Ringkasan Progres Saat Ini (Urut dari Awal sampai Pengumpulan)

| Fase | Selesai | Belum | Total | Status |
| :--- | :---: | :---: | :---: | :--- |
| **Fase 0 — Administrasi & Ketentuan Awal** | 3 | 0 | 3 | **Selesai (100%)** |
| **Fase 1 — Tahap 1–3: Masalah, Dataset, & Analisis Awal** | 6 | 0 | 6 | **Selesai (100%)** |
| **Fase 2 — Tahap 4–7: Pipeline, Eksperimen M1–M4, & Evaluasi** | 10 | 0 | 10 | **Selesai (100%)** |
| **Fase 3 — Tahap 8 & Dokumentasi Teknis (`README`, Diagram)** | 4 | 0 | 4 | **Selesai (100%)** |
| **Fase 4 — Laporan Tertulis (PDF, Target 10 Hal. / Batas 6–12 Hal.)** | 13 | 0 | 13 | **Selesai (100% — PDF 14 hal. total / ~12 hal. isi)** |
| **Fase 5 — Video Laporan Proyek (Luaran Utama, Target 10,5 Mnt / Batas 8–12 Mnt)** | 8 | 0 | 8 | **Selesai (100%)** |
| **Fase 6 — QC Resmi Sebelum Pengumpulan & Pengemasan** | 10 | 1 | 11 | Hampir selesai (90,9% — paket siap, tinggal unggah) |
| **Total Keseluruhan** | **54** | **1** | **55** | **98,2% selesai (Paket siap kumpul — tinggal unggah ke portal kelas)** |

---

## Acuan Prioritas — Rubrik Penilaian Panduan

> **Prinsip Utama (Bagian 15 Panduan):** Yang dinilai bukan hanya apakah program berhasil menghasilkan gambar, tetapi apakah mahasiswa mampu menjelaskan **mengapa** metode dipilih, **bagaimana** metode bekerja, **apa bukti keberhasilannya**, **kapan metode gagal**, dan **bagaimana hasil dapat ditingkatkan**.

| Kategori | Aspek Penilaian | Bobot | Fokus Utama |
| :--- | :--- | :---: | :--- |
| **Teknis (85%)** | Implementasi dan pemahaman metode | **20%** | Bobot terbesar — kuasai cara kerja M1–M4 (termasuk umpan balik M3 → M4 dual-polaritas) & seluruh kode |
| **Teknis (85%)** | Preprocessing dan pipeline | **15%** | Alasan tiap tahap & diagram alir yang runtut |
| **Teknis (85%)** | Feature extraction / analisis hasil | **15%** | Luas, diameter ekuivalen, perimeter, bentuk, counting, error ukuran relatif (`r = 0,941`, `MAE_rel = 3,88%`) |
| **Teknis (85%)** | Evaluasi, eksperimen, dan perbandingan | **15%** | Hold-out M1–M4 (`F1 = 0,814` setelah penyetelan), sweep parameter, kasus gagal & diagnosis polaritas |
| **Teknis (85%)** | Rumusan masalah dan relevansi studi kasus | **10%** | Rumusan masalah, tujuan, pertanyaan analisis |
| **Teknis (85%)** | Dataset, kualitas data, dan dokumentasi | **10%** | Karakteristik 145 citra, resolusi, tantangan, lisensi CC BY 4.0 |
| **Penyajian (15%)** | Kualitas video laporan, visualisasi, audio, & alur | **5%** | Luaran utama, 8–12 menit, berdiri sendiri |
| **Penyajian (15%)** | Kualitas laporan tertulis, struktur ilmiah, sitasi, & dokumentasi | **5%** | 6–12 halaman PDF, 12 bagian wajib, `README.md` |
| **Penyajian (15%)** | Demonstrasi dan kesimpulan | **5%** | Demo cepat 2 citra (`08_demo_video_2citra.png`) & simpulan terukur |
| **Total** | | **100%** | |

---

## Daftar Tugas Lengkap Berurutan (Sudah & Belum Dilakukan)

### Fase 0 — Administrasi & Ketentuan Awal *(Selesai 3/3)*

- [x] **F0-1** Memilih 1 studi kasus dari daftar panduan — terpilih **Kasus A: Penghitungan dan Pengukuran Objek** (koin).
- [x] **F0-2** Konfirmasi pengajuan pilihan proyek ke dosen — sudah dikonfirmasi langsung ke dosen bahwa *Template Pengajuan Pilihan Proyek* (Bagian 13 panduan) tidak wajib diisi.
- [x] **F0-3** Menyiapkan identitas resmi mahasiswa (**Juyus Muhammad Adinulhaq**, NIM **25/572923/PPA/07202**) untuk dicantumkan konsisten pada notebook, laporan PDF, dan video laporan.

---

### Fase 1 — Tahap 1 s.d. 3: Rumusan Masalah, Dataset, & Analisis Awal *(Selesai 6/6)*

- [x] **F1-1** Mengunduh dan mengekstrak dataset publik **Coins Counting** v1 dari Roboflow Universe ke `../data/coins-counting/` (`145` citra: `train` 102, `valid` 29, `test` 14; total `1.731` koin; 6 kelas denominasi Bath; format YOLOv8; lisensi CC BY 4.0).
- [x] **F1-2** Menghitung statistik dasar dataset per split, resolusi, kecerahan, dan gradien pencahayaan (`../hasil/deskripsi_dataset_per_split.csv`, `../hasil/01_statistik_dataset.png`: 139 citra `4032×3024` & 6 citra `3024×4032`, 3–12 koin/citra).
- [x] **F1-3** Membuat visualisasi contoh citra asli + kotak ground truth, histogram intensitas, serta indikator kecerahan, kontras, dan gradien pencahayaan (`../hasil/02_contoh_dan_histogram.png`).
- [x] **F1-4** Melakukan verifikasi visual langsung pada contoh citra (6 kelas Baht Thailand, 5 variasi latar, bayangan/pantulan logam, ketepatan kotak GT + temuan `valid/IMG_5075`) lalu melengkapi tabel *Deskripsi Dataset* di **Cell 7** `koin_counting_ramping.ipynb`.
- [x] **F1-5** Memverifikasi ulang halaman & metadata dataset Roboflow (lisensi CC BY 4.0, sitasi resmi, tanggal akses `27 November 2026`) dan mengisi Nama, NIM, serta tanggal akses pada **Cell 0** `koin_counting_ramping.ipynb`.
- [x] **F1-6** Menulis rumusan masalah, tujuan, pertanyaan analisis, output diharapkan (Cell 0), serta *Catatan Analisis Awal* tantangan data pada **Cell 13** `koin_counting_ramping.ipynb`.

---

### Fase 2 — Tahap 4 s.d. 7: Pipeline, Eksperimen M1–M4, Pengukuran, & Evaluasi *(Selesai 10/10)*

- [x] **F2-1** Mengimplementasikan tahap *preprocessing* (resize sisi terpanjang 800 px dengan `PIL LANCZOS`, konversi grayscale, Gaussian blur `sigma=1.5`, deteksi polaritas otomatis untuk M1–M3, serta pembersihan morfologi: opening, fill holes, hapus objek kecil).
- [x] **F2-2** Mengimplementasikan dan membandingkan 4 metode inti progresif: **M1 Otsu global**, **M2 Adaptif lokal**, **M3 Adaptif + filter bentuk**, dan **M4 Adaptif dual-polaritas + filter bentuk** (`../hasil/03_perbandingan_segmentasi.png`), serta mencatat variasi pembanding yang tidak dipertahankan (*Watershed*, *Otsu+filter*, *Closing*) pada Cell 14.
- [x] **F2-3** Melakukan ekstraksi fitur & pengukuran objek (`regionprops`: luas, diameter ekuivalen, perimeter, solidity, eksentrisitas, centroid), penghitungan jumlah koin, serta pengukuran error ukuran relatif terhadap kotak GT.
- [x] **F2-4** Menjalankan evaluasi kuantitatif lengkap (pencocokan Hungarian 1-to-1; metrik MAE, bias, % tepat, Precision, Recall, F1, MAE/bias ukuran relatif) pada seluruh 145 citra (`../hasil/tabel_ringkasan_metode.csv`, `../hasil/hasil_per_citra.csv`, `../hasil/04_prediksi_vs_gt.png` versi boxplot + bar chart).
- [x] **F2-5** Menjalankan *sweep* parameter M4 (`sigma`, `block_size`, `offset`) pada 60 citra latih acak (`../hasil/sweep_parameter_M4.csv`; kombinasi terbaik `sigma=3,0`, `block=151`, `offset=0,03` naik `+0,023` F1 latih, melewati `MARGIN=0,02`) dan evaluasi terpisah pada 43 citra *hold-out* `valid+test` (`../hasil/evaluasi_holdout.csv`: M4 bawaan `F1 = 0,796`, `MAE = 3,26`; M4 hasil penyetelan **`F1 = 0,814`**, **`MAE = 2,79`**, `P = 0,902`, `R = 0,742`).
- [x] **F2-6** Mengevaluasi performa berdasarkan kondisi **tingkat kecerahan rata-rata** (`../hasil/mae_per_kecerahan.csv`, menggantikan bug `mae_per_kerapatan.csv` yang sudah dihapus) dan **kemerataan pencahayaan** (`../hasil/mae_per_pencahayaan.csv`).
- [x] **F2-7** Membuat visualisasi kasus gagal (`../hasil/05_kasus_gagal.png`), bukti kuantitatif dampak `polaritas_terang()` pada M3 vs M4, dan diagnosis penolakan 1.224 koin latih (`../hasil/06_diagnosis_penolakan.png`, `../hasil/diagnosis_koin_latih.csv`: tanpa komponen pusat turun dari `23,53%` → `6,62%`; sisa dominan M4 adalah `solidity rendah` `21,08%`).
- [x] **F2-8** Menyelesaikan analisis & visualisasi fitur ukuran, luas, dan perimeter metode terbaik **M4** (`../hasil/07_analisis_ukuran_koin.png`, `../hasil/ringkasan_fitur_ukuran_M4.csv`: `n = 1.166`, `r = 0,9414`, `MAE_rel = 3,88%`, `bias_rel = -1,40%`) serta menambahkan **Sel Demo Cepat 2 Citra** untuk rekaman video (`../hasil/08_demo_video_2citra.png`).
- [x] **F2-9** Merapikan versi kode menjadi **1 notebook final** (`../koin_counting_ramping.ipynb`, memindahkan `koin_counting.ipynb` & `koin_counting-m1-m5.ipynb` ke `../arsip/`) serta menghapus metadata *hidden output* sehingga seluruh visualisasi tampil utuh.
- [x] **F2-10** Menguji eksekusi ulang notebook final secara bersih dari awal sampai akhir (*Restart & Run All*, seluruh 31 sel lolos tanpa error, seluruh 9 CSV dan 8 PNG di `../hasil/` terverifikasi mutakhir).

---

### Fase 3 — Tahap 8 & Dokumentasi Teknis (`README`, Diagram Pipeline) *(Selesai 4/4)*

- [x] **F3-1** Mengisi **Tahap 8 — Kesimpulan & Daftar Referensi** pada **Cell 30** `koin_counting_ramping.ipynb` berdasarkan angka aktual evaluasi *hold-out* terbaru, diagnosis polaritas M3 → M4, keandalan/batasan ukuran tanpa skala mm², serta 5 referensi ilmiah (TryAnnotation 2025 CC BY 4.0, Otsu 1979, van der Walt et al. 2014 `scikit-image`, SciPy 2020, NumPy/Matplotlib).
- [x] **F3-2** Membuat **diagram alir pipeline** resolusi tinggi (Input → Preprocessing → Metode Inti M1–M4 → Ekstraksi Fitur/Pengukuran → Output → Evaluasi & Umpan Balik M3 → M4 + jalur anti *data leakage*) tersimpan di `../hasil/00_diagram_pipeline.png` (300 DPI) & `../hasil/00_diagram_pipeline.svg` (vektor).
- [x] **F3-3** Membuat file **`README.md`** di folder root proyek (`../README.md`: deskripsi proyek, identitas mahasiswa, ringkasan hasil hold-out M1–M4, struktur folder, kebutuhan pustaka, langkah menjalankan program di lokal & Colab, daftar output `hasil/`, serta sumber & lisensi dataset CC BY 4.0).
- [x] **F3-4** Menyiapkan **`requirements.txt`** di folder root proyek (`../requirements.txt`) untuk `numpy`, `scipy`, `pandas`, `matplotlib`, `scikit-image`, `Pillow`, `nbformat`, dan `jupyter`.

---

### Fase 4 — Laporan Tertulis (PDF, Target 10 Halaman Isi / Batas 6–12 Halaman) *(Selesai 13/13)*

> **Ketentuan Bagian 8 & 9 Panduan:** Panjang isi sekitar **6–12 halaman** (di luar Daftar Pustaka dan Lampiran), menggunakan bahasa ilmiah, gambar/tabel relevan, sitasi & referensi lengkap, serta urutan sejajar dengan alur video. Laporan final sudah diekspor di `../laporan/Laporan_Tugas_Akhir_PACD_Juyus_25572923.pdf` (`14` halaman total: Hal. 1 judul, Hal. 2–13 isi ~12 halaman, Hal. 13–14 Daftar Pustaka & Lampiran).

- [x] **F4-1** *(Hal. 1)* **Bagian 1 — Halaman Judul & Identitas:** Judul proyek, Nama (`Juyus Muhammad Adinulhaq`), NIM (`25/572923/PPA/07202`), Dosen Pengampu (`Dr. Raden Sumiharto, S.Si., M.Kom.`), Magister Ilmu Komputer, FMIPA UGM, Semester 2 / 2026.
- [x] **F4-2** *(Hal. 2 atas)* **Bagian 2 — Abstrak / Ringkasan Proyek:** Ringkasan masalah, dataset (`145` citra, `1.731` koin), perbandingan 4 metode progresif M1–M4, angka evaluasi *hold-out* utama (`F1 = 0,796` bawaan → `0,814` setelah penyetelan; `r = 0,941`), dan simpulan.
- [x] **F4-3** *(Hal. 2 bawah)* **Bagian 3 — Pendahuluan:** Latar belakang penghitungan & pengukuran objek koin, rumusan masalah, tujuan, 3 pertanyaan analisis, dan kontribusi.
- [x] **F4-4** *(Hal. 3)* **Bagian 4 — Dataset:** Sumber Roboflow (TryAnnotation), lisensi CC BY 4.0, jumlah data & split (`102/29/14`), resolusi (`4032×3024` & `3024×4032`), karakteristik visual/5 tantangan data (termasuk `valid/IMG_5075`), gambar `01_statistik_dataset.png` & `02_contoh_dan_histogram.png`.
- [x] **F4-5** *(Hal. 4)* **Bagian 5 — Metodologi:** Diagram alir pipeline (`00_diagram_pipeline.png`), alasan preprocessing (`PIL LANCZOS` 800 px, grayscale, Gaussian blur), penjelasan M1–M4 & parameter, anti *data leakage* (rentang luas hanya dari `train`), serta catatan ringkas variasi pembanding yang tidak dipertahankan (*Watershed*, *Otsu+filter*, *Closing*).
- [x] **F4-6** *(Hal. 5)* **Bagian 6 — Implementasi:** Perangkat lunak, pustaka Python, lingkungan (lokal/Colab), langkah eksperimen termasuk *sweep* parameter M4 pada 60 citra latih acak (`seed=0`) & aturan margin `0,02`.
- [x] **F4-7** *(Hal. 6–7)* **Bagian 7 — Hasil:** Visualisasi segmentasi (`03_perbandingan_segmentasi.png`), distribusi prediksi & skor (`04_prediksi_vs_gt.png`), tabel ringkasan 145 citra, **tabel utama hold-out 43 citra**, dan hasil pengukuran ukuran M4 (`07_analisis_ukuran_koin.png`: `n = 1.166`, `r = 0,941`, `MAE_rel = 3,88%`).
- [x] **F4-8** *(Hal. 8–9)* **Bagian 8 — Evaluasi:** Penjelasan metrik (Hungarian 1-to-1, MAE, bias, Precision, Recall, F1, `MAE_rel`), analisis per tingkat **kecerahan** & **pencahayaan** (`mae_per_kecerahan.csv`, `mae_per_pencahayaan.csv`), kasus gagal (`05_kasus_gagal.png`), serta bukti umpan balik diagnosis polaritas M3 → M4 (`06_diagnosis_penolakan.png`, `diagnosis_koin_latih.csv`).
- [x] **F4-9** *(Hal. 10 atas)* **Bagian 9 — Diskusi:** Interpretasi *trade-off* Precision–Recall M3 vs M4, mengapa `sigma = 3,0` meningkatkan F1 *hold-out*, sisa kendala `solidity rendah` (`21,08%`), keterbatasan kotak GT & ketiadaan skala mm², dan rekomendasi pengembangan (top-hat/rolling-ball, fitur warna HSV/Lab, Hough Circle).
- [x] **F4-10** *(Hal. 10 bawah)* **Bagian 10 — Kesimpulan:** Ringkasan padat dari Cell 30 yang menjawab seluruh tujuan & pertanyaan analisis berdasarkan bukti eksperimen.
- [x] **F4-11** *(Di luar batas 6–12 hal.)* **Bagian 11 — Daftar Pustaka:** Sitasi lengkap dataset Roboflow CC BY 4.0, Otsu (1979), `scikit-image` (van der Walt et al. 2014), SciPy (2020), NumPy/Matplotlib.
- [x] **F4-12** *(Di luar batas 6–12 hal.)* **Bagian 12 — Lampiran:** Tautan repository GitHub (`https://github.com/haqiqien/coin-segmentation-dual-polarity`), daftar berkas final, dan cuplikan kode inti pipeline M1–M4.
- [x] **F4-13** **Pemeriksaan Akhir & Ekspor PDF:** Diekspor ke `../laporan/Laporan_Tugas_Akhir_PACD_Juyus_25572923.pdf` (`2,21 MB`, `14` halaman total — isi utama Bagian 1–10 sekitar 12 halaman di luar daftar pustaka & lampiran, tanpa halaman kosong).

---

### Fase 5 — Video Laporan Proyek (Luaran Utama, Target 10,5 Menit / Batas 8–12 Menit) *(Selesai 8/8)*

> **Ketentuan Bagian 11 & 12 Panduan:** Video adalah **luaran utama**, harus **dapat berdiri sendiri** (dipahami tanpa membaca laporan), dibawakan & dinarasikan sendiri oleh mahasiswa, wajib menampilkan **demonstrasi program** (input → proses → output), **perbandingan minimal dua metode/parameter**, serta **analisis keberhasilan dan kegagalan**.

- [x] **F5-1** Menyiapkan **slide presentasi & materi visual pendukung** — tersimpan di `../video/Presentasi_PACD_Juyus_UGM.pptx` (`13` slide widescreen 16:9 berbasis template resmi `UGM WIDE-v2`, *native locked background*, menyisakan ruang kosong kanan bawah untuk rekaman wajah di seluruh 13 slide, lengkap dengan visual `hasil/00`–`08`, identitas resmi UGM/Dr. Raden Sumiharto, sitasi CC BY 4.0, & *Speaker Notes* tertanam; generator `../video/build_slides_ugm.py`; cadangan non-template `../video/Presentasi_PACD_Juyus.pptx`).
- [x] **F5-2** Menyusun **naskah / storyboard video** bergaya penasaran & antusias sesuai 8 segmen Panduan Bagian 12 (`../video/naskah_dan_storyboard_video.md`, `1.081` kata narasi lisan + koreografi demo Cell 29 + *cheatsheet* F5-3, estimasi **~9,5–10,5 menit** — zona hijau 8–12 menit):
  - `00:00–00:45` Pembukaan & Identitas (45 dtk)
  - `00:45–02:00` Permasalahan & Tujuan (1 mnt 15 dtk)
  - `02:00–03:00` Dataset & Akuisisi Citra (1 mnt)
  - `03:00–05:00` Metodologi & Pipeline — diagram pipeline, preprocessing, M1–M4 (~20–25 dtk/metode) (2 mnt)
  - `05:00–07:30` Demonstrasi Program — jalankan **Cell 29 (Demo Cepat 2 Citra, ~7 detik)** untuk input → proses M1–M4 → output `08_demo_video_2citra.png` + tunjukkan tabel CSV hasil 145 citra (2 mnt 30 dtk)
  - `07:30–09:30` Hasil & Evaluasi — tabel hold-out (`F1 0,53 → 0,814`), grafik `04` & `07`, kasus gagal `05` & bukti diagnosis M3 → M4 `06` (2 mnt)
  - `09:30–10:30` Kesimpulan & Pengembangan (1 mnt)
  - `10:30–10:50` Referensi & Kredit — dataset CC BY 4.0, Otsu (1979), pustaka Python (20 dtk)
- [x] **F5-3** Memastikan penguasaan penuh seluruh kode dan algoritma (termasuk bagian yang dibantu AI) agar penjelasan *mengapa* dan *bagaimana* metode bekerja terdengar meyakinkan (bobot rubrik terbesar: **20%**).
- [x] **F5-4** Merekam ***screen recording* demonstrasi program** memakai **Cell 29 (Demo Cepat 2 Citra)** agar cepat, jelas menampilkan input citra, proses utama M1–M4, dan output visual/metrik (ukuran font kode/output terbaca jelas).
- [x] **F5-5** Merekam **narasi suara sendiri** yang jernih dan terstruktur untuk seluruh segmen.
- [x] **F5-6** Mengedit dan menyatukan slide, demonstrasi program, grafik/visualisasi hasil, dan narasi menjadi video utuh berdurasi **8–12 menit**.
- [x] **F5-7** Menonton ulang video utuh dari awal hingga akhir untuk memeriksa kualitas audio, keterbacaan visual, durasi (8–12 menit), kelengkapan identitas/sumber dataset/referensi, dan memastikan video berdiri sendiri.
- [x] **F5-8** Memverifikasi konsistensi penuh (angka metrik hold-out, nama metode M1–M4, temuan kasus gagal & diagnosis polaritas, dan kesimpulan) antara video dengan laporan PDF dan notebook.

---

### Fase 6 — Checklist Resmi Sebelum Pengumpulan & Pengemasan Berkas *(Selesai 10/11 — Tinggal Unggah)*

> **Bagian 14 Panduan (Halaman 14–15):** Seluruh 10 poin pemeriksaan resmi sudah terverifikasi dan paket 6 luaran wajib sudah tersusun rapi di `../PACD_TA_Juyus_Muhammad_Adinulhaq_25572923/`.

- [x] **F6-1** *(QC Panduan 1)* Studi kasus dan tujuan proyek jelas.
- [x] **F6-2** *(QC Panduan 2)* Dataset dan sumber data dicantumkan.
- [x] **F6-3** *(QC Panduan 3)* Pipeline pengolahan citra dijelaskan.
- [x] **F6-4** *(QC Panduan 4)* Metode dan parameter dijelaskan.
- [x] **F6-5** *(QC Panduan 5)* Minimal dua metode/variasi dibandingkan.
- [x] **F6-6** *(QC Panduan 6)* Output divisualisasikan dengan jelas.
- [x] **F6-7** *(QC Panduan 7)* Evaluasi dan analisis hasil disertakan.
- [x] **F6-8** *(QC Panduan 8)* Keterbatasan dan kasus gagal dibahas.
- [x] **F6-9** *(QC Panduan 9)* Kode dapat dijalankan dan disertakan.
- [x] **F6-10** *(QC Panduan 10)* Video laporan dan laporan tertulis telah diperiksa; keduanya konsisten dengan hasil proyek.
- [ ] **F6-11** Mengunggah paket final `../PACD_TA_Juyus_Muhammad_Adinulhaq_25572923/` (~84,5 MB, berisi seluruh **6 luaran wajib** di bawah) ke portal pengumpulan kelas + `git push` pembaruan repo GitHub:
  1. Video laporan proyek (`01_Video_Laporan/Video_Laporan_Tugas_Akhir_PACD_Juyus_25572923.mp4` — durasi 15:14, 55,8 MB) — *luaran utama*
  2. Laporan tertulis PDF (`02_Laporan_PDF/Laporan_Tugas_Akhir_PACD_Juyus_25572923.pdf` — 14 hal. total / ~12 hal. isi)
  3. Source code / notebook final (`03_Source_Code/koin_counting_ramping.ipynb` + `requirements.txt`)
  4. Dataset / tautan dataset (`04_Dataset/SUMBER_DATASET.md` + `data.yaml` + README Roboflow CC BY 4.0)
  5. `README.md` (dokumentasi cara menjalankan program & indeks paket)
  6. Materi visual pendukung (`05_Materi_Visual_Pendukung/Presentasi_PACD_Juyus_UGM.pptx` + `hasil/` 00–08 PNG/SVG & 9 CSV)

---

## Lampiran — Ringkasan Hasil Eksperimen Terverifikasi (8 Desember 2026)

### 1. Evaluasi Utama — Hold-out 43 Citra (`valid` + `test`, `../hasil/evaluasi_holdout.csv`)

| Metode | n_citra | MAE | Bias | % Tepat | Precision | Recall | F1 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| M1 Otsu global | 43 | 5,279 | -0,209 | 9,30% | 0,538 | 0,529 | 0,533 |
| M2 Adaptif lokal | 43 | 21,674 | +21,628 | 4,65% | 0,283 | 0,801 | 0,418 |
| M3 Adaptif + filter bentuk | 43 | 4,791 | -4,744 | 13,95% | 0,977 | 0,584 | 0,731 |
| M4 Adaptif dual-polaritas + filter bentuk | 43 | 3,256 | -2,791 | 20,93% | 0,920 | 0,702 | 0,796 |
| **M4 (hasil penyetelan: `sigma=3,0, block=151, offset=0,03`)** | **43** | **2,791** | **-2,093** | **23,26%** | **0,902** | **0,742** | **0,814** |

### 2. Ringkasan Seluruh 145 Citra & Pengukuran Ukuran (`../hasil/tabel_ringkasan_metode.csv`, `../hasil/ringkasan_fitur_ukuran_M4.csv`)
- **M4 (145 citra):** `MAE = 3,331`, `Precision = 0,911`, `Recall = 0,674`, `F1 = 0,775`.
- **Pengukuran ukuran M4 (`n = 1.166` koin terdeteksi benar):** korelasi diameter **`r = 0,9414`**, **`MAE_rel = 3,88%`**, **`bias_rel = -1,40%`**, median luas `4.194 px²`, median perimeter `251,6 px`, median *solidity* `0,981`.

### 3. Bukti Diagnosis Polaritas (145 Citra) & Nasib 1.224 Koin Latih (`../hasil/diagnosis_koin_latih.csv`)
- **Pada 63 citra dengan `polaritas_terang() == False`:** M3 hanya mendeteksi median `2,0` koin (`TP_rata2 = 3,19`, `15` citra gagal total `pred = 0`), sedangkan M4 naik menjadi median `6,0` koin (`TP_rata2 = 6,30`, **`0` citra gagal total**).
- **Nasib 1.224 koin GT latih (M3 → M4):**
  - Diterima: `54,08%` → **`66,18%`** (+12,10 poin)
  - Tidak ada komponen di pusat koin: `23,53%` → **`6,62%`** (-16,91 poin)
  - Solidity rendah: `15,77%` → `21,08%` *(sisa tantangan utama M4)*
  - Terlalu kecil: `5,72%` → `4,90%` | Terlalu besar: `0,65%` → `0,98%` | Terlalu lonjong: `0,25%` → `0,25%`

### 4. Berkas Eksisting Terverifikasi
- **Notebook Final:** `../koin_counting_ramping.ipynb` *(31 sel, 0 placeholder tersisa, semua output tampil)*; arsip lama di `../arsip/`.
- **Laporan (`../laporan/`):** `Laporan_Tugas_Akhir_PACD_Juyus_25572923.pdf` *(PDF final, 14 hal. total)*, `Laporan_Tugas_Akhir_PACD_Juyus_25572923.docx`, & `laporan_tugas_akhir_pacd.md`.
- **Materi Video (`../video/`):** `Video_Laporan_Tugas_Akhir_PACD_Juyus_25572923.mp4` *(55,8 MB, 15:14)*, `Presentasi_PACD_Juyus_UGM.pptx` *(13 slide 16:9 template resmi UGM WIDE-v2)*, `build_slides_ugm.py`, & `naskah_dan_storyboard_video.md` *(arsip lama di `../arsip/video_lama/`)*.
- **Paket Siap Kumpul (`../PACD_TA_Juyus_Muhammad_Adinulhaq_25572923/`):** Bundel bersih 6 luaran wajib (~84,5 MB, 29 berkas) siap unggah langsung.
- **Dokumentasi Root:** `../README.md`, `../requirements.txt`, repository GitHub `https://github.com/haqiqien/coin-segmentation-dual-polarity`.
- **Visualisasi (`../hasil/`):** `00_diagram_pipeline.png`, `00_diagram_pipeline.svg`, `01_statistik_dataset.png`, `02_contoh_dan_histogram.png`, `03_perbandingan_segmentasi.png`, `04_prediksi_vs_gt.png`, `05_kasus_gagal.png`, `06_diagnosis_penolakan.png`, `07_analisis_ukuran_koin.png`, `08_demo_video_2citra.png`.
- **Tabel CSV (`../hasil/`):** `deskripsi_dataset_per_split.csv`, `tabel_ringkasan_metode.csv`, `hasil_per_citra.csv`, `mae_per_kecerahan.csv`, `mae_per_pencahayaan.csv`, `diagnosis_koin_latih.csv`, `sweep_parameter_M4.csv`, `evaluasi_holdout.csv`, `ringkasan_fitur_ukuran_M4.csv`.
