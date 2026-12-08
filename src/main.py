# Python ile PPM Formatinda Gorsel Uretici (Pixel Art Generator)

def sayi_al(mesaj, alt, ust):
    # Bu fonksiyon kullanicidan alt ile ust arasinda bir tam sayi alir.
    # Gecersiz giriste tekrar sorar.
    while True:
        giris = input(mesaj)
        if giris.isdigit() and alt <= int(giris) <= ust:
            return int(giris)
        print("Gecersiz deger! " + str(alt) + " ile " + str(ust) + " arasinda bir sayi girin.")

def renk_al(isim):
    # Bu fonksiyon kullanicidan R, G, B degerlerini (0-255) alir ve dondurur.
    print(isim + " icin RGB degerlerini girin:")
    r = sayi_al("R (0-255): ", 0, 255)
    g = sayi_al("G (0-255): ", 0, 255)
    b = sayi_al("B (0-255): ", 0, 255)
    return (r, g, b)

def satranc_rengi(x, y, genislik, yukseklik, renk1, renk2):
    # Bu fonksiyon satranc tahtasi deseni icin (x, y) pikselinin rengini verir.
    # x + y cift ise birinci renk, tek ise ikinci renk kullanilir.
    if (x + y) % 2 == 0:
        return renk1
    return renk2

def cizgili_renk(x, y, genislik, yukseklik, renk1, renk2):
    # Bu fonksiyon dikey cizgili desen icin (x, y) pikselinin rengini verir.
    # Cift siradaki sutunlar birinci renk, tek siradakiler ikinci renk olur.
    if x % 2 == 0:
        return renk1
    return renk2


def yon_al():
    # Bu fonksiyon kullanicidan gradyan yonunu (yatay veya dikey) yazmasini ister.
    # "dusey" de dikey ile ayni anlamda kabul edilir. Gecersiz giriste tekrar sorar.
    while True:
        yon = input("Gradyan yonu (yatay / dikey): ").strip().lower()
        if yon in ("yatay", "dikey", "dusey"):
            return yon
        print("Gecersiz deger! 'yatay' veya 'dikey' yazin.")

def renk_gecisi(renk1, renk2, oran):
    # Bu fonksiyon renk1 ile renk2 arasinda, oran (0 ile 1 arasi) kadar ilerlenmis rengi hesaplar.
    # Yeni Deger = Renk1 + (Renk2 - Renk1) * oran
    r = int(renk1[0] + (renk2[0] - renk1[0]) * oran)
    g = int(renk1[1] + (renk2[1] - renk1[1]) * oran)
    b = int(renk1[2] + (renk2[2] - renk1[2]) * oran)
    return (r, g, b)

def gradyan_yatay(x, y, genislik, yukseklik, renk1, renk2):
    # Bu fonksiyon soldan saga renk1'den renk2'ye gecen gradyan icin
    # (x, y) pikselinin rengini verir. Oran x'e gore degisir.
    oran = x / max(genislik - 1, 1)
    return renk_gecisi(renk1, renk2, oran)

def gradyan_dikey(x, y, genislik, yukseklik, renk1, renk2):
    # Bu fonksiyon yukaridan asagiya renk1'den renk2'ye gecen gradyan icin
    # (x, y) pikselinin rengini verir. Oran y'ye gore degisir.
    oran = y / max(yukseklik - 1, 1)
    return renk_gecisi(renk1, renk2, oran)

def bolme_al():
    # Bu fonksiyon kullanicidan iki renkli karenin bolme yonunu (sol-sag veya ust-alt) ister.
    # Gecersiz giriste tekrar sorar.
    while True:
        bolme = input("Bolme yonu (sol-sag / ust-alt): ").strip().lower()
        if bolme in ("sol-sag", "ust-alt"):
            return bolme
        print("Gecersiz deger! 'sol-sag' veya 'ust-alt' yazin.")

def sol_sag(x, y, genislik, yukseklik, renk1, renk2):
    # Bu fonksiyon resmi sol ve sag olmak uzere ikiye boler ve (x, y) pikselinin rengini verir.
    # Sol yarim birinci renk, sag yarim ikinci renk olur.
    if x < genislik / 2:
        return renk1
    return renk2

def ust_alt(x, y, genislik, yukseklik, renk1, renk2):
    # Bu fonksiyon resmi ust ve alt olmak uzere ikiye boler ve (x, y) pikselinin rengini verir.
    # Ust yarim birinci renk, alt yarim ikinci renk olur.
    if y < yukseklik / 2:
        return renk1
    return renk2       

def ppm_yaz(dosya_adi, genislik, yukseklik, desen, renk1, renk2):
    # Bu fonksiyon .ppm dosyasini olusturur: once baslik satirlarini (P3,
    # genislik yukseklik, 255), sonra ic ice donguyle her pikselin RGB'sini yazar.
    with open(dosya_adi, "w") as dosya:
        dosya.write("P3\n")
        dosya.write(str(genislik) + " " + str(yukseklik) + "\n")
        dosya.write("255\n")
        for y in range(yukseklik):
            for x in range(genislik):
                r, g, b = desen(x, y, genislik, yukseklik, renk1, renk2)
                dosya.write(str(r) + " " + str(g) + " " + str(b) + " ")
            dosya.write("\n")


# Sonraki satirlar programin akisini yonetir: menu, boyut, renkler, dosya yazma.
print("Hangisi uretmek istersiniz?")
print("1- Satranc Tahtasi Deseni")
print("2- Renkli Cizgili Desen")
print("3- Iki Renk Arasi Gradyan")
print("4- Iki Renkli (Yarisi Farkli Renk)")
secim = sayi_al("Desen secin (1-4): ", 1, 4)

genislik = sayi_al("Genislik (1 - 500 arasi piksel): ", 1, 500)
yukseklik = sayi_al("Yukseklik (1 - 500 arasi piksel): ", 1, 500)

renk1 = renk_al("1. renk")
renk2 = renk_al("2. renk")

if secim == 1:
    desen = satranc_rengi
elif secim == 2:
    desen = cizgili_renk
elif secim == 3:
    yon = yon_al()
    if yon == "yatay":
        desen = gradyan_yatay
    else:
        desen = gradyan_dikey    
else:   
    bolme_yonu = bolme_al()
    if bolme_yonu == "sol-sag":
        desen = sol_sag
    else:
        desen = ust_alt

ppm_yaz("resim.ppm", genislik, yukseklik, desen, renk1, renk2)
print("resim.ppm olusturuldu. Bir goruntuleyici ile acabilirsiniz.")
