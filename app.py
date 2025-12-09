import streamlit as st
import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

from data_preprocessing import load_data
from euler_model import simulate_sir

st.title("Model SIR (Metode Euler)")

# ============================================================
# 1. MUAT DATA AKTUAL
# ============================================================
data = load_data()
active_cases = data['active']
num_days = len(data)

# ============================================================
# 2. SIDEBAR INPUT PARAMETER
# ============================================================
st.sidebar.header("Pengaturan Parameter Model")

beta = st.sidebar.slider("Laju penularan (beta)", 0.0, 1.0, 0.3, 0.01)
gamma = st.sidebar.slider("Laju pemulihan (gamma)", 0.0, 1.0, 0.1, 0.01)

I0 = st.sidebar.number_input("Kasus terinfeksi awal (I0)", min_value=0, value=int(active_cases.iloc[0]))
R0 = st.sidebar.number_input("Kasus sembuh awal (R0)", min_value=0, value=0)

N = st.sidebar.number_input("Total populasi (N)", min_value=1, value=1000000)

days = st.sidebar.slider("Durasi simulasi (hari)", 1, num_days, num_days)
step = st.sidebar.number_input("Langkah waktu (step)", min_value=0.1, max_value=10.0, value=1.0, step=0.1)

# ============================================================
# 3. JALANKAN SIMULASI SIR MENGGUNAKAN METODE EULER
# ============================================================
t, S, I, R = simulate_sir(beta, gamma, I0, R0, N, days, step)

# ============================================================
# 4. MENYAMAKAN PANJANG DATA SIMULASI VS DATA AKTUAL
# ============================================================
steps_count = int(days / step) + 1

sim_values = I[:steps_count]
actual_values = active_cases.values[:steps_count]

# Perbaikan mismatch panjang array
min_len = min(len(sim_values), len(actual_values))

sim_values = sim_values[:min_len]
actual_values = actual_values[:min_len]
t = t[:min_len]
dates = data['date'].values[:min_len]

# ============================================================
# 5. HITUNG MSE
# ============================================================
mse = np.mean((sim_values - actual_values) ** 2)

# ============================================================
# 6. VISUALISASI DATA AKTUAL
# ============================================================
st.subheader("Data Kasus Aktif COVID-19 (Aktual)")

fig1, ax1 = plt.subplots()
ax1.plot(dates, actual_values, label='Aktual', linewidth=2)
ax1.set_xlabel("Tanggal")
ax1.set_ylabel("Kasus Aktif")
ax1.set_title("Data Kasus Aktif COVID-19")
ax1.legend()
plt.xticks(rotation=45)
st.pyplot(fig1)

# ============================================================
# 7. VISUALISASI HASIL SIMULASI SIR
# ============================================================
st.subheader("Hasil Simulasi Model SIR (Euler) - Kasus Terinfeksi (I)")

fig2, ax2 = plt.subplots()
ax2.plot(t, sim_values, label='Simulasi (I)', color='orange', linewidth=2)
ax2.set_xlabel("Hari")
ax2.set_ylabel("Jumlah Terinfeksi")
ax2.set_title("Simulasi Model SIR")
ax2.legend()
st.pyplot(fig2)

# ============================================================
# 8. TAMPILKAN MSE
# ============================================================
st.markdown(f"### **Mean Squared Error (MSE): {mse:.2f}**")
