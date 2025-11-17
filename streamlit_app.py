import streamlit as st

# Judul aplikasi
st.title("Tugas Project DKK")
st.markdown(
   """
   REVAN DWI APRIANTO (28)
   KELAS X TJKT 1
   """
)
# Input alas dan tinggi
alas = st.number_input("Masukkan alas (cm):", min_value=0.0)
tinggi = st.number_input("Masukkan tinggi (cm):", min_value=0.0)

# Tombol untuk menghitung
if st.button("Hitung Luas"):
    luas = 0.5 * alas * tinggi
    st.success(f"Luas segitiga adalah {luas} cm²")

