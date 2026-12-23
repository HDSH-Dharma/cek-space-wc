from typing import Literal

from pydantic import BaseModel

Keputusan = Literal['fit', 'no', 'unsure']


# Nama kolomnya sama dengan yang diminta di pertanyaan/ruang_samping.txt.
class Hasil(BaseModel):
    toilet_visible: bool
    side_cm: int
    n55: Keputusan
    n75: Keputusan

    def keputusan(self) -> dict[int, Keputusan]:
        return {55: self.n55, 75: self.n75}

    def masuk_akal(self) -> bool:
        """Yang cukup untuk 75 cm pasti cukup untuk 55 cm, dan yang kurang untuk 55 cm pasti kurang untuk 75 cm."""
        if not 0 <= self.side_cm <= 150:
            return False
        if self.n75 == 'fit':
            return self.n55 == 'fit'
        if self.n55 == 'no':
            return self.n75 == 'no'
        return True
