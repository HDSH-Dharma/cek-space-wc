from statistics import median

from penilai.hasil import Keputusan
from skor.laporan_skor import LaporanSkor
from skor.pasangan import Pasangan


class PenghitungSkor:
    """Cara menghitungnya sama dengan di penelitian: tiap foto diuji untuk 55 cm dan 75 cm."""
    BATAS_GALAT_CM = 100  # di atas ini ruangnya sudah lega, jadi selisihnya tidak dihitung

    def hitung(self, daftar: list[Pasangan]) -> LaporanSkor:
        kasus = [butir for pasangan in daftar for butir in self._kasus(pasangan)]
        yakin = [(jawaban, cukup) for jawaban, cukup in kasus if jawaban != 'unsure']
        return LaporanSkor(
            jumlah_foto=len(daftar),
            salah_cukup=sum(jawaban == 'fit' and not cukup for jawaban, cukup in kasus),
            kasus_tidak_cukup=sum(not cukup for _, cukup in kasus),
            dikenali_cukup=sum(jawaban == 'fit' and cukup for jawaban, cukup in kasus),
            kasus_cukup=sum(cukup for _, cukup in kasus),
            benar_saat_yakin=sum((jawaban == 'fit') == cukup for jawaban, cukup in yakin),
            jawaban_yakin=len(yakin),
            galat_tengah_cm=median(self._galat(pasangan) for pasangan in daftar),
        )

    @staticmethod
    def _kasus(pasangan: Pasangan) -> list[tuple[Keputusan, bool]]:
        return [(jawaban, pasangan.ukuran_cm >= butuh)
                for butuh, jawaban in pasangan.hasil.keputusan().items()]

    def _galat(self, pasangan: Pasangan) -> float:
        taksiran = min(pasangan.hasil.side_cm, self.BATAS_GALAT_CM)
        ukuran = min(pasangan.ukuran_cm, self.BATAS_GALAT_CM)
        return abs(taksiran - ukuran)
