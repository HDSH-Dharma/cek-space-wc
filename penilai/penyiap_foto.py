from io import BytesIO

from PIL import Image, ImageOps, UnidentifiedImageError

from penilai.galat import GalatPenilaian


class PenyiapFoto:
    """Menegakkan dan mengecilkan foto. Data lokasi di dalam foto ikut terbuang."""
    SISI_TERPANJANG = 1000  # sama dengan foto yang dipakai di penelitian
    MUTU_JPEG = 85

    def siapkan(self, isi_berkas: bytes) -> bytes:
        foto = self._buka(isi_berkas)
        foto.thumbnail((self.SISI_TERPANJANG, self.SISI_TERPANJANG))
        return self._jadi_jpeg(foto)

    def _buka(self, isi_berkas: bytes) -> Image.Image:
        try:
            return ImageOps.exif_transpose(Image.open(BytesIO(isi_berkas))).convert('RGB')
        except (UnidentifiedImageError, OSError, Image.DecompressionBombError) as galat:
            raise GalatPenilaian('Berkas ini tidak bisa dibuka sebagai foto.') from galat

    def _jadi_jpeg(self, foto: Image.Image) -> bytes:
        keluaran = BytesIO()
        foto.save(keluaran, 'JPEG', quality=self.MUTU_JPEG)
        return keluaran.getvalue()
