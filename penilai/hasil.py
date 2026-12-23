from typing import Literal

from pydantic import BaseModel

Keputusan = Literal['fit', 'no', 'unsure']


# Nama kolomnya sama dengan yang diminta di pertanyaan/ruang_samping.txt.
class Hasil(BaseModel):
    toilet_visible: bool
    answer: Keputusan
    blocker: str

    def masuk_akal(self) -> bool:
        """Lantai yang dibilang kosong tidak mungkin punya penghalang."""
        return not (self.answer == 'fit' and self.blocker.strip())
