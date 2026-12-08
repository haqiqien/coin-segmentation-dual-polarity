PROJECT-BASED ASSIGNMENT
ANALISIS DAN PENGOLAHAN
CITRA DIGITAL
Pilih Studi Kasus • Analisis • Implementasi • Evaluasi
Mahasiswa bebas memilih studi kasus sesuai minat.
Setiap proyek harus menerapkan metode pengolahan citra digital dan menunjukkan hasil
yang terukur.
Proyek Sekilas
Bentuk kerja Individu: setiap mahasiswa mengerjakan satu proyek sendiri
Pilihan kasus 9 studi kasus siap pilih (A–I) dan 1 usulan mahasiswa (J)
Luaran utama Video laporan proyek berdurasi 8–12 menit
Luaran pendukung Laporan PDF 6–12 halaman, kode/notebook, dataset, README
Syarat inti Pipeline lengkap dan perbandingan minimal dua metode atau variasi
Penilaian 85% aspek teknis, 15% kualitas penyajian
Project-Based Assignment | Analisis dan Pengolahan Citra Digital | Halaman 1

1. Deskripsi Proyek
Pada proyek ini, setiap mahasiswa bekerja secara individu untuk menyelesaikan permasalahan nyata
menggunakan teknik Analisis dan Pengolahan Citra Digital. Mahasiswa memilih sendiri satu studi kasus
dari daftar yang tersedia atau mengusulkan kasus lain yang relevan, kemudian merancang pipeline,
mengimplementasikan algoritma, menganalisis hasil, dan mengevaluasi kinerja metode yang digunakan.
Proyek  menekankan  pemahaman  proses, alasan  pemilihan  metode,  eksperimen,  dan  interpretasi
hasil—bukan sekadar menjalankan kode atau menampilkan hasil.
Dengan kata lain, proyek ini melatih cara berpikir seorang analis citra: melihat sebuah masalah nyata,
menerjemahkannya menjadi rangkaian langkah pengolahan, lalu membuktikan dengan data bahwa
langkah-langkah tersebut bekerja—dan menjelaskan dengan jujur kapan langkah itu gagal.
2. Tujuan Pembelajaran
Setelah menyelesaikan proyek ini, mahasiswa diharapkan mampu:
•  Mengidentifikasi permasalahan yang dapat diselesaikan melalui analisis citra digital.
•  Mengumpulkan atau memilih dataset citra yang sesuai dan menjelaskan karakteristiknya.
•  Merancang pipeline pengolahan citra secara sistematis.
•  Mengimplementasikan dan membandingkan minimal dua pendekatan/metode yang relevan.
•  Mengekstraksi informasi citra, melakukan analisis, serta mengukur hasil.
•
Menyampaikan hasil, keterbatasan, dan peluang pengembangan secara ilmiah.
3. Pilihan Studi Kasus
Pilih satu studi kasus berikut. Mahasiswa juga boleh mengajukan studi kasus baru dengan persetujuan
dosen.
Kolom Metode Awal adalah titik berangkat, bukan batasan. Mahasiswa boleh memakai metode lain
selama relevan dengan materi kuliah dan alasan pemilihannya dijelaskan.
| Kode / Studi Kasus  | Permasalahan  | Contoh Data  | Metode Awal  |
| ------------------- | ------------- | ------------ | ------------ |
Menghitung objek dan
|                      |                         | Koin, biji, komponen   | Thresholding, morphology,  |
| -------------------- | ----------------------- | ---------------------- | -------------------------- |
| A. Penghitungan dan  | mengukur ukuran, luas,  |                        |                            |
|                      |                         | elektronik, partikel,  | connected components,      |
Pengukuran Objek
perimeter, atau distribusi
|     |     | produk kecil.  | contour, shape features.  |
| --- | --- | -------------- | ------------------------- |
objek pada citra.
|                    | Memisahkan area daun dan      | Daun tanaman dengan  |                         |
| ------------------ | ----------------------------- | -------------------- | ----------------------- |
| B. Segmentasi dan  |                               |                      | Color space HSV/Lab,    |
|                    | area gejala/kerusakan, lalu   | bercak, perubahan    |                         |
| Analisis Penyakit  |                               |                      | thresholding, K-means,  |
|                    | menghitung luas atau tingkat  | warna, atau          |                         |
| Daun               |                               |                      | morphology, contour.    |
|                    | kerusakan.                    | kerusakan.           |                         |
Project-Based Assignment  |  Analisis dan Pengolahan Citra Digital  |  Halaman 2

