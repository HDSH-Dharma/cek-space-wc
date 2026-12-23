from dataclasses import dataclass


@dataclass(frozen=True)
class LaporanSkor:
    jumlah_foto: int
    salah_cukup: int       # AI bilang cukup, padahal tidak. Ini kesalahan yang berbahaya.
    kasus_tidak_cukup: int
    dikenali_cukup: int
    kasus_cukup: int
    benar_saat_yakin: int
    jawaban_yakin: int
    galat_tengah_cm: float
