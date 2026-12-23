from io import BytesIO

import pytest
from PIL import Image

from penilai.galat import GalatPenilaian
from penilai.penyiap_foto import PenyiapFoto

TAG_ARAH, TAG_LOKASI = 0x0112, 0x8825


def foto_ponsel() -> bytes:
    """Foto 3000x2000 yang ditandai harus diputar 90 derajat dan menyimpan lokasi."""
    foto = Image.new('RGB', (3000, 2000), 'white')
    exif = foto.getexif()
    exif[TAG_ARAH] = 6
    exif.get_ifd(TAG_LOKASI)[1] = 'S'
    keluaran = BytesIO()
    foto.save(keluaran, 'JPEG', exif=exif)
    return keluaran.getvalue()


def test_foto_ditegakkan_dan_dikecilkan():
    assert Image.open(BytesIO(PenyiapFoto().siapkan(foto_ponsel()))).size == (667, 1000)


def test_lokasi_di_foto_terbuang():
    assert dict(Image.open(BytesIO(foto_ponsel())).getexif().get_ifd(TAG_LOKASI))
    assert not dict(Image.open(BytesIO(PenyiapFoto().siapkan(foto_ponsel()))).getexif())


def test_berkas_bukan_foto_ditolak_dengan_pesan_jelas():
    with pytest.raises(GalatPenilaian, match='tidak bisa dibuka'):
        PenyiapFoto().siapkan(b'bukan foto')