| Kode / Studi Kasus  | Permasalahan              | Contoh Data       | Metode Awal        |
| ------------------- | ------------------------- | ----------------- | ------------------ |
|                     | Mendeteksi cacat seperti  | Permukaan logam,  | Enhancement, edge  |
C. Deteksi Cacat  goresan, retak, lubang,  plastik, tekstil, PCB,  detection, thresholding,
Produk/Permukaan  noda, atau ketidakteraturan  atau produk  texture/shape features,
|     | permukaan.  | manufaktur.  | classification.  |
| --- | ----------- | ------------ | ---------------- |
Menentukan tingkat
|                  |                              | Pisang, tomat,       | HSV/Lab, color histogram,   |
| ---------------- | ---------------------------- | -------------------- | --------------------------- |
| D. Klasifikasi   | kematangan buah              |                      |                             |
|                  |                              | mangga, jeruk, atau  | segmentation, feature       |
| Kematangan Buah  | berdasarkan warna, tekstur,  |                      |                             |
|                  |                              | buah lainnya.        | extraction, rule-based/ML.  |
atau fitur visual.
|                    | Memisahkan objek sel,     | Citra sel atau objek  |                                 |
| ------------------ | ------------------------- | --------------------- | ------------------------------- |
| E. Segmentasi dan  |                           |                       | Filtering, adaptive threshold,  |
|                    | menghitung sel, dan       | mikroskopis yang      |                                 |
| Analisis Sel       |                           |                       | morphology, distance            |
|                    | menganalisis ukuran atau  | tersedia secara       |                                 |
| Mikroskopis        |                           |                       | transform, watershed.           |
|                    | bentuknya.                | terbuka.              |                                 |
Denoising, contrast
|     | Memperbaiki dokumen hasil  | Foto nota, formulir,  |     |
| --- | -------------------------- | --------------------- | --- |
enhancement, edge
| F. Digitalisasi dan  | foto: menghilangkan noise,  | halaman buku, atau  |     |
| -------------------- | --------------------------- | ------------------- | --- |
detection, contour,
Perbaikan Dokumen
|     | meningkatkan kontras, dan  | dokumen yang  |     |
| --- | -------------------------- | ------------- | --- |
perspective transform, OCR
|     | mengoreksi perspektif.  | miring/kurang terang.  |     |
| --- | ----------------------- | ---------------------- | --- |
opsional.
Memisahkan biji, mengukur
Segmentation, contour,
| G. Analisis Kualitas  | dimensi, dan  | Beras, jagung, kacang,  |     |
| --------------------- | ------------- | ----------------------- | --- |
shape/size features,
| Beras/Biji-bijian  | mengklasifikasikan biji utuh,  | atau biji-bijian.  |     |
| ------------------ | ------------------------------ | ------------------ | --- |
clustering/classification.
patah, atau kategori kualitas.
ROI, background subtraction
| H. Penghitungan       | Menghitung objek pada citra     |                            |                          |
| --------------------- | ------------------------------- | -------------------------- | ------------------------ |
|                       |                                 | Citra jalan, parkir, atau  | (video),                 |
| Kendaraan atau Objek  | atau video dan menganalisis     |                            |                          |
|                       |                                 | video lalu lintas.         | threshold/segmentation,  |
| Lalu Lintas           | distribusi jenis/ukuran objek.  |                            |                          |
tracking/counting.
Enhancement,
|     | Melakukan segmentasi atau  | Citra X-ray,  |     |
| --- | -------------------------- | ------------- | --- |
segmentation, feature
| I. Analisis Citra Medis  | analisis fitur pada citra  | ultrasound, fundus,  |     |
| ------------------------ | -------------------------- | -------------------- | --- |
extraction, evaluasi;
| Sederhana  | medis dengan dataset publik  | atau citra medis lain  |     |
| ---------- | ---------------------------- | ---------------------- | --- |
interpretasi klinis tidak
|     | dan tujuan edukatif.  | yang sesuai.  |     |
| --- | --------------------- | ------------- | --- |
diperkenankan.
Citra lingkungan,
|     | Mahasiswa mengusulkan  |     | Metode harus relevan  |
| --- | ---------------------- | --- | --------------------- |
fasilitas, makanan,
J. Studi Kasus Usulan  masalah lain yang relevan  dengan materi kuliah dan
benda, pertanian,
Mahasiswa
|     | dengan pengolahan citra  |     | disetujui dosen sebelum  |
| --- | ------------------------ | --- | ------------------------ |
dokumen, atau objek
|     | digital.  |     | implementasi.  |
| --- | --------- | --- | -------------- |
lain.

