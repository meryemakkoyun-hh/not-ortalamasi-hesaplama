def not_al(mesaj):
    """Kullanıcıdan 0-100 arasında geçerli bir not alır."""
    while True:
        try:
            deger = float(input(mesaj))
            if 0 <= deger <= 100:
                return deger
            print("Lütfen 0 ile 100 arasında bir sayı gir.")
        except ValueError:
            print("Lütfen sayı olarak gir (örnek: 75).")


def harf_notu(ortalama):
    """Sayısal ortalamayı harf notuna çevirir."""
    if ortalama >= 90:
        return "AA"
    elif ortalama >= 85:
        return "BA"
    elif ortalama >= 80:
        return "BB"
    elif ortalama >= 75:
        return "CB"
    elif ortalama >= 65:
        return "CC"
    elif ortalama >= 58:
        return "DC"
    elif ortalama >= 50:
        return "DD"
    else:
        return "FF"


def ders_ortalamasi(vize, final):
    """Vize %40, final %60 olarak ders ortalamasını hesaplar."""
    return vize * 0.4 + final * 0.6


def dosyaya_kaydet(dersler, genel):
    """Sonuçları sonuclar.txt dosyasına yazar."""
    with open("sonuclar.txt", "w", encoding="utf-8") as dosya:
        dosya.write("=== NOT ORTALAMASI SONUÇLARI ===\n\n")
        for ders in dersler:
            dosya.write(
                f"{ders['ad']}: Vize {ders['vize']}, Final {ders['final']} "
                f"-> Ortalama {ders['ortalama']:.2f} ({ders['harf']})\n"
            )
        dosya.write(f"\nGenel ortalama: {genel:.2f} ({harf_notu(genel)})\n")
    print("Sonuçlar 'sonuclar.txt' dosyasına kaydedildi.")


def main():
    print("=== NOT ORTALAMASI HESAPLAMA ===")

    # Kaç ders gireceğini sor
    while True:
        try:
            ders_sayisi = int(input("Kaç ders gireceksin? "))
            if ders_sayisi > 0:
                break
            print("En az 1 ders girmelisin.")
        except ValueError:
            print("Lütfen tam sayı gir.")

    dersler = []  # Her ders bir sözlük olarak bu listede tutulacak

    for i in range(ders_sayisi):
        print(f"\n--- {i + 1}. Ders ---")
        ad = input("Ders adı: ")
        vize = not_al("Vize notu: ")
        final = not_al("Final notu: ")

        ort = ders_ortalamasi(vize, final)

        ders = {
            "ad": ad,
            "vize": vize,
            "final": final,
            "ortalama": ort,
            "harf": harf_notu(ort),
        }
        dersler.append(ders)

    # Sonuçları yazdır
    print("\n=== SONUÇLAR ===")
    toplam = 0
    for ders in dersler:
        print(
            f"{ders['ad']}: Vize {ders['vize']}, Final {ders['final']} "
            f"-> Ortalama {ders['ortalama']:.2f} ({ders['harf']})"
        )
        toplam += ders["ortalama"]

    genel = toplam / len(dersler)
    print(f"\nGenel ortalama: {genel:.2f} ({harf_notu(genel)})")

    en_yuksek = max(dersler, key=lambda d: d["ortalama"])
    en_dusuk = min(dersler, key=lambda d: d["ortalama"])
    print(f"En yüksek: {en_yuksek['ad']} ({en_yuksek['ortalama']:.2f})")
    print(f"En düşük: {en_dusuk['ad']} ({en_dusuk['ortalama']:.2f})")

    # Dosyaya kaydetme seçeneği
    cevap = input("\nSonuçlar dosyaya kaydedilsin mi? (e/h): ").lower()
    if cevap == "e":
        dosyaya_kaydet(dersler, genel)


main()