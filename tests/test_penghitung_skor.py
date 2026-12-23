from penilai.hasil import Hasil
from skor.pasangan import Pasangan
from skor.penghitung_skor import PenghitungSkor


def pasangan(sisi_cm, n55, n75, ukuran_cm):
    return Pasangan(Hasil(toilet_visible=True, side_cm=sisi_cm, n55=n55, n75=n75), ukuran_cm)


def test_salah_bilang_cukup_dihitung_dari_kasus_yang_tidak_cukup():
    laporan = PenghitungSkor().hitung([pasangan(80, 'fit', 'fit', 60)])
    assert (laporan.salah_cukup, laporan.kasus_tidak_cukup) == (1, 1)
    assert (laporan.dikenali_cukup, laporan.kasus_cukup) == (1, 1)
    assert (laporan.benar_saat_yakin, laporan.jawaban_yakin) == (1, 2)


def test_selalu_ragu_tidak_mendapat_nilai_benar():
    laporan = PenghitungSkor().hitung([pasangan(60, 'unsure', 'unsure', 60)] * 3)
    assert (laporan.jawaban_yakin, laporan.dikenali_cukup, laporan.kasus_cukup) == (0, 0, 3)


def test_ukuran_tepat_di_batas_dianggap_cukup():
    laporan = PenghitungSkor().hitung([pasangan(55, 'fit', 'no', 55)])
    assert (laporan.salah_cukup, laporan.benar_saat_yakin) == (0, 2)


def test_selisih_di_ruang_yang_sudah_lega_tidak_dihitung():
    assert PenghitungSkor().hitung([pasangan(150, 'fit', 'fit', 300)]).galat_tengah_cm == 0
