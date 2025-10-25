import kagglehub
from kagglehub import KaggleDatasetAdapter # <-- Jangan lupa import ini
import pandas as pd

# Tentukan nama file spesifik yang ingin dimuat dari dalam dataset
file_path = "Mall_Customers.csv"

print(f"Mengunduh dan memuat file: {file_path}...")

# Memuat dataset dengan 3 argumen yang benar: adapter, handle, dan path
df = kagglehub.dataset_load(
    KaggleDatasetAdapter.PANDAS,
    "vjchoudhary7/customer-segmentation-tutorial-in-python",
    file_path,
)

# Cek 5 baris pertama dari data untuk memastikan berhasil
print("\nData berhasil dimuat! Berikut adalah 5 baris pertama:")
print(df.head())