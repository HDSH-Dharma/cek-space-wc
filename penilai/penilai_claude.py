import base64
from pathlib import Path

import anthropic
from pydantic import ValidationError

from penilai.galat import GalatPenilaian
from penilai.hasil import Hasil
from penilai.penilai_ruang import PenilaiRuang
from penilai.pesan_galat import jelaskan

BERKAS_PERTANYAAN = Path(__file__).parent.parent / 'pertanyaan' / 'ruang_samping.txt'


class PenilaiClaude(PenilaiRuang):
    MAKS_TOKEN = 16000
    KETELITIAN = 'medium'

    def __init__(self, klien: anthropic.Anthropic, model: str):
        self._klien = klien
        self._model = model
        self._pertanyaan = BERKAS_PERTANYAAN.read_text(encoding='utf-8')

    def nilai(self, foto_jpeg: bytes) -> Hasil:
        jawaban = self._tanya(foto_jpeg)
        self._pastikan_selesai(jawaban)
        self._pastikan_masuk_akal(jawaban.parsed_output)
        return jawaban.parsed_output

    def _tanya(self, foto_jpeg: bytes):
        try:
            return self._klien.messages.parse(
                model=self._model,
                max_tokens=self.MAKS_TOKEN,
                output_config={'effort': self.KETELITIAN},
                output_format=Hasil,
                messages=[{'role': 'user', 'content': self._isi_pesan(foto_jpeg)}],
            )
        except anthropic.APIError as galat:
            raise GalatPenilaian(jelaskan(galat)) from galat
        except ValidationError as galat:
            raise GalatPenilaian('Jawaban AI terpotong. Coba nilai lagi.') from galat

    def _isi_pesan(self, foto_jpeg: bytes) -> list[dict]:
        data = base64.standard_b64encode(foto_jpeg).decode('utf-8')
        return [
            {'type': 'image', 'source': {'type': 'base64', 'media_type': 'image/jpeg', 'data': data}},
            {'type': 'text', 'text': self._pertanyaan},
        ]

    @staticmethod
    def _pastikan_selesai(jawaban) -> None:
        if jawaban.stop_reason == 'refusal':
            raise GalatPenilaian('AI menolak menilai foto ini.')
        if jawaban.stop_reason != 'end_turn' or jawaban.parsed_output is None:
            raise GalatPenilaian('AI tidak memberi jawaban yang utuh. Coba nilai lagi.')

    @staticmethod
    def _pastikan_masuk_akal(hasil: Hasil) -> None:
        if not hasil.toilet_visible:
            raise GalatPenilaian('Klosetnya tidak terlihat di foto ini.')
        if not hasil.masuk_akal():
            raise GalatPenilaian('Jawaban AI saling bertentangan, jadi tidak dipakai. Coba nilai lagi.')
