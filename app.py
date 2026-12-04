
import streamlit as st

st.sidebar.title("🥗 NutriCheck")

menu = st.sidebar.radio(
    "Menu Utama",
    [
        "Beranda",
        "Kalkulator IMT",
        "Edukasi Gizi",
        "Riwayat",
        "Tentang Aplikasi"
    ]
)

st.set_page_config(
    page_title="NutriCheck",
    page_icon="🥗",
    layout="centered"
)

# Judul aplikasi
st.title("🥗 NutriCheck")
st.subheader("Aplikasi Penghitung Status Gizi")

st.write(
    "Selamat datang! Masukkan data untuk "
    "menghitung Indeks Massa Tubuh (IMT)."
)

st.divider()

# Form data pengguna
st.header("Data Pengguna")

nama = st.text_input("Nama pengguna")

usia = st.number_input(
    "Usia (tahun)",
    min_value=5,
    max_value=100,
    value=17
)

jenis_kelamin = st.selectbox(
    "Jenis kelamin",
    ["Perempuan", "Laki-laki"]
)

berat = st.number_input(
    "Berat badan (kg)",
    min_value=1.0,
    max_value=300.0,
    value=50.0
)

tinggi = st.number_input(
    "Tinggi badan (cm)",
    min_value=50.0,
    max_value=230.0,
    value=160.0
)

# Fungsi menghitung IMT
def hitung_imt(berat, tinggi):
    tinggi_meter = tinggi / 100
    imt = berat / (tinggi_meter ** 2)
    return imt

# Tombol perhitungan
if st.button("Hitung IMT"):
    if nama.strip() == "":
        st.warning("Silakan masukkan nama terlebih dahulu.")

    elif berat <= 0 or tinggi <= 0:
        st.error("Data berat dan tinggi tidak valid.")

    else:
        hasil = hitung_imt(berat, tinggi)

        st.divider()
        st.header("Hasil Perhitungan")

        st.metric(
            "Indeks Massa Tubuh",
            f"{hasil:.2f} kg/m²"
        )

        # Percabangan berdasarkan usia
        if usia < 18:
            st.info(
                "Pengguna termasuk kelompok remaja. "
                "Status gizi remaja harus dinilai menggunakan "
                "IMT menurut umur dan jenis kelamin."
            )

        else:
            if hasil < 18.5:
                kategori = "Di bawah rentang IMT dewasa umum"
            elif hasil < 25:
                kategori = "Rentang IMT dewasa umum"
            elif hasil < 30:
                kategori = "Di atas rentang IMT dewasa umum"
            else:
                kategori = "Rentang obesitas dewasa"

            st.success(f"Interpretasi: {kategori}")

        st.caption(
            "Hasil ini merupakan informasi edukatif, "
            "bukan diagnosis medis."
        )
