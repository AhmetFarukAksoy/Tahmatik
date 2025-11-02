import streamlit as st
import time
import random

st.title("Tahmatik")

sayi = st.number_input("Bir sayı tutunuz:")

if st.button("Tahmin Et"):
    progress = st.progress(0)
    durum = st.empty()

    for i in range(101):
        progress.progress(i)

        # Dinamik metin
        if i < 90:
            durum.text(f"Hesaplanıyor... %{i}")
        elif i < 100:
            durum.text(f"Hesaplanıyor... %{i}")
        else:
            durum.text("Hesaplama tamamlandı")

        # Rastgele süre (0.05 - 0.2 saniye arası)
        rastgele_sure = random.uniform(0.01, 0.1)

        # Hız faktörü (sona yaklaştıkça yavaşlat)
        yavaslama = 1 + (i / 50)  # %0 -> 1.0, %100 -> 3.0 gibi

        # Toplam bekleme süresi = rastgele * yavaşlama
        time.sleep(rastgele_sure * yavaslama)
    st.write("tutuğun sayı bumu:", sayi)

