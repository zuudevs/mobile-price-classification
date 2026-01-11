import os
import shutil

import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt
import kagglehub as kh

from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler
from sklearn.neighbors import KNeighborsClassifier
from sklearn.metrics import classification_report, confusion_matrix, accuracy_score
from report_generator import generate_typst_source, save_and_compile 


# ==========================================
# KONFIGURASI PATH (Alamat File)
# ==========================================
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_PATH = os.path.join(BASE_DIR, 'data', 'train.csv')
IMAGE_DIR = os.path.join(BASE_DIR, 'docs', 'images')

def create_dirs():
    if not os.path.exists(IMAGE_DIR):
        os.makedirs(IMAGE_DIR)
        print(f"[INFO] Folder '{IMAGE_DIR}' berhasil dibuat.")

def load_data(path):
    if not os.path.exists(path):
        print(f"[WARN] File tidak ditemukan di: {path}")
        print("[INFO] Mencoba mengunduh dataset otomatis menggunakan KaggleHub...")
        
        try:
            download_path = kh.dataset_download("iabhishekofficial/mobile-price-classification")
            print(f"[INFO] Dataset terunduh di cache: {download_path}")
            
            source_file = os.path.join(download_path, 'train.csv')
            
            if not os.path.exists(source_file):
                raise FileNotFoundError("File 'train.csv' tidak ditemukan dalam paket download!")

            print(f"[INFO] Menyalin dataset ke folder lokal: {path}...")
            shutil.copy(source_file, path)
            print("[INFO] Pemindahan sukses!")
            
        except Exception as e:
            raise FileNotFoundError(f"[ERROR] Gagal mengunduh atau menyalin dataset: {e}. Cek koneksi internet!")
    
    print(f"[INFO] Memuat data dari {path}...")
    df = pd.read_csv(path)
    print(f"[INFO] Data berhasil dimuat. Dimensi: {df.shape[0]} baris, {df.shape[1]} kolom.")
    return df

def visualize_data(df):
    print("[INFO] Sedang membuat visualisasi...")
    
    # 1. Heatmap Korelasi
    plt.figure(figsize=(12, 10))
    sns.heatmap(df.corr(), annot=False, cmap='coolwarm', linewidths=0.5)
    plt.title('Korelasi Antar Variabel')
    plt.tight_layout()
    plt.savefig(os.path.join(IMAGE_DIR, 'heatmap.png')) # Simpan gambar
    print("[INFO] 'heatmap.png' tersimpan.")
    plt.close() # Tutup plot biar hemat memori

    # 2. Boxplot RAM vs Price
    plt.figure(figsize=(8, 6))
    sns.boxplot(x='price_range', y='ram', data=df)
    plt.title('Hubungan RAM dengan Rentang Harga')
    plt.xlabel('Price Range (0:Low, 1:Med, 2:High, 3:V.High)')
    plt.ylabel('RAM')
    plt.savefig(os.path.join(IMAGE_DIR, 'ram_distribution.png'))
    print("[INFO] 'ram_distribution.png' tersimpan.")
    plt.close()

def train_and_evaluate(df):
    print("\n[INFO] Memulai proses training model...")

    # A. Splitting Features (X) & Target (y)
    X = df.drop('price_range', axis=1)
    y = df['price_range']

    # B. Train-Test Split (80% Latih, 20% Uji)
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

    # C. Scaling (PENTING untuk algoritma berbasis jarak seperti KNN)
    # Tanpa scaling, variabel dengan angka besar (misal: RAM 2000MB) akan mendominasi
    # variabel angka kecil (misal: core 4).
    scaler = StandardScaler()
    X_train = scaler.fit_transform(X_train)
    X_test = scaler.transform(X_test)

    # D. Modeling dengan K-Nearest Neighbors
    k = 10
    knn = KNeighborsClassifier(n_neighbors=k)
    knn.fit(X_train, y_train)
    
    # E. Prediksi
    y_pred = knn.predict(X_test)

    # F. Evaluasi
    acc = accuracy_score(y_test, y_pred)
    
    report_text = classification_report(y_test, y_pred)
    
    print(f"\n--- HASIL EVALUASI (K={k}) ---")
    print(f"Akurasi: {acc * 100:.2f}%")
    print("\nLaporan Klasifikasi:")
    print(classification_report(y_test, y_pred))

    # G. Visualisasi Confusion Matrix
    plt.figure(figsize=(6, 5))
    cm = confusion_matrix(y_test, y_pred)
    sns.heatmap(cm, annot=True, fmt='d', cmap='Blues')
    plt.xlabel('Prediksi Model')
    plt.ylabel('Kenyataan (Aktual)')
    plt.title(f'Confusion Matrix (Akurasi: {acc*100:.1f}%)')
    plt.savefig(os.path.join(IMAGE_DIR, 'confusion_matrix.png'))
    print("[INFO] 'confusion_matrix.png' tersimpan.")
    plt.close()
    print("\n[INFO] Meng-generate laporan Typst...")
    
    DOCS_DIR = os.path.dirname(IMAGE_DIR) 
    
    typst_code = generate_typst_source(
        accuracy=acc, 
        report_text=report_text,
        image_dir=IMAGE_DIR
    )
    
    # Simpan dan Compile
    save_and_compile(typst_code, DOCS_DIR)

def main():
    try:
        create_dirs()
        df = load_data(DATA_PATH)
        
        # Cek data kosong (Data Cleaning sederhana)
        if df.isnull().sum().sum() > 0:
            print("[WARN] Ada data kosong! Melakukan dropna...")
            df = df.dropna()
        
        visualize_data(df)
        train_and_evaluate(df)
        
        print("\n[SUCCESS] Selesai! Semua output ada di folder 'docs/images'.")
        
    except Exception as e:
        print(f"\n[ERROR] Terjadi kesalahan: {e}")

if __name__ == "__main__":
    main()