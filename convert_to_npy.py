import numpy as np
import pandas as pd
import os

input_dir = 'data/Kendi_Videom/training/trajectories-corrected/00'
output_dir = 'data/Kendi_Videom/training/trajectories-corrected/00_npy'

if not os.path.exists(output_dir):
    os.makedirs(output_dir)

for file in os.listdir(input_dir):
    if file.endswith('.csv'):
        # CSV'yi oku (header yok)
        df = pd.read_csv(os.path.join(input_dir, file), header=None)
        
        # İlk sütunu (indeks/flag) at, geri kalan koordinatları al
        coords = df.iloc[:, 1:].values # Shape: (Kare_Sayisi, 34)
        
        # Koordinatları (Kare, 17, 2) formatına getir
        reshaped_coords = coords.reshape(-1, 17, 2)
        
        # .npy olarak kaydet
        save_path = os.path.join(output_dir, file.replace('.csv', '.npy'))
        np.save(save_path, reshaped_coords)
        print(f"Dönüştürüldü: {file} -> {save_path}")

print("\nTüm dosyalar başarıyla dönüştürüldü!")
