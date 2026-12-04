


import streamlit as st

# ==================================
# PENGATURAN HALAMAN
# ==================================

st.set_page_config(
    page_title="NutriCheck",
    page_icon="🥗",
    layout="centered"
)

# ==================================
# MENU NAVIGASI
# ==================================

st.sidebar.title("🥗 NutriCheck")
st.sidebar.caption("Kenali Gizi, Jaga Kesehatan")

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

# ==================================
# FUNGSI PERHITUNGAN IMT
# ==================================

def hitung_imt(berat, tinggi):
    tinggi_meter = tinggi / 100
    return berat / (tinggi_meter ** 2)


# ==================================
# MENU BERANDA
# ==================================

if menu == "Beranda":

    st.title("🥗 Selamat Datang di NutriCheck")

    st.subheader("Aplikasi Penghitung Status Gizi")

    st.write(
        "NutriCheck merupakan aplikasi edukasi "
        "yang membantu pengguna mengenal Indeks "
        "Massa Tubuh (IMT) dan informasi gizi."
    )

    st.divider()

    st.subheader("Fitur Aplikasi")

    st.markdown("""
    - 🧮 **Kalkulator IMT**  
      Menghitung Indeks Massa Tubuh.

    - 📚 **Edukasi Gizi**  
      Mengenal informasi gizi dan pola makan sehat.

    - 📋 **Riwayat**  
      Melihat hasil perhitungan sebelumnya.

    - ℹ️ **Tentang Aplikasi**  
      Mengenal aplikasi NutriCheck.
    """)

    st.info("Pilih menu di sebelah kiri untuk memulai.")


# ==================================
# MENU KALKULATOR IMT
# ==================================

elif menu == "Kalkulator IMT":

    st.title("🧮 Kalkulator IMT")

    st.write(
        "Masukkan data diri untuk menghitung "
        "Indeks Massa Tubuh."
    )

    st.divider()

    st.header("Data Pengguna")

    nama = st.text_input("Nama Pengguna")

    usia = st.number_input(
        "Usia (tahun)",
        min_value=1,
        max_value=100,
        value=17
    )

    jenis_kelamin = st.selectbox(
        "Jenis Kelamin",
        ["Pilih", "Laki-laki", "Perempuan"]
    )

    berat = st.number_input(
        "Berat Badan (kg)",
        min_value=0.0,
        value=0.0,
        step=0.1
    )

    tinggi = st.number_input(
        "Tinggi Badan (cm)",
        min_value=0.0,
        value=0.0,
        step=0.1
    )

    if st.button("Hitung IMT", use_container_width=True):

        if nama.strip() == "":
            st.warning("Silakan masukkan nama terlebih dahulu.")

        elif jenis_kelamin == "Pilih":
            st.warning("Silakan pilih jenis kelamin.")

        elif berat <= 0 or tinggi <= 0:
            st.error("Data berat dan tinggi tidak valid.")

        else:

            hasil = hitung_imt(berat, tinggi)

            st.divider()
            st.header("Hasil Perhitungan")

            st.write(f"Nama: **{nama}**")

            st.metric(
                "Indeks Massa Tubuh",
                f"{hasil:.2f} kg/m²"
            )

            if usia < 18:

                st.info(
                    "Kamu termasuk kelompok remaja. "
                    "Penilaian status gizi perlu menggunakan "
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


# ==================================
# MENU EDUKASI GIZI
# ==================================

elif menu == "Edukasi Gizi":

    st.title("📚 Edukasi Gizi")

    st.write("Pelajari dasar-dasar gizi seimbang.")

    st.subheader("Apa Itu Gizi Seimbang?")

    st.write(
        "Gizi seimbang adalah susunan makanan sehari-hari "
        "yang mengandung zat gizi dalam jenis dan jumlah "
        "yang sesuai dengan kebutuhan tubuh."
    )

    st.subheader("4 Pilar Gizi Seimbang")

    st.markdown("""
    1. Mengonsumsi makanan beragam.
    2. Membiasakan perilaku hidup bersih.
    3. Melakukan aktivitas fisik secara teratur.
    4. Memantau berat badan secara berkala.
    """)

    st.subheader("Isi Piringku")

    st.write(
        "Biasakan mengonsumsi makanan pokok, lauk-pauk, "
        "sayur, dan buah dengan porsi yang seimbang."
    )


# ==================================
# MENU RIWAYAT
# ==================================

elif menu == "Riwayat":

    st.title("📋 Riwayat Perhitungan")

    st.info(
        "Fitur penyimpanan riwayat perhitungan "
        "akan dikembangkan pada tahap berikutnya."
    )


# ==================================
# MENU TENTANG APLIKASI
# ==================================

elif menu == "Tentang Aplikasi":

    st.title("ℹ️ Tentang NutriCheck")

    st.write(
        "NutriCheck adalah aplikasi edukasi gizi "
        "yang dibuat untuk membantu pengguna "
        "mengenal Indeks Massa Tubuh dan gizi seimbang."
    )

    st.divider()

    st.subheader("Tujuan Aplikasi")

    st.write(
        "Meningkatkan pengetahuan masyarakat "
        "mengenai pentingnya menjaga pola hidup "
        "dan memahami informasi gizi."
    )

    st.caption("NutriCheck © 2026")
