import pytest

from penilai.hasil import Hasil


@pytest.mark.parametrize('jawaban, penghalang, harapan', [
    ('fit', '', True),
    ('fit', ' ', True),
    ('no', 'lemari', True),
    ('no', '', True),
    ('unsure', 'pintu', True),
    ('fit', 'lemari', False),
])
def test_cukup_dengan_penghalang_ditolak(jawaban, penghalang, harapan):
    assert Hasil(toilet_visible=True, answer=jawaban, blocker=penghalang).masuk_akal() is harapan
