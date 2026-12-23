from pathlib import Path

import streamlit as st

from penilai.galat import GalatPenilaian
from penilai.hasil import Hasil
from penilai.penilai_claude import PenilaiClaude
from penilai.penilai_ruang import PenilaiRuang
from penilai.penyiap_foto import PenyiapFoto
from tampilan.bagian_skor import tampilkan_skor
from tampilan.kartu_hasil import tampilkan_gagal, tampilkan_hasil
from tampilan.panel_koneksi import pilih_koneksi

JENIS_FOTO = ['jpg', 'jpeg', 'png', 'webp']
GAMBAR_AREA = Path(__file__).parent / 'gambar' / 'area.svg'


def main() -> None:
    st.set_page_config(page_title='Cek ruang di samping kloset')
    tampilkan_pembuka()
    koneksi = pilih_koneksi()
    berkas = st.file_uploader('Foto toilet', JENIS_FOTO, accept_multiple_files=True)
    if koneksi is None:
        st.info('Isi kunci API dulu di panel kiri. Di HP, buka lewat tanda panah di kiri atas.')
    if st.button('Nilai foto', type='primary', disabled=not berkas or koneksi is None):
        st.session_state.jawaban = nilai_semua(berkas, PenilaiClaude(*koneksi))
    tampilkan_jawaban(st.session_state.get('jawaban', []))


def tampilkan_pembuka() -> None:
    st.title('Cek ruang di samping kloset')
    st.write('Unggah foto toilet. AI menilai apakah lantai di samping klosetnya cukup lega untuk orang yang membantu.')
    st.image(GAMBAR_AREA.read_text(encoding='utf-8'), caption='Cukup kalau kotak kuning ini kosong di salah satu sisi kloset.')
    st.warning('Ini alat uji coba dan bisa salah, terutama kalau ada kaca shower. Cukup menurut ukuran belum tentu aman '
               'untuk dibantu pindah. Kalau bisa, tetap minta orang di lokasi mengukurnya.')
    st.caption('Foto dikirim ke Anthropic untuk dinilai. Jangan unggah foto yang ada orangnya.')


def nilai_semua(berkas: list, penilai: PenilaiRuang) -> list[tuple[str, bytes, Hasil | str]]:
    kemajuan = st.progress(0.0)
    jawaban = []
    for urutan, foto in enumerate(berkas, 1):
        kemajuan.progress((urutan - 1) / len(berkas), f'Menilai foto {urutan} dari {len(berkas)}…')
        jawaban.append((f'{urutan}. {foto.name}', *nilai_satu(foto.getvalue(), penilai)))
    kemajuan.empty()
    return jawaban


def nilai_satu(isi_berkas: bytes, penilai: PenilaiRuang) -> tuple[bytes, Hasil | str]:
    """Foto yang sudah disiapkan beserta hasilnya, atau pesan galatnya."""
    foto_jpeg = b''
    try:
        foto_jpeg = PenyiapFoto().siapkan(isi_berkas)
        return foto_jpeg, penilai.nilai(foto_jpeg)
    except GalatPenilaian as galat:
        return foto_jpeg, str(galat)


def tampilkan_jawaban(jawaban: list[tuple[str, bytes, Hasil | str]]) -> None:
    berhasil = {}
    for nama, foto_jpeg, hasil in jawaban:
        if isinstance(hasil, Hasil):
            tampilkan_hasil(nama, foto_jpeg, hasil)
            berhasil[nama] = hasil
        else:
            tampilkan_gagal(nama, hasil)
    if berhasil:
        tampilkan_skor(berhasil)


main()
