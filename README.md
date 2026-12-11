# Coin Segmentation Dual-Polarity: Penghitungan dan Analisis Ukuran Koin pada Citra Digital

Pipeline pengolahan citra digital klasik berbasis Python (`scikit-image`) untuk menghitung jumlah dan mengukur ukuran relatif koin pada foto nyata dengan latar bertekstur, gradien pencahayaan, dan bayangan. Proyek ini membandingkan empat metode segmentasi progresif (**M1 Otsu Global** → **M2 Adaptif Lokal** → **M3 Adaptif + Filter Bentuk** → **M4 Adaptif Dual-Polaritas + Filter Bentuk**) dengan evaluasi *hold-out* bebas kebocoran data (*data leakage*).

- **Mata Kuliah:** Analisis dan Pengolahan Citra Digital (Project-Based Assignment, Kasus A)
- **Mahasiswa:** Juyus Muhammad Adinulhaq (`25/572923/PPA/07202`)
- **Dataset:** *Coins Counting* v1 ("Roboflow Instant 1 [Eval]"), `145` citra, `1.731` koin, lisensi **CC BY 4.0**
- **Notebook Final:** [`koin_counting_ramping.ipynb`](./koin_counting_ramping.ipynb)
- **Laporan PDF Final:** [`laporan/Laporan_Tugas_Akhir_PACD_Juyus_25572923.pdf`](./laporan/Laporan_Tugas_Akhir_PACD_Juyus_25572923.pdf)
- **Materi Presentasi:** [`video/Presentasi_PACD_Juyus_UGM.pptx`](./video/Presentasi_PACD_Juyus_UGM.pptx) *(video laporan: `Video_Laporan_Tugas_Akhir_PACD_Juyus_25572923.mp4`)*

---

## Ringkasan Metode & Hasil Utama

![Diagram Alir Pipeline](./hasil/00_diagram_pipeline.png)

Setiap metode disusun secara progresif untuk menjawab kelemahan metode sebelumnya:

1. **M1 (Otsu Global):** Baseline satu ambang global; sensitif terhadap bayangan dan pencahayaan tidak merata.
2. **M2 (Threshold Adaptif Lokal):** Mengikuti variasi iluminasi lokal sehingga *recall* naik tajam, namun tekstur latar (karpet, serat kayu) ikut tersegmentasi menjadi puluhan objek palsu.
3. **M3 (Adaptif Lokal + Filter Ukuran & Bentuk):** Menyaring kandidat berdasarkan rentang luas (diestimasi khusus dari split `train`), *solidity* `>= 0,85`, dan eksentrisitas `<= 0,90`. *Precision* melesat ke `97,7%`, tetapi diagnosis kegagalan membuktikan asumsi polaritas tunggal (`polaritas_terang()`) terbalik pada `63/145` citra berbayangan (`15` citra gagal total `pred = 0`).
4. **M4 (Adaptif Dual-Polaritas + Filter Bentuk, Umpan Balik Diagnosis M3):** Menjalankan segmentasi adaptif + filter bentuk pada kedua arah polaritas (koin lebih terang dan lebih gelap dari latar lokalnya), lalu menggabungkan kandidat tanpa duplikat (`overlap <= 0,30`, prioritas *solidity* tertinggi).

### Evaluasi Hold-out: 43 Citra (`valid + test`, [`hasil/evaluasi_holdout.csv`](./hasil/evaluasi_holdout.csv))

| Metode | n_citra | MAE | Bias | % Tepat | Precision | Recall | F1 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| M1 Otsu global | 43 | 5,279 | -0,209 | 9,30% | 0,538 | 0,529 | 0,533 |
| M2 Adaptif lokal | 43 | 21,674 | +21,628 | 4,65% | 0,283 | 0,801 | 0,418 |
| M3 Adaptif + filter bentuk | 43 | 4,791 | -4,744 | 13,95% | **0,977** | 0,584 | 0,731 |
| M4 Adaptif dual-polaritas + filter bentuk | 43 | 3,256 | -2,791 | 20,93% | 0,920 | 0,702 | 0,796 |
| **M4 (hasil penyetelan: `sigma=3,0, block=151, off=0,03`)** | **43** | **2,791** | **-2,093** | **23,26%** | 0,902 | **0,742** | **0,814** |

- **Pengukuran Ukuran Relatif (M4, `n = 1.166` koin terdeteksi benar di 145 citra):** korelasi diameter ekuivalen terhadap pendekatan kotak GT **`r = 0,9414`**, **`MAE_rel = 3,88%`**, **`bias_rel = -1,40%`**, median luas `4.194 px²`, median perimeter `251,6 px` ([`hasil/ringkasan_fitur_ukuran_M4.csv`](./hasil/ringkasan_fitur_ukuran_M4.csv)).
- **Dampak Dual-Polaritas (M3 → M4):** citra gagal total (`pred = 0`) turun dari **`16` → `0`**, dan koin latih tanpa komponen di pusat anjlok dari **`23,53%` → `6,62%`** ([`hasil/diagnosis_koin_latih.csv`](./hasil/diagnosis_koin_latih.csv)).

### Cuplikan Visualisasi

| Perbandingan Metrik & Distribusi Prediksi | Diagnosis Polaritas M3 vs Penyelamatan M4 |
| :---: | :---: |
| ![Perbandingan Metrik](./hasil/04_prediksi_vs_gt.png) | ![Diagnosis M3 vs M4](./hasil/06_diagnosis_penolakan.png) |