Project-Based Assignment  |  Analisis dan Pengolahan Citra Digital  |  Halaman 3

Tips memilih studi kasus
Data dulu, baru ide. Pilih kasus yang datanya benar-benar bisa Anda peroleh dalam minggu pertama,
baik dari dataset publik maupun pemotretan sendiri.
Pikirkan cara mengukur. Kasus yang memiliki ground truth (jumlah objek, label kelas, atau mask) jauh
lebih mudah dievaluasi secara kuantitatif.
Batasi ruang lingkup. Satu masalah yang dikerjakan tuntas dan dianalisis mendalam lebih bernilai
daripada banyak fitur yang dangkal.
Ilustrasi Pilihan Studi Kasus
Ilustrasi berikut memberi gambaran seperti apa input dan hasil yang dapat diharapkan dari setiap studi
kasus. Semua hasil diperoleh dengan menjalankan pipeline sederhana menggunakan Python;
mahasiswa diharapkan mengembangkan pendekatan yang lebih matang sesuai data masing-masing.
A Penghitungan dan
Pengukuran Objek
Koin disegmentasi dengan threshold
adaptif dan morfologi, lalu dihitung
dengan connected components.
Luas setiap objek dapat dikonversi
ke mm² jika skala citra diketahui.
B Segmentasi dan Analisis
Penyakit Daun
Daun dipisahkan dari latar memakai
kanal saturasi HSV, lalu bercak
dikenali dari hue yang menyimpang
dari hijau. Tingkat kerusakan = luas
bercak ÷ luas daun.
C Deteksi Cacat
Produk/Permukaan
Black top-hat menonjolkan detail
gelap yang lebih kecil dari elemen
struktur, sehingga retak terlihat jelas
di antara pola tekstur yang berulang.
Project-Based Assignment | Analisis dan Pengolahan Citra Digital | Halaman 4

D Klasifikasi Kematangan
Buah
Setiap buah disegmentasi, lalu
median hue dipakai sebagai fitur.
Aturan ambang (rule-based) atau
model ML menentukan kelas
kematangan.
E Segmentasi dan Analisis Sel
Mikroskopis
Dekonvolusi warna (HED)
memisahkan inti sel berwarna biru
dari pewarna cokelat. Distance
transform + watershed memisahkan
inti yang saling menempel.
F Digitalisasi dan Perbaikan
Dokumen
Empat sudut dokumen dipakai
untuk transformasi perspektif, lalu
binarisasi adaptif Sauvola
mengatasi pencahayaan yang tidak
merata.
G Analisis Kualitas Beras/Biji-
bijian
Biji disegmentasi dengan Otsu.
Panjang sumbu mayor tiap biji
dibandingkan dengan median
panjang untuk membedakan biji
utuh dan patah.
H Penghitungan Kendaraan
atau Objek Lalu Lintas
Selisih antara frame dan citra jalan
kosong (background subtraction)
memunculkan kendaraan; setiap
objek diberi kotak dan nomor.
Project-Based Assignment | Analisis dan Pengolahan Citra Digital | Halaman 5

