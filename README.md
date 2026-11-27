# BLM101_26360859711_AmanturAbylmajinov

# 2. Proje - Python ile PPM Formatinda Gorsel Uretici (Pixel Art Generator)

# Kod ne is yapiyor
Program, kullanicinin sectigi desene gore tamamen kodla renkli bir ".ppm" resim dosyasi ("resim.ppm") uretir. PPM (Portable Pixmap) metin tabanli bir gorsel formatidir. Her pikselin RGB degeri duz yazi olarak dosyaya yazilir.

Desen secenekleri:
1. Satranc tahtası deseni
2. Renkli cizgili desen
3. İki renk arası gradyan 

# Nasıl calistirilir
python ppm_uretici.py

Program sirasiyla sunları sorar: desen numarasi, genislik, yukseklik, 1. renk (R, G, B) ve 2. renk (R, G, B). Ardindan "resim.ppm" dosyasi olusur. Dosya basit goruntuleyicilerle acılabilir.

# Algoritmik mantigi
1. Kullanicidan desen, boyut ve renkler alinir (gecersiz giriste tekrar sorulur).
2. Dosyaya baslık yazilir: "P3", "genislik yukseklik", "255".
3. İc ice iki dongu ile (satirlar, sutunlar) her piksel icin secilen desen fonksiyonu cagrilir ve donen (R, G, B) degeri dosyaya yazilir.
   - Satranc: "(x + y)" cift ise 1. renk, tek ise 2. renk.
   - Cizgili: "x" cift ise 1. renk, tek ise 2. renk.
   - Gradyan: "oran = x / (genislik - 1)" ile her renk kanalı 1. renkten 2. renge dogrusal gecer.
