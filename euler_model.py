import numpy as np

def simulate_sir(beta, gamma, I0, R0, N, days, step=1.0):
    """
    Simulasi model SIR menggunakan metode Euler.
    Parameter:
    - beta: laju penularan (transmisi)
    - gamma: laju pemulihan
    - I0: jumlah kasus terinfeksi awal
    - R0: jumlah kasus sembuh awal
    - N: total populasi
    - days: durasi simulasi (hari)
    - step: langkah waktu Euler (misalnya 1.0 untuk setiap hari)
    Mengembalikan array waktu dan jumlah S, I, R.
    """
    # Inisialisasi nilai awal
    S0 = N - I0 - R0
    # Hitung jumlah langkah iterasi
    steps = int(days / step)
    # Inisialisasi list untuk menyimpan hasil simulasi
    t = [0.0]
    S = [S0]
    I = [I0]
    R = [R0]
    # Iterasi Euler
    for _ in range(steps):
        S_last = S[-1]
        I_last = I[-1]
        R_last = R[-1]
        # Persamaan differensial model SIR
        dS = -beta * S_last * I_last / N
        dI = beta * S_last * I_last / N - gamma * I_last
        dR = gamma * I_last
        # Update menggunakan metode Euler
        S_new = S_last + dS * step
        I_new = I_last + dI * step
        R_new = R_last + dR * step
        # Simpan hasil
        S.append(S_new)
        I.append(I_new)
        R.append(R_new)
        t.append(t[-1] + step)
    # Kembalikan hasil simulasi sebagai array
    return np.array(t), np.array(S), np.array(I), np.array(R)

if __name__ == '__main__':
    # Contoh penggunaan: simulasi dengan parameter tertentu
    beta = 0.3
    gamma = 0.1
    I0 = 10
    R0 = 0
    N = 1000
    days = 160
    step = 1.0
    t, S, I, R = simulate_sir(beta, gamma, I0, R0, N, days, step)
    print("5 nilai pertama kasus I:", I[:5])
