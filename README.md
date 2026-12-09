# Not Ortalaması Hesaplama Uygulaması

Programlamaya Giriş dersi projesi. Python ile yazılmış, terminalde çalışan bir not ortalaması hesaplama uygulamasıdır.

**Geliştirici:** Meryem Akkoyun

## Ne yapar?

- Kullanıcıdan ders sayısını, ders adlarını, vize ve final notlarını alır
- Ders ortalamasını hesaplar (vize %40, final %60)
- Her ders için harf notunu bulur
- Genel ortalamayı, en yüksek ve en düşük notlu dersi gösterir
- İstenirse sonuçları `sonuclar.txt` dosyasına kaydeder
- Hatalı girişlerde (harf yazma, 0-100 dışı sayı) programı çökertmeden tekrar sorar

## Nasıl çalıştırılır?

1. Bilgisayarda Python 3 kurulu olmalı
2. `not_ortalamasi.py` dosyasını indir
3. Terminalde dosyanın bulunduğu klasörde şu komutu çalıştır:

```
python not_ortalamasi.py
```

4. Program sırayla ders sayısını, ders adını, vize ve final notlarını sorar
5. Sonunda sonuçları gösterir ve dosyaya kaydetmek isteyip istemediğini sorar (`e` / `h`)

## Örnek çıktı

```
=== SONUÇLAR ===
Matematik: Vize 70.0, Final 80.0 -> Ortalama 76.00 (CB)

Genel ortalama: 76.00 (CB)
En yüksek: Matematik (76.00)
En düşük: Matematik (76.00)
```

## Kodun yapısı

| Fonksiyon | Görevi |
|---|---|
| `not_al()` | Kullanıcıdan 0-100 arasında geçerli bir not alır, hatalı girişte tekrar sorar |
| `harf_notu()` | Sayısal ortalamayı harf notuna (AA, BA, ... FF) çevirir |
| `ders_ortalamasi()` | Vize %40 ve final %60 oranıyla ders ortalamasını hesaplar |
| `dosyaya_kaydet()` | Sonuçları `sonuclar.txt` dosyasına yazar |
| `main()` | Programın ana akışını yönetir |

## Kullanılan Python konuları

Değişkenler, `input` / `print`, `if-elif-else`, `for` ve `while` döngüleri, listeler, sözlükler, fonksiyonlar, hata yakalama (`try-except`), dosya işlemleri.

## Yapay zeka kullanımı

Bu proje, dersin yönergesi doğrultusunda yapay zeka araçlarından aktif olarak yararlanılarak geliştirilmiştir. Kullanılan araçlar ve katkıları aşağıda belirtilmiştir.

**Proje fikri ve kapsam:** Proje konusu (not ortalaması hesaplama uygulaması) tarafımdan belirlenmiştir. ChatGPT (OpenAI) ile fikir aşamasında farklı proje seçenekleri üzerine görüş alışverişi yapılmış, Claude (Anthropic) ile uygulamanın kapsamı netleştirilmiştir.

**Kodlama süreci:** Uygulamanın kaynak kodu Claude (Anthropic) ile birlikte geliştirilmiştir. Claude tarafından üretilen kodu geliştirme ortamına aktarıp çalıştırdım, farklı girdilerle test ettim ve her fonksiyonun görevini öğrenmek için sorular sordum. Dosyaya kaydetme özelliği, ikinci sürümde bu süreç içinde eklenmiştir.

**Kurulum ve ortam desteği:** Python ve Visual Studio Code kurulumu sırasında karşılaşılan teknik sorunlarda ChatGPT'den ve Claude'dan destek alınmıştır.

## Geliştirme fikirleri

- Kredi ağırlıklı ortalama
- Pencereli arayüz (Tkinter)
