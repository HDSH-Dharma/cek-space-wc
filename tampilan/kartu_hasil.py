import streamlit as st

from penilai.hasil import Hasil, Keputusan

LABEL = {'fit': 'Cukup', 'no': 'Tidak cukup', 'unsure': 'Tidak bisa dipastikan'}
KOTAK = {'fit': st.success, 'no': st.error, 'unsure': st.warning}
SARAN_FOTO_ULANG = 'Coba foto ulang dari depan, dengan kloset dan lantai di kedua sisinya terlihat.'


def tampilkan_hasil(nama: str, foto_jpeg: bytes, hasil: Hasil) -> None:
    kolom_foto, kolom_jawaban = st.columns(2)
    kolom_foto.image(foto_jpeg, caption=nama)
    with kolom_jawaban:
        for ukuran, keputusan in hasil.keputusan().items():
            _tampilkan_keputusan(ukuran, keputusan)
        st.write(f'Perkiraan ruang: **{_tulis_ukuran(hasil.side_cm)}**')
        if 'unsure' in hasil.keputusan().values():
            st.caption(SARAN_FOTO_ULANG)


def tampilkan_gagal(nama: str, pesan: str) -> None:
    st.error(f'**{nama}** belum dinilai. {pesan}')


def _tampilkan_keputusan(ukuran: int, keputusan: Keputusan) -> None:
    KOTAK[keputusan](f'**{LABEL[keputusan]}** untuk tempat berdiri selebar {ukuran} cm')


def _tulis_ukuran(sisi_cm: int) -> str:
    return '150 cm atau lebih' if sisi_cm >= 150 else f'sekitar {sisi_cm} cm'
