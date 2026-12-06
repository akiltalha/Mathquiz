# Mathquiz
Python ile yazılmış seviye seçmeli matematik quiz oyunu. Programlamaya Giriş dersi proje ödevi olarak hazırlandı.

Ne yapar?
• Oyuncuya seviye seçtirir: 1 = Kolay (sayılar 1–10), 2 = Orta (1–50), 3 = Zor (1–100).
• Her turda 5 rastgele toplama veya çıkarma sorusu sorar. Çıkarmada büyük sayı hep solda olur, sonuç her zaman pozitiftir.
• Cevapları kontrol eder ve turun sonunda skoru gösterir.
• Her seviyenin en yüksek skorunu dosyada saklar (rekor_1.txt, rekor_2.txt, rekor_3.txt).
• Harf, ondalık sayı gibi geçersiz girişlerde çökmez, tekrar sorar.

Örnek çıktı;
Seviye seç: 1 = Kolay, 2 = Orta, 3 = Zor
Seviye: 1
10 + 2 = ?
Cevabın: 12
Doğru!
3 - 2 = ?
Cevabın: 1
Doğru!
9 - 7 = ?
Cevabın: 2
Doğru!
2 + 8 = ?
Cevabın: 11
Yanlış, doğru cevap: 10
7 + 7 = ?
Cevabın: 14
Doğru!
Skorun: 4 / 5
Yeni rekor!
Çıkmak için Enter'a bas...

Kullanılan konular;
random modülü, if / elif / else, for ve while döngüleri, fonksiyon (sayi_al), try / except ile hata yakalama, dosyaya yazma ve okuma.

Yapay zekayı nasıl kullandım?
Projeyi cloude ve ChatGPT yardımıyla adım adım hazırladım. Projenin konusunu belirledikten sonra nereden ve nasıl başlayacağımı ChatGPT ile kararlaştırdık. Kullanacağımız programları ve uygulamaları seçtikten sonra cloude ile adım adım kod yazmaya başladım. Yazdığımız kodların çalışıp çalışmadığını Google Colab ile çıktılarını kontrol ederek projeye devam ettik. projenin sonunda bütün gerekli kodları düzenledikten sonra cloude‘dan bir Quiz.py dosyasında toparlamasını istedim ve bu şekilde projemi tamamladım.
