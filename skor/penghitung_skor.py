from skor.laporan_skor import LaporanSkor
from skor.pasangan import Pasangan


class PenghitungSkor:
    """Cara menghitungnya sama dengan uji 5 di penelitian."""

    def hitung(self, daftar: list[Pasangan]) -> LaporanSkor:
        kasus = [(pasangan.hasil.answer, pasangan.kosong) for pasangan in daftar]
        yakin = [(jawaban, kosong) for jawaban, kosong in kasus if jawaban != 'unsure']
        return LaporanSkor(
            jumlah_foto=len(kasus),
            salah_cukup=sum(jawaban == 'fit' and not kosong for jawaban, kosong in kasus),
            kasus_tidak_cukup=sum(not kosong for _, kosong in kasus),
            dikenali_cukup=sum(jawaban == 'fit' and kosong for jawaban, kosong in kasus),
            kasus_cukup=sum(kosong for _, kosong in kasus),
            benar_saat_yakin=sum((jawaban == 'fit') == kosong for jawaban, kosong in yakin),
            jawaban_yakin=len(yakin),
        )
