import pandas as pd
import streamlit as st

from penilai.hasil import Hasil
from skor.laporan_skor import LaporanSkor
from skor.pasangan import Pasangan
from skor.penghitung_skor import PenghitungSkor
from tampilan.kartu_hasil import LABEL

BELUM, KOSONG, TERHALANG = 'Belum diukur', 'Kosong', 'Ada penghalang'
CARA_UKUR = ('Ukur kotak 60 x 70 cm seperti di gambar, di sisi kloset yang lebih lega. Pilih "Kosong" kalau tidak ada '
             'benda setinggi 10 cm sampai 1 meter di dalamnya, termasuk yang menggantung dan kaca. Keset tidak dihitung.')


def tampilkan_skor(hasil_per_foto: dict[str, Hasil]) -> None:
    st.header('Cek ketepatannya')
    st.write('Sudah mengukur di lokasi? Pilih keadaan aslinya untuk tiap foto, lalu skornya muncul di bawah.')
    st.caption(CARA_UKUR)
    keadaan = {nama: _tanya_keadaan(nama, hasil) for nama, hasil in hasil_per_foto.items()}
    pasangan = [Pasangan(hasil_per_foto[nama], asli == KOSONG) for nama, asli in keadaan.items() if asli != BELUM]
    if pasangan:
        _tampilkan_laporan(PenghitungSkor().hitung(pasangan))
    st.download_button('Unduh hasil (CSV)', _jadi_csv(hasil_per_foto, keadaan), 'hasil.csv', 'text/csv')


def _tanya_keadaan(nama: str, hasil: Hasil) -> str:
    return st.radio(f'**{nama}** (AI: {LABEL[hasil.answer].lower()})', [BELUM, KOSONG, TERHALANG],
                    horizontal=True, key=f'keadaan {nama}')


def _jadi_csv(hasil_per_foto: dict[str, Hasil], keadaan: dict[str, str]) -> str:
    baris = [{'Foto': nama, 'Jawaban AI': LABEL[hasil.answer], 'Penghalang': hasil.blocker,
              'Keadaan aslinya': keadaan[nama]} for nama, hasil in hasil_per_foto.items()]
    return pd.DataFrame(baris).to_csv(index=False)


def _tampilkan_laporan(laporan: LaporanSkor) -> None:
    kolom = st.columns(3)
    kolom[0].metric('Salah bilang cukup', f'{laporan.salah_cukup} dari {laporan.kasus_tidak_cukup}')
    kolom[1].metric('Benar kalau yakin', f'{laporan.benar_saat_yakin} dari {laporan.jawaban_yakin}')
    kolom[2].metric('Cukup dan dikenali', f'{laporan.dikenali_cukup} dari {laporan.kasus_cukup}')
    st.caption(f'Dari {laporan.jumlah_foto} foto. Yang paling berbahaya adalah salah bilang cukup.')
