# Tugas-Euler-SIR

Proyek ini melakukan simulasi penyebaran penyakit menggunakan model SIR dengan metode Euler. Data COVID-19 global (tanggal, confirmed, recovered, deaths) diolah untuk mendapatkan kasus aktif, kemudian dibandingkan dengan hasil simulasi.

## Struktur Folder

- **data/dataset.csv**: Data COVID-19 (tanggal, confirmed, recovered, deaths)  
- **data_preprocessing.py**: Memuat data dan menghitung kasus aktif.  
- **euler_model.py**: Implementasi simulasi SIR (metode Euler).  
- **app.py**: Aplikasi Streamlit (slider parameter, grafik, MSE).  
- **requirements.txt**: Daftar pustaka Python yang dibutuhkan.  
- **notebook_example.ipynb**: Contoh Jupyter Notebook eksplorasi model.

## Cara Menjalankan

1. Pastikan Python 3.8+ terpasang.  
2. Pasang dependensi:  
