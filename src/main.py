def sayi_al(mesaj, alt, ust):
#Bu fonksiyon kullanicidan alt ile ust arasinda bir tam sayi alir.
#Gecersiz giriste tekrar sorar.
    while True:
        giris = input(mesaj)
        if giris.isdigit() and alt <= int(giris) <= ust:
            return int(giris)
        print("Gecersiz deger! " + str(alt) + " ile " + str(ust) + " arasinda bir sayi girin.")

def renk_al(isim):
#Bu fonksiyon kullanicidan R, G, B degerlerini (0-255) alir ve dondurur.
    print(isim + " icin RGB degerlerini girin:")
    r = sayi_al("R (0-255): ", 0, 255)
    g = sayi_al("G (0-255): ", 0, 255)
    b = sayi_al("B (0-255): ", 0, 255)
    return (r, g, b)

def satranc_rengi(x, y, genislik, yukseklik, renk1, renk2):
#Bu fonksiyon satranc tahtasi deseni icin (x, y) pikselinin rengini verir.
#x + y cift ise birinci renk, tek ise ikinci renk kullanilir.
    if (x + y) % 2 == 0:
        return renk1
    return renk2

def cizgili_renk(x, y, genislik, yukseklik, renk1, renk2):
#Bu fonksiyon dikey cizgili desen icin (x, y) pikselinin rengini verir.
#Cift siradaki sutunlar birinci renk, tek siradakiler ikinci renk olur.
    if x % 2 == 0:
        return renk1
    return renk2

def gradyan_rengi(x, y, genislik, yukseklik, renk1, renk2):
<<<<<<< HEAD:main.py.py
    # Bu fonksiyon soldan saga renk1'den renk2'ye gecis yapar
    # gradyan icin (x, y) pikselinin rengini verir.
    # Yeni Değer = Renk1 + (Renk2 - Renk1) * oran
=======
#Bu fonksiyon soldan saga renk1'den renk2'ye gecis yapan
#gradyan icin (x, y) pikselinin rengini verir.
>>>>>>> 359cc33eb640a1338f6bb28673cabc97df910802:Python ile PPM Formatinda Gorsel Ureti.py
    oran = x / max(genislik - 1, 1)  # 0 ile 1 arasinda bir deger
    r = int(renk1[0] + (renk2[0] - renk1[0]) * oran)
    g = int(renk1[1] + (renk2[1] - renk1[1]) * oran)
    b = int(renk1[2] + (renk2[2] - renk1[2]) * oran)
    return (r, g, b)

<<<<<<< HEAD:main.py.py
def ppm_yaz (genislik, yukseklik, desen, renk1, renk2):
    # Bu fonksiyon .ppm dosyasini olusturur: once baslik satirlarini (P3, 
    # genislik yukseklik, 255), sonra ic ice donguyle her pikselin RGB'sini yazar.
=======
def ppm_yaz(genislik, yukseklik, desen, renk1, renk2):
#Bu fonksiyon .ppm dosyasini olusturur: once baslik satirlarini (P3,
#genislik yukseklik, 255), sonra ic ice donguyle her pikselin RGB'sini yazar.
>>>>>>> 359cc33eb640a1338f6bb28673cabc97df910802:Python ile PPM Formatinda Gorsel Ureti.py
    with open("resim.ppm", "w") as dosya:
        dosya.write("P3\n")
        dosya.write(str(genislik) + " " + str(yukseklik) + "\n")
        dosya.write("255\n")
        for y in range(yukseklik):
            for x in range(genislik):
                r, g, b = desen(x, y, genislik, yukseklik, renk1, renk2)
                dosya.write(str(r) + " " + str(g) + " " + str(b) + " ")
            dosya.write("\n")

<<<<<<< HEAD:main.py.py
# Sonraki satirlar programin akisini yonetir: menu, boyut, renkler, dosya yazma.
print("Hangisi uretmek istersiniz?")
=======
#Sonraki satirlar programin akisini yonetir: menu, boyut, renkler, dosya yazma.
print("Hangisini uretmek istersiniz?")
>>>>>>> 359cc33eb640a1338f6bb28673cabc97df910802:Python ile PPM Formatinda Gorsel Ureti.py
print("1- Satranc Tahtasi Deseni")
print("2- Renkli Cizgili Desen")
print("3- Iki Renk Arasi Gradyan")
secim = sayi_al("Desen secin (1-3): ", 1, 3)

genislik = sayi_al("Genislik (1 - 500 arasi piksel): ", 1, 500)
yukseklik = sayi_al("Yukseklik (1 - 500 arasi piksel): ", 1, 500)

renk1 = renk_al("1. renk")
renk2 = renk_al("2. renk")

if secim == 1:
    desen = satranc_rengi
elif secim == 2:
    desen = cizgili_renk
else:   
    desen = gradyan_rengi

ppm_yaz(genislik, yukseklik, desen, renk1, renk2)
<<<<<<< HEAD:main.py.py
print("resim.ppm olusturuldu. Bir goruntuleyici ile acabilirsiniz.")
=======
print("resim.ppm olusturuldu. Bir goruntuleyici ile acabilirsiniz.")
>>>>>>> 359cc33eb640a1338f6bb28673cabc97df910802:Python ile PPM Formatinda Gorsel Ureti.py