I Analisis Citra Medis
Sederhana
Kanal hijau citra fundus diperkuat
dengan CLAHE, lalu filter Sato
menonjolkan struktur memanjang
seperti pembuluh darah. Hanya
untuk tujuan edukatif, tanpa
interpretasi klinis.
J Studi Kasus Usulan
Mahasiswa
Contoh usulan bebas: K-means
pada ruang warna L*a*b* membagi
citra minuman menjadi area dengan
warna serupa, misalnya untuk
menakar isi cangkir.
Gambar 1. Ilustrasi input dan hasil untuk setiap pilihan studi kasus. B, D, G, dan H memakai citra sintetis; A, C, E, F, I, dan
J memakai citra contoh pustaka scikit-image (C dan F diberi cacat dan distorsi buatan).
4. Ketentuan Proyek
Ketentuan berikut berlaku untuk semua studi kasus dan menjadi dasar pemeriksaan kelayakan proyek.
1. Setiap mahasiswa memilih satu studi kasus dan menyampaikan judul serta deskripsi singkat
permasalahan.
2. Proyek dikerjakan secara individu. Diskusi konsep dengan teman diperbolehkan, tetapi kode,
video, dan laporan harus merupakan hasil kerja sendiri.
3. Studi kasus harus memiliki data citra yang dapat diakses dan cukup untuk eksperimen.
4. Dataset dapat berasal dari pengambilan gambar mandiri atau sumber dataset publik. Cantumkan
sumber dan lisensi/ketentuan penggunaan bila tersedia.
5. Implementasi menggunakan Python disarankan, dengan OpenCV, NumPy, Matplotlib, scikit-
image, atau pustaka lain yang relevan.
6. Pipeline wajib mencakup akuisisi/penentuan dataset, preprocessing, metode
pengolahan/segmentasi, analisis fitur atau hasil, dan evaluasi.
7. Gunakan minimal dua metode atau variasi pendekatan pada satu tahapan penting untuk
dibandingkan, kecuali studi kasus yang disetujui dosen memiliki alasan khusus.
8. Mahasiswa harus menjelaskan parameter, alasan pemilihan metode, hasil yang berhasil dan
gagal, serta keterbatasan sistem.
9. Penggunaan AI coding assistant diperbolehkan sesuai aturan kelas, tetapi mahasiswa wajib
memahami, memverifikasi, dan mampu menjelaskan seluruh kode yang digunakan.
10. Proyek tidak boleh hanya berupa aplikasi GUI atau demonstrasi tanpa analisis algoritma.
11. Studi kasus usulan harus memperoleh persetujuan dosen sebelum dikerjakan.
Project-Based Assignment | Analisis dan Pengolahan Citra Digital | Halaman 6

5. Tahapan Pengerjaan
Proyek dikerjakan melalui delapan tahap yang saling berurutan. Tiga tahap pertama membangun
pemahaman terhadap masalah dan data, tiga tahap berikutnya merupakan inti pengolahan citra, dan
dua tahap terakhir mengukur hasil serta menarik simpulan.
Gambar 2. Delapan tahap pengerjaan proyek, dikelompokkan menjadi tiga fase.
Tahap 1 — Pemilihan Studi Kasus: Tentukan kasus, rumuskan masalah, tujuan, pertanyaan analisis,
dan output yang diharapkan.
Tahap 2 — Dataset dan Akuisisi Citra: Jelaskan sumber dataset, jumlah citra, resolusi, variasi, kondisi
pencahayaan, dan karakteristik objek.
Tahap 3 — Analisis Awal: Tampilkan citra asli, histogram atau visualisasi awal, serta identifikasi
tantangan pada data.
Tahap 4 — Preprocessing: Terapkan metode yang diperlukan, misalnya resizing, grayscale/color
conversion, filtering, enhancement, atau noise removal.
Tahap 5 — Pengolahan/Segmentasi: Implementasikan metode inti. Bandingkan minimal dua metode
atau variasi parameter.
Tahap 6 — Feature Extraction / Pengukuran: Ekstrak fitur yang relevan, misalnya warna, bentuk,
ukuran, tekstur, intensitas, atau fitur lainnya.
Tahap 7 — Evaluasi: Gunakan metrik yang sesuai. Jika tersedia ground truth, gunakan metrik
kuantitatif; jika tidak, jelaskan evaluasi alternatif dan keterbatasannya.
Tahap 8 — Kesimpulan: Simpulkan metode terbaik, hasil, keterbatasan, dan rekomendasi
pengembangan.
Contoh Penerapan Singkat: Penghitungan Koin (Studi Kasus A)
Agar gambaran tahapan lebih konkret, berikut contoh kecil menggunakan citra coins bawaan pustaka
scikit-image. Citra ini memuat 24 koin dengan pencahayaan yang tidak merata: sisi kiri atas lebih gelap
daripada sisi kanan bawah. Contoh ini hanya ilustrasi alur kerja, bukan standar jawaban.
Project-Based Assignment | Analisis dan Pengolahan Citra Digital | Halaman 7

