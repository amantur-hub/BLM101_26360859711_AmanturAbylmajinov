# BLM101_26360859711_AmanturAbylmajinov

# Öğrenci bilgileri:
Ad: Amantur
Soyad: Abylmajinov
Öğrenci numarası: 26360859711

# Projenin konusu:
 2.Proje - Python ile PPM Formatında
 Görsel Üretici (Pixel Art Generator)

# Kurulum ve Çalıştırma:
# Gereksinimler
Python 3.6 veya üzeri
Ekstra bir kütüphane kurmaya gerek yok, sadece standart Python kullanılıyor.
# Kodu Açabilme Adımları
git clone https://github.com/amantur-hub/BLM101_26360859711_AmanturAbylmajinov.git
cd BLM101_26360859711_AmanturAbylmajinov
Programı terminalden çalıştırın:
python src/main.py
(Windows'ta py src/main.py, Linux/macOS tarafında python3 src/main.py yazarak da çalıştırabilirsiniz.)
Kodu VS code üzerinden açmak isterseniz "PBM/PPM/PGM Viewer for Visual Studio Code" gerekebilir.

# Kod ne iş yapıyor
Program, kullanıcının sectigi desene gore tamamen kodla renkli bir ".ppm" resim dosyası ("resim.ppm") uretir. PPM (Portable Pixmap) metin tabanlı bir gorsel formatıdır. Her pikselin RGB degeri düz yazı olarak dosyaya yazılır.

Desen seçenekleri:
1. Satranç tahtası deseni
2. Renkli çizgili desen
3. İki renk arası gradyan 
4. İki renk(yarısı farklı renk)

# Nasıl çalıştırılır
python ppm_uretici.py

Program sırasıyla şunları sorar: desen numarası, genişlik, yukseklik, 1. renk (R, G, B) ve 2. renk (R, G, B). Ardından "resim.ppm" dosyası oluşur. Dosya basit görüntüleyicilerle açılabilir.

# Algoritma Açıklaması
1. Kullanıcıdan desen, boyut ve renkler alınır (geçersiz girişte tekrar sorulur).
2. Dosyaya başlık yazılır: "P3", "genişlik yukseklik", "255".
3. İç içe iki döngü ile (satırlar, sütünlar) her piksel için seçilen desen fonksiyonu cağrılır ve dönen (R, G, B) değeri dosyaya yazılır.
   - Satranç: "(x + y)" çift ise 1. renk, tek ise 2. renk.
   - Çizgili: "x" çift ise 1. renk, tek ise 2. renk.
   - Gradyan: "oran = x / (genişlik - 1)" ile her renk kanalı 1. renkten 2. renge doğrusal geçer.
2. Dosyaya baslık yazilir: `P3`, `genislik yukseklik`, `255`.
3. İc ice iki dongu ile (satirlar, sutunlar) her piksel icin secilen desen fonksiyonu cagrilir ve donen (R, G, B) degeri dosyaya yazilir.
   - Satranc: `(x + y)` cift ise 1. renk, tek ise 2. renk.
   - Cizgili: `x` cift ise 1. renk, tek ise 2. renk.
   - Gradyan: `oran = x / (genislik - 1)` ile her renk kanalı 1. renkten 2. renge dogrusal gecer.
   
