# Matematik Quiz - Programlamaya Giriş projesi
# Seviye seçilir, rastgele toplama/çıkarma soruları sorulur,
# skor gösterilir ve her seviyenin en yüksek skoru dosyada saklanır.

import random


# Kullanıcıdan tam sayı alır; geçersiz girişte tekrar sorar.
def sayi_al(mesaj):
    while True:
        try:
            return int(input(mesaj))
        except ValueError:
            print("Lütfen bir tam sayı yaz.")


# Seviye seçimi
print("Seviye seç: 1 = Kolay, 2 = Orta, 3 = Zor")
seviye = sayi_al("Seviye: ")

while seviye not in [1, 2, 3]:
    print("Seviye 1, 2 veya 3 olmalı.")
    seviye = sayi_al("Seviye: ")

# Seviyeye göre sayıların üst sınırı
if seviye == 1:
    en_buyuk = 10
elif seviye == 2:
    en_buyuk = 50
else:
    en_buyuk = 100

soru_sayisi = 5
skor = 0

# Sorular
for i in range(soru_sayisi):
    islem = random.choice(["+", "-"])

    if islem == "+":
        a = random.randint(1, en_buyuk)
        b = random.randint(1, en_buyuk)
        dogru = a + b
    else:
        # Çıkarmada b hep a'dan küçük olsun, sonuç pozitif çıksın
        a = random.randint(2, en_buyuk)
        b = random.randint(1, a - 1)
        dogru = a - b

    print(a, islem, b, "= ?")
    cevap = sayi_al("Cevabın: ")

    if cevap == dogru:
        print("Doğru!")
        skor = skor + 1
    else:
        print("Yanlış, doğru cevap:", dogru)

print("Skorun:", skor, "/", soru_sayisi)

# En yüksek skoru dosyadan oku (dosya yoksa rekor 0 kabul edilir)
dosya_adi = "rekor_" + str(seviye) + ".txt"

try:
    with open(dosya_adi, "r") as dosya:
        rekor = int(dosya.read())
except FileNotFoundError:
    rekor = 0

# Yeni rekor mu?
if skor > rekor:
    print("Yeni rekor!")
    with open(dosya_adi, "w") as dosya:
        dosya.write(str(skor))
else:
    print("En yüksek skor:", rekor)

input("Çıkmak için Enter'a bas...")