Gambar 3. Alur Tahap 3–6 pada citra koin: analisis histogram, preprocessing, segmentasi, morfologi, dan penghitungan
objek.
Histogram (b) menunjukkan dua puncak: latar gelap dan koin terang. Otsu memilih ambang T = 103 di
antara keduanya. Gaussian blur (c) mengurangi detail ukiran koin agar hasil segmentasi tidak berlubang.
Operasi opening, hole filling, dan penghapusan objek kecil (d) merapikan mask, lalu connected
component labeling (e) menghitung dan menandai setiap koin.
Tahap 5 mewajibkan perbandingan minimal dua metode. Gambar berikut membandingkan threshold
global (Otsu) dengan threshold adaptif lokal pada citra yang sama.
Gambar 4. Perbandingan dua metode segmentasi pada citra yang sama.
Otsu global hanya menemukan 21 dari 24 koin. Tiga koin di baris atas sebelah kiri berada di area yang
lebih gelap, sehingga intensitasnya jatuh di bawah ambang tunggal. Threshold adaptif menghitung
ambang berbeda untuk setiap lingkungan piksel, sehingga semua 24 koin terdeteksi. Analisis seperti
inilah yang diharapkan dalam laporan: bukan hanya angka, tetapi penjelasan mengapa satu metode
gagal dan metode lain berhasil.
Project-Based Assignment | Analisis dan Pengolahan Citra Digital | Halaman 8

Potongan kode inti contoh di atas (Python + scikit-image)
from skimage import data, filters, morphology, measure, segmentation
from scipy import ndimage as ndi
img = data.coins()
blur = filters.gaussian(img, sigma=1.5, preserve_range=True)
mask_otsu = blur > filters.threshold_otsu(blur) # metode 1
mask_local = blur > filters.threshold_local(blur, 101, offset=-8) # metode 2
def bersihkan(m):
m = morphology.opening(m, morphology.disk(3))
m = ndi.binary_fill_holes(m)
m = morphology.remove_small_objects(m, max_size=300)
return segmentation.clear_border(m)
for nama, m in [('Otsu', mask_otsu), ('Adaptif', mask_local)]:
print(nama, measure.label(bersihkan(m)).max(), 'objek') # 21 vs 24
6. Pipeline Minimum yang Harus Ditunjukkan
Apa pun studi kasus yang dipilih, setiap proyek harus memperlihatkan enam komponen pipeline berikut.
Komponen Metode Inti menjadi pusat penilaian karena di sinilah perbandingan dua metode atau variasi
dilakukan.
Gambar 5. Pipeline minimum proyek. Hasil evaluasi dipakai kembali untuk memperbaiki metode.
Komponen Persyaratan
Input Citra asli dan deskripsi dataset
Preprocessing Minimal satu teknik yang relevan; jelaskan alasan
Metode inti Minimal satu metode pengolahan/segmentasi; bandingkan dua metode/variasi
Ukuran, warna, bentuk, tekstur, counting, klasifikasi, atau hasil lain sesuai
Feature / analisis
kasus
Output Visualisasi hasil yang jelas (overlay/mask/contour/label/tabel)
Project-Based Assignment | Analisis dan Pengolahan Citra Digital | Halaman 9

Komponen Persyaratan
Evaluasi Metrik atau evaluasi terstruktur dan analisis kegagalan
7. Evaluasi dan Metrik
Pilih metrik sesuai tujuan studi kasus. Tidak semua proyek harus menggunakan metrik yang sama.
Tujuan Metrik / Evaluasi yang Disarankan
Segmentasi IoU, Dice coefficient, pixel accuracy, precision/recall jika ground truth tersedia
Deteksi/counting Counting error, MAE jumlah objek, precision/recall jika label tersedia
Klasifikasi Accuracy, precision, recall, F1-score, confusion matrix
Pengukuran objek Error pengukuran, repeatability, perbandingan terhadap pengukuran referensi
Enhancement Perbandingan visual terstruktur, histogram, PSNR/SSIM jika referensi tersedia
Evaluasi visual dengan kriteria yang ditetapkan, pengujian pada variasi data,
Citra tanpa ground truth
dan pembahasan keterbatasan
Dua metrik yang paling sering dipakai diilustrasikan pada gambar berikut. Untuk segmentasi, IoU
membandingkan irisan mask prediksi dan ground truth terhadap gabungannya, yaitu IoU = |A ∩ B| / |A ∪
B|. Dice = 2|A ∩ B| / (|A| + |B|) memberi bobot lebih besar pada area yang tumpang tindih, sehingga nilainya
selalu sama atau lebih tinggi dari IoU. Untuk klasifikasi, confusion matrix menunjukkan kelas mana yang
sering tertukar—informasi yang tidak terlihat dari angka akurasi saja.
Gambar 6. Ilustrasi metrik evaluasi: (a) IoU dan Dice untuk segmentasi, (b) confusion matrix untuk klasifikasi. Angka pada
gambar adalah contoh ilustratif.
Project-Based Assignment | Analisis dan Pengolahan Citra Digital | Halaman 10

