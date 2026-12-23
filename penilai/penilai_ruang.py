from abc import ABC, abstractmethod

from penilai.hasil import Hasil


class PenilaiRuang(ABC):
    @abstractmethod
    def nilai(self, foto_jpeg: bytes) -> Hasil:
        """Menilai satu foto, atau melempar GalatPenilaian."""
