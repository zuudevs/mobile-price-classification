import os
import subprocess

# =====================
# FORM DATA LAPORAN
# =====================
NAMA = "Rafi Indra Pramudhito Zuhayr"
NIM = "202331291"
MATA_KULIAH = "Pengantar Big Data"
PROGRAM_STUDI = "Teknik Informatika"
FAKULTAS = "Fakultas Ilmu Komputer"
UNIVERSITAS = "Nama Universitas"
TAHUN = "2025"
TEMA = "Klasifikasi"
JUDUL = "Klasifikasi Rentang Harga Ponsel"
METODE = "K-Nearest Neighbors (KNN)"
K_VALUE = 10
DATASET = "Mobile Price Classification"
PLATFORM = "Kaggle"
AUTHOR = "Abhishek Sharma"
JUMLAH_DATA = 2000


def generate_typst_source(accuracy, report_text, image_dir):
    """Generate source Typst laporan otomatis (SUDAH DIPERBAIKI)."""

    typst_content = f"""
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
  #text(14pt, weight: "bold")[TEMA]\\
  #text(14pt)[{TEMA}]\\
  #v(2em)

  #text(16pt, weight: "bold")[JUDUL PROYEK]\\
  #text(16pt)[{JUDUL}]\\
  #v(4em)

  #text(14pt, weight: "bold")[NAMA]\\
  #text(14pt)[{NAMA}]\\
  #v(1em)

  #text(14pt, weight: "bold")[NIM]\\
  #text(14pt)[{NIM}]\\
  #v(1em)

  #text(14pt, weight: "bold")[MATA KULIAH]\\
  #text(14pt)[{MATA_KULIAH}]\\
  #v(1em)

  #text(14pt, weight: "bold")[PROGRAM STUDI]\\
  #text(14pt)[{PROGRAM_STUDI}]\\
  #v(1em)

  #text(14pt, weight: "bold")[FAKULTAS / UNIVERSITAS]\\
  #text(14pt)[{FAKULTAS} - {UNIVERSITAS}]\\
  #v(1em)

  #text(14pt, weight: "bold")[TAHUN]\\
  #text(14pt)[{TAHUN}]\\
]

#pagebreak()

= Tema dan Metode
Tema: {TEMA}  \
Metode: {METODE} dengan parameter k = {K_VALUE}.

= Teknik Perolehan Data
Dataset diperoleh dari repositori publik menggunakan library `kagglehub`.

= Sumber Data
- Dataset: {DATASET}
- Platform: {PLATFORM}
- Author: {AUTHOR}

= Proses Perolehan Data
== Rangkaian Proses
1. Pengecekan dataset lokal
2. Unduh otomatis jika tidak tersedia
3. Load data menggunakan Pandas

== Capture Proses
```text
[INFO] Dataset terunduh
[INFO] Data berhasil dimuat ({JUMLAH_DATA} x 21)
```

= Tujuan Pengolahan Data
Mengklasifikasikan rentang harga ponsel ke dalam 4 kategori berdasarkan spesifikasi teknis.

= Data Mentah
- Format: CSV
- Data numerik tabular

= Jumlah Record
#align(center)[{JUMLAH_DATA} Baris Data]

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
Model mencapai akurasi {accuracy * 100:.2f}%.

#figure(
  image("images/confusion_matrix.png", width: 70%),
  caption: [Confusion Matrix],
)

== Detail Evaluasi
```text
{report_text}
```
"""
    return typst_content


def save_and_compile(typst_code, docs_dir):
    typst_path = os.path.join(docs_dir, "laporan_otomatis.typ")
    pdf_path = os.path.join(docs_dir, "laporan_otomatis.pdf")

    with open(typst_path, "w", encoding="utf-8") as f:
        f.write(typst_code)

    subprocess.run([
        "typst", "compile",
        typst_path,
        pdf_path
    ], check=True)