8. Luaran yang Dikumpulkan (Video Utama dan Laporan Tertulis)
Video laporan adalah luaran utama, sedangkan laporan tertulis dan berkas pendukung menjadi
dokumentasi akademik yang memungkinkan hasil proyek diperiksa ulang.
Luaran Keterangan
Durasi 8–12 menit. Menyampaikan permasalahan, dataset, metodologi,
Video laporan proyek (utama)
demonstrasi program, hasil, evaluasi, dan kesimpulan.
Sekitar 6–12 halaman (di luar referensi dan lampiran),
Laporan tertulis (PDF)
mendokumentasikan proyek secara akademik dan sistematis.
Source code / notebook Dapat dijalankan (.ipynb atau file program).
Dataset Dataset atau tautan dataset, beserta sumber dan keterangan penggunaan.
README Dokumentasi singkat untuk menjalankan program.
Gambar, diagram pipeline, grafik, atau slide yang digunakan dalam video
Materi visual pendukung
dan laporan.
9. Struktur Laporan Tertulis (Wajib)
Laporan tertulis mengikuti struktur ilmiah berikut. Urutan bagian sengaja dibuat sejajar dengan alur
video, sehingga keduanya saling melengkapi dan konsisten.
1. Halaman judul dan identitas mahasiswa (nama dan NIM)
2. Abstrak / ringkasan proyek
3. Pendahuluan: latar belakang, permasalahan, tujuan, dan kontribusi
4. Dataset: sumber, karakteristik, jumlah data, dan contoh citra
5. Metodologi: pipeline, metode, parameter, dan diagram alir
6. Implementasi: perangkat lunak, pustaka, dan langkah eksperimen
7. Hasil: visualisasi, tabel, grafik, dan hasil pengukuran
8. Evaluasi: metrik, perbandingan metode, analisis hasil, serta kasus gagal
9. Diskusi: interpretasi, keterbatasan, dan kemungkinan pengembangan
10. Kesimpulan
11. Daftar pustaka
12. Lampiran: source code atau tautan repository
10. Rubrik Penilaian
Sebagian besar nilai (85%) berasal dari aspek teknis: rumusan masalah, data, pipeline, implementasi,
analisis, dan evaluasi. Komponen dengan bobot terbesar adalah implementasi dan pemahaman
Project-Based Assignment | Analisis dan Pengolahan Citra Digital | Halaman 11

metode (20%), sehingga kemampuan menjelaskan cara kerja algoritma sama pentingnya dengan hasil
yang diperoleh.
Aspek Penilaian Bobot
Rumusan masalah dan relevansi studi kasus 10%
Dataset, kualitas data, dan dokumentasi 10%
Preprocessing dan pipeline 15%
Implementasi dan pemahaman metode 20%
Feature extraction / analisis hasil 15%
Evaluasi, eksperimen, dan perbandingan 15%
Kualitas video laporan, visualisasi, audio, dan alur penyampaian 5%
Kualitas laporan tertulis, struktur ilmiah, sitasi, dan dokumentasi 5%
Demonstrasi dan kesimpulan 5%
Total 100%
Gambar 7. Distribusi bobot penilaian, diurutkan dari bobot terbesar.
11. Ketentuan Video Laporan Proyek
Video harus dapat berdiri sendiri: penonton yang belum membaca laporan tetap dapat memahami
masalah, metode, dan hasil proyek hanya dari video.
• Video laporan merupakan luaran utama proyek. Laporan tertulis tetap wajib dikumpulkan sebagai
dokumentasi akademik pendukung yang menjelaskan proses dan hasil secara lebih rinci.
• Video berdurasi 8–12 menit. Video harus terstruktur, jelas, dan dapat dipahami tanpa penjelasan
tambahan.
Project-Based Assignment | Analisis dan Pengolahan Citra Digital | Halaman 12

