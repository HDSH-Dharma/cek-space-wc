from penilai.hasil import Hasil
from skor.pasangan import Pasangan
from skor.penghitung_skor import PenghitungSkor


def pasangan(jawaban, kosong):
    return Pasangan(Hasil(toilet_visible=True, answer=jawaban, blocker=''), kosong)


def test_salah_bilang_cukup_dihitung_dari_kasus_yang_tidak_cukup():
    laporan = PenghitungSkor().hitung([pasangan('fit', False), pasangan('no', False), pasangan('fit', True)])
    assert (laporan.salah_cukup, laporan.kasus_tidak_cukup) == (1, 2)
    assert (laporan.dikenali_cukup, laporan.kasus_cukup) == (1, 1)
    assert (laporan.benar_saat_yakin, laporan.jawaban_yakin) == (2, 3)


def test_selalu_ragu_tidak_mendapat_nilai_benar():
    laporan = PenghitungSkor().hitung([pasangan('unsure', True)] * 3)
    assert (laporan.jawaban_yakin, laporan.dikenali_cukup, laporan.kasus_cukup) == (0, 0, 3)


def test_selalu_tidak_terlihat_tidak_mengenali_yang_cukup():
    laporan = PenghitungSkor().hitung([pasangan('no', True), pasangan('no', False)])
    assert (laporan.salah_cukup, laporan.dikenali_cukup, laporan.benar_saat_yakin) == (0, 0, 1)
