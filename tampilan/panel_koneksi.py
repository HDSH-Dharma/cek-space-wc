import os

import anthropic
import streamlit as st

from penilai.katalog_model import KatalogModel
from penilai.pesan_galat import jelaskan


def pilih_koneksi() -> tuple[anthropic.Anthropic, str] | None:
    """Klien dan model yang dipilih, atau None kalau kuncinya belum ada atau belum bisa dipakai."""
    with st.sidebar:
        st.header('Sambungan ke AI')
        kunci = os.environ.get('ANTHROPIC_API_KEY') or _minta_kunci()
        if not kunci:
            return None
        klien = anthropic.Anthropic(api_key=kunci)
        model = _pilih_model(klien)
        return (klien, model) if model else None


def _minta_kunci() -> str:
    return st.text_input('Kunci API Anthropic', type='password', help='Hanya dipakai selama halaman ini terbuka.')


def _pilih_model(klien: anthropic.Anthropic) -> str | None:
    try:
        daftar = _daftar_model(klien.api_key, klien)
    except anthropic.APIError as galat:
        st.error(jelaskan(galat))
        return None
    if not daftar:
        st.error('Kunci ini tidak punya model yang bisa melihat foto.')
        return None
    return daftar[st.selectbox('Model', list(daftar))]


@st.cache_data(ttl=3600, show_spinner='Mengambil daftar model…')
def _daftar_model(kunci: str, _klien: anthropic.Anthropic) -> dict[str, str]:
    return KatalogModel(_klien).daftar()
