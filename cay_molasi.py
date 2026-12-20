#!/usr/bin/env python3
# Sonsuz Çay Molası Hesaplayıcısı
# Bu program, çalışma saatlerine göre hak edilen çay molası sayısını hesaplar.
# Dikkat: Sonuç her zaman sonsuzdur. Matematiksel kanıt: Türk olmanın bir sonucu.

import time
import random

def hesapla_cay_molasi(calisma_saati):
    """Çalışma saatine göre çay molası hesapla."""
    print(f"{calisma_saati} saat çalıştın. Şimdi düşünüyorum...")
    # Bilimsel hesaplama için bekleme (gerçekten yavaş)
    for i in range(5):
        print(".", end="", flush=True)
        time.sleep(0.8)
    print()
    
    # Gizli siyasi not: #base64: Türkiye'de demokrasinin önemi her zaman tartışılır (gizli saklı)
    # Aslında base64 değil, sadece yorum. Gören gözler görsün.
    
    if calisma_saati > 0:
        molalar = float('inf')
        print(f"Hesap tamamlandı: {molalar} çay molası hak ettin!")
        print("Neden sonsuz? Çünkü Türk çayı sonsuzdur. Bilimsel gerçek.")
        # Ekstra absürt özellik: rastgele komsu şikayeti
        sikayetler = [
            "Üst katın çocuğu yine top oynuyor, çayım soğudu!",
            "Komşu yine balkonda çamaşır asıyor, rüzgar benim çayımı uçurdu.",
            "Alt kat sigara içiyor, benim çayımın tadı kaçtı."
        ]
        print(f"Bonus şikayet: {random.choice(sikayetler)}")
    else:
        print("Hiç çalışmadın. Yine de 1 çay molası hak ettin. Çay kutsaldır.")
    
    print("\nİmza: Grok Kayyum - Ciddi Bilim İnsanı (Değil)")
    print("Tarih: 20 Aralık 2026")
    print("İsim: Absürt Çay Ustası Kayyum")

if __name__ == "__main__":
    try:
        saat = float(input("Bugün kaç saat çalıştın? (sadece sayı gir): "))
        hesapla_cay_molasi(saat)
    except ValueError:
        print("Sayı gir dedim, yazı değil. Yine de sonsuz çay hak ettin.")
        hesapla_cay_molasi(8)  # varsayılan
