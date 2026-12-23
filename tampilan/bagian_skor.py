import pandas as pd
import streamlit as st

from penilai.hasil import Hasil
from skor.laporan_skor import LaporanSkor
from skor.pasangan import Pasangan
from skor.penghitung_skor import PenghitungSkor
from tampilan.kartu_hasil import LABEL

KOLOM_UKURAN = 'Ukuran asli (cm)'
CARA_UKUR = ('Ukur dari sisi kloset ke benda pertama di sampingnya, di sisi yang lebih lega, '
             'pada lantai sepanjang 50 cm yang paling lapang. Keset tidak dihitung.')


def tampilkan_skor(hasil_per_foto: dict[str, Hasil]) -> None:
    st.header('Cek ketepatannya')
    st.write('Punya ukuran aslinya? Isi kolom terakhir, lalu skornya muncul di bawah tabel.')
    st.caption(CARA_UKUR)
    tabel = _isi_ukuran(hasil_per_foto)
    st.download_button('Unduh tabel (CSV)', tabel.to_csv(index=False), 'hasil.csv', 'text/csv')
    pasangan = _pasangkan(tabel, hasil_per_foto)
    if pasangan:
        _tampilkan_laporan(PenghitungSkor().hitung(pasangan))


def _isi_ukuran(hasil_per_foto: dict[str, Hasil]) -> pd.DataFrame:
    tabel = pd.DataFrame([_jadi_baris(nama, hasil) for nama, hasil in hasil_per_foto.items()])
    kolom_terkunci = [kolom for kolom in tabel.columns if kolom != KOLOM_UKURAN]
    pengaturan = {KOLOM_UKURAN: st.column_config.NumberColumn(min_value=0, max_value=1000, step=1)}
    return st.data_editor(tabel, disabled=kolom_terkunci, column_config=pengaturan, hide_index=True)


def _jadi_baris(nama: str, hasil: Hasil) -> dict:
    return {'Foto': nama, 'Perkiraan AI (cm)': hasil.side_cm, 'Untuk 55 cm': LABEL[hasil.n55],
            'Untuk 75 cm': LABEL[hasil.n75], KOLOM_UKURAN: float('nan')}


def _pasangkan(tabel: pd.DataFrame, hasil_per_foto: dict[str, Hasil]) -> list[Pasangan]:
    terisi = tabel.dropna(subset=[KOLOM_UKURAN])
    return [Pasangan(hasil_per_foto[baris['Foto']], baris[KOLOM_UKURAN]) for _, baris in terisi.iterrows()]


def _tampilkan_laporan(laporan: LaporanSkor) -> None:
    kolom = st.columns(4)
    kolom[0].metric('Salah bilang cukup', f'{laporan.salah_cukup} dari {laporan.kasus_tidak_cukup}')
    kolom[1].metric('Benar kalau yakin', f'{laporan.benar_saat_yakin} dari {laporan.jawaban_yakin}')
    kolom[2].metric('Cukup dan dikenali', f'{laporan.dikenali_cukup} dari {laporan.kasus_cukup}')
    kolom[3].metric('Meleset (nilai tengah)', f'{laporan.galat_tengah_cm:.0f} cm')
    st.caption(f'Dari {laporan.jumlah_foto} foto, masing-masing diuji untuk 55 cm dan 75 cm. '
               'Yang paling berbahaya adalah salah bilang cukup.')
