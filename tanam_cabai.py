import streamlit as st

# Konfigurasi halaman
st.set_page_config(page_title="Sistem Pakar Cabai", layout="centered")

# Judul
st.title("🌱 Sistem Pakar Tanaman Cabai")
st.write("Pilih gejala yang dialami tanaman, lalu klik tombol diagnosa.")

# Input (Fakta)
daun_kuning = st.checkbox("Daun menguning")
daun_lubang = st.checkbox("Daun berlubang")
layu = st.checkbox("Tanaman layu")
bercak_hitam = st.checkbox("Bercak hitam pada daun")
buah_busuk = st.checkbox("Buah busuk")

# Tombol diagnosa
if st.button("Diagnosa"):

    # Validasi input
    if not (daun_kuning or daun_lubang or layu or bercak_hitam or buah_busuk):
        st.warning("⚠️ Silakan pilih minimal 1 gejala!")
    else:
        hasil = ""
        solusi = ""

        # Rule IF–THEN
        if daun_kuning and layu:
            hasil = "Tanaman kekurangan air"
            solusi = "Siram tanaman secara rutin pagi dan sore."

        elif daun_lubang:
            hasil = "Tanaman terkena hama ulat"
            solusi = "Gunakan pestisida alami atau ambil ulat secara manual."

        elif bercak_hitam:
            hasil = "Tanaman terkena penyakit jamur"
            solusi = "Semprot fungisida dan kurangi kelembapan."

        elif buah_busuk:
            hasil = "Tanaman mengalami busuk buah"
            solusi = "Buang buah yang busuk dan jaga kebersihan tanaman."

        elif daun_kuning and bercak_hitam:
            hasil = "Tanaman terkena penyakit bakteri"
            solusi = "Gunakan bakterisida dan potong bagian yang terinfeksi."

        else:
            hasil = "Gejala belum cukup untuk diagnosa"
            solusi = "Coba pilih kombinasi gejala lain."

        # Output
        st.subheader("🔍 Hasil Diagnosa")
        st.success(hasil)

        st.subheader("💡 Solusi")
        st.info(solusi)