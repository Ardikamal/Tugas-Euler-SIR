
import pandas as pd

def load_data(filepath='data/dataset.csv'):
    """
    Memuat data COVID-19 dan menghitung kasus aktif.
    Dataset menggunakan kolom:
    ObservationDate, Confirmed, Deaths, Recovered
    """

    df = pd.read_csv(filepath)

    # Normalisasi kolom tanggal
    if 'ObservationDate' in df.columns:
        df['date'] = pd.to_datetime(df['ObservationDate'])
    elif 'Last Update' in df.columns:
        df['date'] = pd.to_datetime(df['Last Update'])
    else:
        raise KeyError("Kolom tanggal tidak ditemukan di dataset!")

    # Gabungkan data berdasarkan tanggal (karena datasetmu per-province)
    df = df.groupby('date')[['Confirmed', 'Recovered', 'Deaths']].sum().reset_index()

    # Hitung active cases
    df['active'] = df['Confirmed'] - df['Recovered'] - df['Deaths']

    return df

if __name__ == '__main__':
    data = load_data()
    print(data.head())
    print(data.columns)
