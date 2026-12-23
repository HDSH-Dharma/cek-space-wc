import pytest

from penilai.hasil import Hasil


@pytest.mark.parametrize('sisi_cm, n55, n75, harapan', [
    (80, 'fit', 'fit', True),
    (60, 'fit', 'unsure', True),
    (60, 'unsure', 'no', True),
    (40, 'no', 'no', True),
    (80, 'no', 'fit', False),
    (80, 'unsure', 'fit', False),
    (50, 'no', 'unsure', False),
    (400, 'fit', 'fit', False),
])
def test_jawaban_yang_bertentangan_ditolak(sisi_cm, n55, n75, harapan):
    assert Hasil(toilet_visible=True, side_cm=sisi_cm, n55=n55, n75=n75).masuk_akal() is harapan
