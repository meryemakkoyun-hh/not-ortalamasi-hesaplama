# Öğrenci Not Hesaplama Uygulaması

Python ve Streamlit kullanılarak geliştirilmiş, derslerin dönem başarı
notunu hesaplamaya yardımcı olan web uygulaması.

## Projenin Amacı

Öğrencinin dersine ait sınav notlarını ve bu sınavların başarı notuna
katkı yüzdelerini girerek ağırlıklı dönem notunu hesaplamasını sağlamak.

## Özellikler

-   Ders adı girme
-   Vize notu ve vize ağırlığı belirleme
-   Final notu ve final ağırlığı belirleme
-   0--10 arasında kısa sınav ekleyebilme
-   Her kısa sınav için ayrı not ve ağırlık girme
-   Sınav ağırlıklarının toplamının %100 olup olmadığını kontrol etme
-   Ağırlıklı dönem başarı notunu hesaplama
-   Hesaplama sonucunu ekranda görüntüleme

## Kullanılan Teknolojiler

-   Python
-   Streamlit

## Kurulum

1.  Proje klasörünü bilgisayarınıza indirin veya klonlayın.

2.  Terminali proje klasöründe açın.

3.  Streamlit'i yükleyin:

    ``` bash
    py -m pip install streamlit
    ```

## Uygulamayı Çalıştırma

Proje klasöründeki terminalde şu komutu çalıştırın:

``` bash
py -m streamlit run app.py
```

Komut çalıştıktan sonra uygulama tarayıcıda açılır. Açılmazsa terminalde
gösterilen `http://localhost:8501` adresini tarayıcıya yazın.

## Kullanım

1.  Dersin adını girin.
2.  Vize ve final notlarını girin.
3.  Vize ve final ağırlıklarını belirleyin.
4.  Kısa sınav varsa sayısını seçin; her kısa sınavın notunu ve
    ağırlığını girin.
5.  Tüm sınav ağırlıklarının toplamının %100 olduğundan emin olun.
6.  **Ortalamamı Hesapla** düğmesine basın.

## Hesaplama Hakkında

Uygulama, her sınav notunu kendi ağırlığıyla çarpar ve sonuçları
toplayarak ağırlıklı dönem başarı notunu hesaplar. Sınav ağırlıklarının
toplamı %100 değilse hesaplama yapılmaz.

> Not: Harf notu ve dersten geçme durumu bu uygulamada belirlenmez;
> üniversitenin ve dersin değerlendirme kurallarına bağlıdır.