• Video dapat berupa screen recording program, narasi, slide singkat, demonstrasi, dan visualisasi
hasil yang dikombinasikan secara kreatif.
• Laporan tertulis disusun sekitar 6–12 halaman (di luar referensi dan lampiran), menggunakan
bahasa ilmiah, gambar/tabel yang relevan, serta mencantumkan sitasi dan referensi.
• Video dibawakan dan dinarasikan sendiri oleh mahasiswa pemilik proyek.
• Pastikan demonstrasi program menunjukkan input citra, proses utama, dan output/hasil analisis.
• Video wajib menampilkan sekurang-kurangnya satu perbandingan metode atau parameter, serta
analisis keberhasilan dan kegagalan.
• Cantumkan judul proyek, nama dan NIM mahasiswa, mata kuliah, sumber dataset, dan referensi
pada video serta laporan tertulis.
12. Struktur Video Laporan Proyek (8–12 Menit)
Pembagian waktu berikut adalah panduan. Porsi terbesar diberikan pada demonstrasi program serta
hasil dan evaluasi, karena kedua bagian ini menunjukkan bahwa sistem benar-benar bekerja dan
dianalisis.
Gambar 8. Panduan alokasi waktu video laporan proyek.
Waktu Segmen Isi
Judul proyek, nama dan NIM mahasiswa, serta gambaran
00:00–00:45 Pembukaan dan Identitas
singkat kasus.
Masalah yang ingin diselesaikan, alasan pentingnya, dan
00:45–02:00 Permasalahan dan Tujuan
target sistem.
Sumber data, karakteristik citra, contoh input, dan
02:00–03:00 Dataset dan Akuisisi Citra
tantangan data.
Diagram pipeline serta penjelasan preprocessing dan
03:00–05:00 Metodologi dan Pipeline
metode inti.
Screen recording yang menunjukkan program berjalan dari
05:00–07:30 Demonstrasi Program
input sampai output.
Visual hasil, perbandingan metode/parameter, metrik, dan
07:30–09:30 Hasil dan Evaluasi
analisis.
Project-Based Assignment | Analisis dan Pengolahan Citra Digital | Halaman 13

Waktu Segmen Isi
Kesimpulan dan
09:30–11:00 Kesimpulan, keterbatasan, dan potensi perbaikan.
Pengembangan
Bagian akhir Referensi dan Kredit Dataset, pustaka, dan referensi yang digunakan.
13. Template Pengajuan Pilihan Proyek
Isi template berikut dan serahkan kepada dosen sebelum mulai mengerjakan proyek. Untuk studi kasus
J (usulan mahasiswa), pengajuan ini sekaligus menjadi permohonan persetujuan.
Informasi Isian
Nama mahasiswa / NIM
Kode dan nama studi kasus
Judul proyek
Permasalahan yang ingin
diselesaikan
Dataset / sumber citra
Metode yang direncanakan
Output yang diharapkan
14. Checklist Sebelum Pengumpulan
Gunakan daftar ini untuk memeriksa kelengkapan proyek sebelum dikumpulkan.
☐ Studi kasus dan tujuan proyek jelas. ☐ Output divisualisasikan dengan jelas.
☐ Dataset dan sumber data dicantumkan. ☐ Evaluasi dan analisis hasil disertakan.
☐ Pipeline pengolahan citra dijelaskan. ☐ Keterbatasan dan kasus gagal dibahas.
Project-Based Assignment | Analisis dan Pengolahan Citra Digital | Halaman 14

☐ Metode dan parameter dijelaskan. ☐ Kode dapat dijalankan dan disertakan.
☐ Minimal dua metode/variasi dibandingkan. ☐ Video laporan dan laporan tertulis telah
diperiksa; keduanya konsisten dengan hasil
proyek.
15. Prinsip Utama Proyek
Yang dinilai bukan hanya apakah program berhasil menghasilkan gambar, tetapi apakah
mahasiswa mampu menjelaskan mengapa metode dipilih, bagaimana metode bekerja,
apa bukti keberhasilannya, kapan metode gagal, dan bagaimana hasil dapat ditingkatkan.
Project-Based Assignment | Analisis dan Pengolahan Citra Digital | Halaman 15