---

## Struktur Repository

```text
coin-segmentation-dual-polarity/
├── koin_counting_ramping.ipynb              # Notebook final (31 sel, 4 metode M1 s.d. M4 + demo cepat video)
├── hasil/                                   # Seluruh keluaran terverifikasi (diagram pipeline, 8 PNG & 9 CSV)
│   ├── 00_diagram_pipeline.png              # Diagram alir pipeline (300 DPI)
│   ├── 00_diagram_pipeline.svg              # Diagram alir pipeline (vektor)
│   ├── 01_statistik_dataset.png
│   ├── 02_contoh_dan_histogram.png
│   ├── 03_perbandingan_segmentasi.png
│   ├── 04_prediksi_vs_gt.png
│   ├── 05_kasus_gagal.png
│   ├── 06_diagnosis_penolakan.png
│   ├── 07_analisis_ukuran_koin.png
│   ├── 08_demo_video_2citra.png
│   ├── evaluasi_holdout.csv
│   ├── tabel_ringkasan_metode.csv
│   └── ... (7 berkas CSV analisis lainnya)
├── laporan/                                 # Laporan tertulis final (PDF, DOCX, Markdown)
│   ├── Laporan_Tugas_Akhir_PACD_Juyus_25572923.pdf
│   ├── Laporan_Tugas_Akhir_PACD_Juyus_25572923.docx
│   └── laporan_tugas_akhir_pacd.md
├── video/                                   # Slide presentasi, naskah, & video laporan (MP4 di-ignore GitHub)
│   ├── Presentasi_PACD_Juyus_UGM.pptx
│   ├── naskah_dan_storyboard_video.md
│   └── build_slides_ugm.py
├── pacd-ta/                                 # Checklist & tracker progres interaktif
│   ├── CHECKLIST_TUGAS_AKHIR.md
│   └── tracker.html
├── panduan dan deskripsi tugas akhir pacd.pdf
├── panduan dan deskripsi tugas akhir pacd.md
├── requirements.txt
├── .gitignore
└── README.md
```

*(Catatan: folder `data/`, arsip ZIP dataset ~250 MB, video `.mp4`, dan folder bundel pengumpulan `PACD_TA_Juyus_Muhammad_Adinulhaq_25572923/` tidak diunggah ke GitHub karena ukuran berkas; lihat bagian Dataset di bawah untuk cara mengunduh ulang dataset.)*

---

## Cara Menjalankan Program

### 1. Menjalankan di Komputer Lokal
1. **Clone repository dan pasang pustaka:**
   ```bash
   git clone https://github.com/haqiqien/coin-segmentation-dual-polarity.git
   cd coin-segmentation-dual-polarity
   pip install -r requirements.txt
   ```
2. **Siapkan dataset:**
   - Unduh dataset **Coins Counting v1 (format YOLOv8)** dari [Roboflow Universe](https://universe.roboflow.com/tryannotation-gakce/coins-counting-q775h/dataset/1), lalu ekstrak ke folder `data/coins-counting/` sehingga berisi subfolder `train/`, `valid/`, `test/`, serta `data.yaml`.
   - *(Opsional uji cepat tanpa unduh dataset)*: ubah `USE_DEMO = True` pada Cell 4 untuk mencoba pipeline menggunakan data sintetis.
3. **Jalankan notebook:**
   ```bash
   jupyter notebook koin_counting_ramping.ipynb
   ```
   Jalankan seluruh sel secara berurutan (*Restart & Run All*). Untuk demonstrasi cepat (2 citra representatif, ~7 detik), jalankan **Cell 29**.

### 2. Menjalankan di Google Colab
1. Unggah `koin_counting_ramping.ipynb` dan arsip ZIP dataset (`Coins Counting.v1-roboflow-instant-1--eval-.yolov8.zip`) ke Google Drive.
2. Buka notebook di Google Colab, sesuaikan variabel `BASE` pada **Cell 2** ke lokasi folder Drive Anda, lalu jalankan seluruh sel. Notebook akan otomatis mendeteksi lingkungan Colab dan mengekstrak dataset ke disk lokal `/content/data/coins-counting`.

---

## Sumber Dataset & Atribusi (CC BY 4.0)

Dataset publik yang digunakan tidak disertakan dalam repository ini dan dapat diunduh langsung dari Roboflow Universe:

> TryAnnotation. (2025). *Coins Counting Computer Vision Dataset* [Open Source Dataset, v1 "Roboflow Instant 1 [Eval]"]. Roboflow Universe. https://universe.roboflow.com/tryannotation-gakce/coins-counting-q775h/dataset/1 (diakses 27 November 2026). Lisensi: **CC BY 4.0**.

## Referensi Utama
- Otsu, N. (1979). A Threshold Selection Method from Gray-Level Histograms. *IEEE Transactions on Systems, Man, and Cybernetics*, 9(1), hal. 62 s.d. 66.
- van der Walt, S., et al. (2014). scikit-image: image processing in Python. *PeerJ*, 2, e453.
- Virtanen, P., et al. (2020). SciPy 1.0: fundamental algorithms for scientific computing in Python. *Nature Methods*, 17, hal. 261 s.d. 272.
