# Coin Segmentation Dual-Polarity

[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![scikit-image](https://img.shields.io/badge/scikit--image-Classical%20CV-15803D)](https://scikit-image.org/)
[![Hold-out F1](https://img.shields.io/badge/Hold--out%20F1-0.814-1D4ED8)](#-evaluasi-hold-out-43-citra-valid--test)
[![Dataset CC BY 4.0](https://img.shields.io/badge/Dataset-CC%20BY%204.0-F59E0B)](#-sumber-dataset--atribusi-cc-by-40)
[![License: MIT](https://img.shields.io/badge/License-MIT-64748B)](./LICENSE)

**Penghitungan dan Analisis Ukuran Koin pada Citra Digital** menggunakan pipeline pengolahan citra digital klasik berbasis Python (`scikit-image`). Proyek ini membandingkan empat metode segmentasi secara progresif (**M1 Otsu Global** → **M2 Adaptif Lokal** → **M3 Adaptif + Filter Bentuk** → **M4 Adaptif Dual-Polaritas + Filter Bentuk**) pada `145` foto koin nyata (`1.731` objek) dengan latar bertekstur, gradien pencahayaan, dan bayangan, menggunakan evaluasi *hold-out* bebas kebocoran data (*data leakage*).

> **Tautan Cepat:** [Notebook Final (`koin_counting_ramping.ipynb`)](./koin_counting_ramping.ipynb) · [Laporan PDF Final](./laporan/Laporan_Tugas_Akhir_PACD_Juyus_25572923.pdf) · [Slide Presentasi (UGM)](./video/Presentasi_PACD_Juyus_UGM.pptx) · [Cara Menjalankan](#-cara-menjalankan-program)

| Informasi | Keterangan |
| :--- | :--- |
| **Mahasiswa** | Juyus Muhammad Adinulhaq (`25/572923/PPA/07202`) |
| **Program Studi** | Magister Ilmu Komputer, FMIPA Universitas Gadjah Mada |
| **Mata Kuliah** | Analisis dan Pengolahan Citra Digital (Project-Based Assignment — Kasus A) |
| **Dosen Pengampu** | Dr. Raden Sumiharto, S.Si., M.Kom. |
| **Dataset** | *Coins Counting* v1 (*Roboflow Instant 1 [Eval]*), `145` citra, `1.731` koin, **CC BY 4.0** |

---

## Ringkasan Metode & Alur Pipeline

![Diagram Alir Pipeline](./hasil/00_diagram_pipeline.png)

Empat metode dirancang secara progresif berdasarkan analisis kegagalan tahap sebelumnya:

1. **M1 — Otsu Global:** Baseline satu ambang global; rentan terhadap bayangan dan gradien pencahayaan.
2. **M2 — Threshold Adaptif Lokal:** Menyesuaikan ambang secara lokal sehingga *recall* naik tajam (`80,1%`), namun tekstur latar (karpet, serat kayu) ikut tersegmentasi menjadi banyak objek palsu.
3. **M3 — Adaptif Lokal + Filter Ukuran & Bentuk:** Menyaring kandidat berdasarkan rentang luas (diestimasi khusus dari split `train`), *solidity* `>= 0,85`, dan eksentrisitas `<= 0,90`. *Precision* melonjak ke **`97,7%`**, tetapi diagnosis membuktikan asumsi polaritas tunggal (`polaritas_terang()`) terbalik pada `63/145` citra berbayangan (`15` citra gagal total `pred = 0`).
4. **M4 — Adaptif Dual-Polaritas + Filter Bentuk (Umpan Balik Diagnosis M3):** Menjalankan segmentasi adaptif + penyaringan bentuk pada kedua arah polaritas (koin lebih terang & lebih gelap dari latar lokalnya), lalu menggabungkan kandidat tanpa duplikat (`overlap <= 0,30`, prioritas *solidity* tertinggi).

---

## Evaluasi Hold-out: 43 Citra (`valid + test`)

Seluruh estimasi rentang luas dan *sweep* parameter (`60` citra latih acak, aturan margin `+0,02`) dilakukan terpisah hanya pada split `train`. Angka utama dari [`hasil/evaluasi_holdout.csv`](./hasil/evaluasi_holdout.csv):

| Metode | n_citra | MAE | Bias | % Tepat | Precision | Recall | F1 |
| :--- | :---: | :---: | :---: | :---: | :---: | :---: | :---: |
| M1 Otsu global | 43 | 5,279 | -0,209 | 9,30% | 0,538 | 0,529 | 0,533 |
| M2 Adaptif lokal | 43 | 21,674 | +21,628 | 4,65% | 0,283 | 0,801 | 0,418 |
| M3 Adaptif + filter bentuk | 43 | 4,791 | -4,744 | 13,95% | **0,977** | 0,584 | 0,731 |
| M4 Adaptif dual-polaritas + filter bentuk | 43 | 3,256 | -2,791 | 20,93% | 0,920 | 0,702 | 0,796 |
| **M4 (hasil penyetelan: `sigma=3,0, block=151, offset=0,03`)** | **43** | **2,791** | **-2,093** | **23,26%** | 0,902 | **0,742** | **0,814** |

### Temuan Kunci Lainnya
- **Pengukuran Ukuran Relatif (M4, `n = 1.166` koin di 145 citra):** korelasi diameter ekuivalen terhadap pendekatan kotak GT **`r = 0,9414`**, **`MAE_rel = 3,88%`**, **`bias_rel = -1,40%`**, median luas `4.194 px²`, median perimeter `251,6 px` ([`hasil/ringkasan_fitur_ukuran_M4.csv`](./hasil/ringkasan_fitur_ukuran_M4.csv)).
- **Dampak Dual-Polaritas (M3 → M4):** citra gagal total (`pred = 0`) turun dari **`16` → `0`**, dan koin latih tanpa komponen pusat turun dari **`23,53%` → `6,62%`** ([`hasil/diagnosis_koin_latih.csv`](./hasil/diagnosis_koin_latih.csv)).

### Galeri Visualisasi

| Perbandingan Metrik & Distribusi Prediksi | Diagnosis Polaritas M3 vs Penyelamatan M4 |
| :---: | :---: |
| ![Perbandingan Metrik](./hasil/04_prediksi_vs_gt.png) | ![Diagnosis M3 vs M4](./hasil/06_diagnosis_penolakan.png) |

| Analisis Fitur Ukuran, Luas, & Perimeter (M4) | Demo Cepat 2 Citra Representatif (M1–M4) |
| :---: | :---: |
| ![Analisis Ukuran M4](./hasil/07_analisis_ukuran_koin.png) | ![Demo Cepat 2 Citra](./hasil/08_demo_video_2citra.png) |

---

## Struktur Repository

```text
coin-segmentation-dual-polarity/
├── koin_counting_ramping.ipynb                    # Notebook final (31 sel: M1–M4, diagnosis, hold-out, demo)
├── laporan/
│   └── Laporan_Tugas_Akhir_PACD_Juyus_25572923.pdf  # Laporan ilmiah final (14 halaman total)
├── video/
│   └── Presentasi_PACD_Juyus_UGM.pptx               # Slide presentasi 16:9 (13 slide, template UGM)
├── hasil/                                         # Seluruh keluaran terverifikasi (10 grafik & 9 CSV)
│   ├── 00_diagram_pipeline.png / .svg
│   ├── 01_statistik_dataset.png ... 08_demo_video_2citra.png
│   ├── evaluasi_holdout.csv
│   ├── tabel_ringkasan_metode.csv
│   └── ... (7 berkas CSV evaluasi lainnya)
├── requirements.txt                               # Dependensi Python
├── LICENSE                                        # Lisensi MIT (kode) & catatan CC BY 4.0 (dataset)
├── .gitignore
└── README.md
```

*(Catatan: dataset mentah `data/` (~260 MB) dan berkas video `.mp4` tidak disimpan di GitHub agar ukuran repository tetap ringkas.)*

---

## Cara Menjalankan Program

### 1. Komputer Lokal
1. **Clone repository dan pasang pustaka:**
   ```bash
   git clone https://github.com/haqiqien/coin-segmentation-dual-polarity.git
   cd coin-segmentation-dual-polarity
   pip install -r requirements.txt
   ```
2. **Siapkan dataset:**
   - Unduh **Coins Counting v1 (format YOLOv8)** dari [Roboflow Universe](https://universe.roboflow.com/tryannotation-gakce/coins-counting-q775h/dataset/1), lalu ekstrak ke `data/coins-counting/` (berisi `train/`, `valid/`, `test/`, dan `data.yaml`).
   - *(Opsional uji cepat tanpa mengunduh dataset)*: ubah `USE_DEMO = True` pada **Cell 4** untuk mencoba pipeline memakai data sintetis.
3. **Jalankan notebook:**
   ```bash
   jupyter notebook koin_counting_ramping.ipynb
   ```
   Gunakan **Restart & Run All** untuk mereproduksi seluruh hasil, atau jalankan **Cell 29** untuk demo cepat 2 citra (~7 detik).

### 2. Google Colab
1. Unggah `koin_counting_ramping.ipynb` dan arsip ZIP dataset Roboflow ke Google Drive.
2. Buka di Google Colab, sesuaikan variabel `BASE` pada **Cell 2**, lalu jalankan seluruh sel.

---

## Sumber Dataset & Atribusi (CC BY 4.0)

> TryAnnotation. (2025). *Coins Counting Computer Vision Dataset* [Open Source Dataset, v1 "Roboflow Instant 1 [Eval]"]. Roboflow Universe. https://universe.roboflow.com/tryannotation-gakce/coins-counting-q775h/dataset/1 (diakses 27 November 2026). Lisensi: **CC BY 4.0**.

## Referensi Utama
- Otsu, N. (1979). A Threshold Selection Method from Gray-Level Histograms. *IEEE Transactions on Systems, Man, and Cybernetics*, 9(1), 62–66.
- van der Walt, S., et al. (2014). scikit-image: image processing in Python. *PeerJ*, 2, e453.
- Virtanen, P., et al. (2020). SciPy 1.0: fundamental algorithms for scientific computing in Python. *Nature Methods*, 17, 261–272.
