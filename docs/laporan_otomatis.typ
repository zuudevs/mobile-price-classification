
#set page(
  paper: "a4",
  margin: (x: 3cm, y: 3cm),
  numbering: "1",
)

#set text(
  font: "Times New Roman",
  size: 12pt,
  lang: "id"
)

// =====================
// COVER PAGE
// =====================
#align(center + horizon)[
  #text(14pt, weight: "bold")[TEMA]\
  #text(14pt)[Klasifikasi]\
  #v(2em)

  #text(16pt, weight: "bold")[JUDUL PROYEK]\
  #text(16pt)[Klasifikasi Rentang Harga Ponsel]\
  #v(4em)

  #text(14pt, weight: "bold")[NAMA]\
  #text(14pt)[Rafi Indra Pramudhito Zuhayr]\
  #v(1em)

  #text(14pt, weight: "bold")[NIM]\
  #text(14pt)[202331291]\
  #v(1em)

  #text(14pt, weight: "bold")[MATA KULIAH]\
  #text(14pt)[Pengantar Big Data]\
  #v(1em)

  #text(14pt, weight: "bold")[PROGRAM STUDI]\
  #text(14pt)[Teknik Informatika]\
  #v(1em)

  #text(14pt, weight: "bold")[FAKULTAS / UNIVERSITAS]\
  #text(14pt)[Fakultas Ilmu Komputer - Nama Universitas]\
  #v(1em)

  #text(14pt, weight: "bold")[TAHUN]\
  #text(14pt)[2025]\
]

#pagebreak()

= Tema dan Metode
Tema: Klasifikasi  Metode: K-Nearest Neighbors (KNN) dengan parameter k = 10.

= Teknik Perolehan Data
Dataset diperoleh dari repositori publik menggunakan library `kagglehub`.

= Sumber Data
- Dataset: Mobile Price Classification
- Platform: Kaggle
- Author: Abhishek Sharma

= Proses Perolehan Data
== Rangkaian Proses
1. Pengecekan dataset lokal
2. Unduh otomatis jika tidak tersedia
3. Load data menggunakan Pandas

== Capture Proses
```text
[INFO] Dataset terunduh
[INFO] Data berhasil dimuat (2000 x 21)
```

= Tujuan Pengolahan Data
Mengklasifikasikan rentang harga ponsel ke dalam 4 kategori berdasarkan spesifikasi teknis.

= Data Mentah
- Format: CSV
- Data numerik tabular

= Jumlah Record
#align(center)[2000 Baris Data]

= Variabel Utama
- RAM
- Battery Power
- Resolusi Layar
- Target: price_range

= Tahapan Pengolahan Data
== Data Cleaning
Pengecekan missing value dan penghapusan data kosong.

== Data Transformation
Normalisasi fitur menggunakan StandardScaler.

== Data Processing
Split data 80:20, training dan evaluasi model KNN.

== Visualisasi
#figure(
  image("images/heatmap.png", width: 90%),
  caption: [Heatmap Korelasi Fitur],
)

#figure(
  image("images/ram_distribution.png", width: 80%),
  caption: [Distribusi RAM terhadap Harga],
)

= Analisis Visualisasi
Model mencapai akurasi 55.50%.

#figure(
  image("images/confusion_matrix.png", width: 70%),
  caption: [Confusion Matrix],
)

== Detail Evaluasi
```text
              precision    recall  f1-score   support

           0       0.70      0.76      0.73       105
           1       0.39      0.43      0.41        91
           2       0.38      0.43      0.41        92
           3       0.79      0.56      0.66       112

    accuracy                           0.56       400
   macro avg       0.56      0.55      0.55       400
weighted avg       0.58      0.56      0.56       400

```
