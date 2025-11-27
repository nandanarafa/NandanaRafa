import streamlit as st
import math

st.title("🔺 Kalkulator Segitiga")

menu = st.selectbox(
    "Pilih jenis perhitungan:",
    ["Hitung Luas", "Hitung Keliling", "Hitung Tinggi"]
)

st.write("---")

# -----------------------------
# 1. Hitung Luas Segitiga
# -----------------------------
if menu == "Hitung Luas":
    st.subheader("Menghitung Luas Segitiga")
    alas = st.number_input("Masukkan alas (a):", min_value=0.0)
    tinggi = st.number_input("Masukkan tinggi (t):", min_value=0.0)

    if st.button("Hitung Luas"):
        if alas > 0 and tinggi > 0:
            luas = 0.5 * alas * tinggi
            st.success(f"Luas segitiga adalah: **{luas}**")
        else:
            st.error("Alas dan tinggi harus lebih dari 0!")

# -----------------------------
# 2. Hitung Keliling Segitiga
# -----------------------------
elif menu == "Hitung Keliling":
    st.subheader("Menghitung Keliling Segitiga")
    a = st.number_input("Masukkan sisi a:", min_value=0.0)
    b = st.number_input("Masukkan sisi b:", min_value=0.0)
    c = st.number_input("Masukkan sisi c:", min_value=0.0)

    if st.button("Hitung Keliling"):
        if a > 0 and b > 0 and c > 0:
            keliling = a + b + c
            st.success(f"Keliling segitiga adalah: **{keliling}**")
        else:
            st.error("Semua sisi harus lebih dari 0!")

# -----------------------------
# 3. Hitung Tinggi Segitiga
# -----------------------------
elif menu == "Hitung Tinggi":
    st.subheader("Menghitung Tinggi Segitiga")
    alas = st.number_input("Masukkan alas (a):", min_value=0.0)
    luas = st.number_input("Masukkan luas segitiga:", min_value=0.0)

    if st.button("Hitung Tinggi"):
        if alas > 0 and luas > 0:
            tinggi = (2 * luas) / alas
            st.success(f"Tinggi segitiga adalah: **{tinggi}**")
        else:
            st.error("Alas dan luas harus lebih dari 0!")
