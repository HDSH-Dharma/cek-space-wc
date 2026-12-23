import streamlit as st

from penilai.hasil import Hasil

LABEL = {'fit': 'Cukup', 'no': 'Tidak cukup', 'unsure': 'Tidak bisa dipastikan'}
KOTAK = {'fit': st.success, 'no': st.error, 'unsure': st.warning}
PENJELASAN = {
    'fit': 'AI melihat lantai kosong 60 x 70 cm di samping kloset.',
    'no': 'AI melihat penghalang di kedua sisi kloset.',
    'unsure': 'Fotonya kurang jelas. Coba foto ulang dari depan, dengan kloset dan lantai di kedua sisinya terlihat.',
}
PERINGATAN_KACA = ('Cek sendiri apakah ada kaca shower di samping kloset. '
                   'Di penelitiannya, AI tidak melihat kaca di kedua foto yang ada kacanya.')


def tampilkan_hasil(nama: str, foto_jpeg: bytes, hasil: Hasil) -> None:
    kolom_foto, kolom_jawaban = st.columns(2)
    kolom_foto.image(foto_jpeg, caption=nama)
    with kolom_jawaban:
        KOTAK[hasil.answer](f'**{LABEL[hasil.answer]}**')
        st.write(PENJELASAN[hasil.answer])
        if hasil.blocker.strip():
            st.write(f'Penghalang utama: **{hasil.blocker.strip()}**')
        if hasil.answer == 'fit':
            st.warning(PERINGATAN_KACA)


def tampilkan_gagal(nama: str, pesan: str) -> None:
    st.error(f'**{nama}** belum dinilai. {pesan}')
