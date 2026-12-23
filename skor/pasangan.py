from dataclasses import dataclass

from penilai.hasil import Hasil


@dataclass(frozen=True)
class Pasangan:
    """Jawaban AI dan ukuran asli dari pita ukur untuk satu foto."""
    hasil: Hasil
    ukuran_cm: float
