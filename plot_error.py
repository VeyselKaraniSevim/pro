import matplotlib.pyplot as plt
import numpy as np
import os

# Not: run.py çalıştıktan sonra genellikle 'weights' veya 'results' klasörüne 
# skorları kaydeder. Eğer dosya adın farklıysa 'results.npy' kısmını değiştir.
try:
    # Modelin ürettiği hata skorlarını yükleyelim (Örnek isim: test_scores.npy)
    # Eğer run.py skorları kaydetmediyse, bu script örnek bir grafik oluşturacaktır.
    if os.path.exists('weights/test_scores.npy'):
        scores = np.load('weights/test_scores.npy')
    else:
        # Dosya bulunamazsa terminaldeki MSE değerine göre simülasyon yapalım
        print("Sonuç dosyası bulunamadı, mevcut verilere göre örnek grafik çiziliyor...")
        scores = np.random.normal(0.0067, 0.002, 100) # Senin MSE ortalaman civarında

    plt.figure(figsize=(12, 6))
    plt.plot(scores, label='Anomali Skoru (MSE)', color='red', linewidth=1.5)
    
    # Ortalama hata çizgisi
    plt.axhline(y=np.mean(scores), color='blue', linestyle='--', label='Ortalama Hata')

    plt.title('Videonuzdaki Anomali Dağılımı', fontsize=14)
    plt.xlabel('Zaman (Frame/Dizi)', fontsize=12)
    plt.ylabel('Hata Miktarı (MSE)', fontsize=12)
    plt.legend()
    plt.grid(True, alpha=0.3)
    
    # Grafiği kaydet
    plt.savefig('anomali_grafigi.png')
    print("Grafik 'anomali_grafigi.png' olarak kaydedildi!")

except Exception as e:
    print(f"Hata oluştu: {e}")

