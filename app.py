import streamlit as st

st.set_page_config(
    page_title="Not Hesaplama Uygulaması",
    page_icon="📚",
    layout="centered"
)

st.title("📚 Öğrenci Not Hesaplama")
st.write("Ders notlarını gir, dönem başarı notunu kolayca hesapla!")

st.divider()

st.subheader("📖 Ders Bilgileri")

ders_adi = st.text_input("Dersin adı", placeholder="Örn. Matematik")

st.divider()

st.subheader("📝 Sınav Bilgileri")

# Vize
vize_notu = st.number_input(
    "Vize notu",
    min_value=0.0,
    max_value=100.0,
    value=0.0,
    step=1.0
)

vize_agirlik = st.number_input(
    "Vize ağırlığı (%)",
    min_value=0,
    max_value=100,
    value=40
)

# Final
final_notu = st.number_input(
    "Final notu",
    min_value=0.0,
    max_value=100.0,
    value=0.0,
    step=1.0
)

final_agirlik = st.number_input(
    "Final ağırlığı (%)",
    min_value=0,
    max_value=100,
    value=60
)

st.divider()

st.subheader("📋 Kısa Sınavlar")

quiz_sayisi = st.number_input(
    "Kaç kısa sınav var?",
    min_value=0,
    max_value=10,
    value=0,
    step=1
)

quizler = []

for i in range(int(quiz_sayisi)):
    st.write(f"**{i + 1}. Kısa Sınav**")

    col1, col2 = st.columns(2)

    with col1:
        notu = st.number_input(
            f"{i + 1}. kısa sınav notu",
            min_value=0.0,
            max_value=100.0,
            value=0.0,
            key=f"quiz_not_{i}"
        )

    with col2:
        agirlik = st.number_input(
            f"{i + 1}. kısa sınav ağırlığı (%)",
            min_value=0,
            max_value=100,
            value=0,
            key=f"quiz_agirlik_{i}"
        )

    quizler.append((notu, agirlik))

st.divider()

if st.button("🧮 Ortalamamı Hesapla", use_container_width=True):

    toplam_agirlik = vize_agirlik + final_agirlik

    for notu, agirlik in quizler:
        toplam_agirlik += agirlik

    if not ders_adi.strip():
        st.error("Lütfen dersin adını gir.")

    elif toplam_agirlik != 100:
        st.error(
            f"Ağırlıkların toplamı %100 olmalı! "
            f"Şu an toplam: %{toplam_agirlik}"
        )

    else:
        sonuc = (
            vize_notu * vize_agirlik / 100
            + final_notu * final_agirlik / 100
        )

        for notu, agirlik in quizler:
            sonuc += notu * agirlik / 100

        st.success("Hesaplama tamamlandı!")

        st.subheader(f"📊 {ders_adi} Sonucu")

        st.metric(
            label="Dönem Başarı Notu",
            value=f"{sonuc:.2f}"
        )

        st.info(
            "Bu sonuç ağırlıklı dönem notudur. "
            "Harf notu ve geçme durumu üniversitenin "
            "kurallarına göre ayrıca belirlenir."
        )

st.divider()

st.caption("Öğrenci Not Hesaplama Uygulaması | Python & Streamlit")