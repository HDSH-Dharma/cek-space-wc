from dataclasses import dataclass

from penilai.hasil import Hasil


@dataclass(frozen=True)
class Pasangan:
    """Jawaban AI dan keadaan aslinya menurut orang yang mengukur, untuk satu foto."""
    hasil: Hasil
    kosong: bool
