import json

import anthropic
import httpx2
import pytest

from penilai.galat import GalatPenilaian
from penilai.katalog_model import KatalogModel
from penilai.penilai_claude import PenilaiClaude

JAWABAN = {'toilet_visible': True, 'side_cm': 70, 'n55': 'fit', 'n75': 'unsure'}


def klien_tiruan(balas) -> anthropic.Anthropic:
    http = anthropic.DefaultHttpxClient(transport=httpx2.MockTransport(balas))
    return anthropic.Anthropic(api_key='tiruan', http_client=http, max_retries=0)


def pesan(teks: str, alasan_berhenti: str = 'end_turn') -> httpx2.Response:
    return httpx2.Response(200, json={
        'id': 'msg_1', 'type': 'message', 'role': 'assistant', 'model': 'tiruan', 'stop_sequence': None,
        'stop_reason': alasan_berhenti, 'content': [{'type': 'text', 'text': teks}] if teks else [],
        'usage': {'input_tokens': 1, 'output_tokens': 1}})


def nilai_dengan(balasan: httpx2.Response):
    return PenilaiClaude(klien_tiruan(lambda permintaan: balasan), 'tiruan').nilai(b'foto')


def test_foto_dan_pertanyaan_terkirim_lalu_jawaban_terbaca():
    terkirim = {}

    def balas(permintaan):
        terkirim.update(json.loads(permintaan.content))
        return pesan(json.dumps(JAWABAN))

    hasil = PenilaiClaude(klien_tiruan(balas), 'model-pilihan').nilai(b'foto')
    foto, pertanyaan = terkirim['messages'][0]['content']
    assert (hasil.side_cm, hasil.n55, hasil.n75) == (70, 'fit', 'unsure')
    assert terkirim['model'] == 'model-pilihan'
    assert foto['source']['media_type'] == 'image/jpeg'
    assert '50 cm long stretch' in pertanyaan['text']
    assert terkirim['output_config']['effort'] == 'medium'
    assert terkirim['output_config']['format']['type'] == 'json_schema'


@pytest.mark.parametrize('balasan, potongan_pesan', [
    (pesan(json.dumps({**JAWABAN, 'toilet_visible': False})), 'tidak terlihat'),
    (pesan(json.dumps({**JAWABAN, 'n55': 'no', 'n75': 'fit'})), 'bertentangan'),
    (pesan('{"side_cm": 7', 'max_tokens'), 'terpotong'),
    (pesan('', 'refusal'), 'menolak'),
    (pesan('', 'schema_enforcement_failed'), 'tidak memberi jawaban'),
    (httpx2.Response(401, json={'type': 'error', 'error': {'type': 'authentication_error', 'message': 'x'}}), 'Kunci API salah'),
    (httpx2.Response(429, json={'type': 'error', 'error': {'type': 'rate_limit_error', 'message': 'x'}}), 'Terlalu banyak'),
    (httpx2.Response(500, json={'type': 'error', 'error': {'type': 'api_error', 'message': 'rusak'}}), 'rusak'),
])
def test_jawaban_bermasalah_menjadi_pesan_yang_jelas(balasan, potongan_pesan):
    with pytest.raises(GalatPenilaian, match=potongan_pesan):
        nilai_dengan(balasan)


def test_koneksi_putus_menjadi_pesan_yang_jelas():
    def putus(permintaan):
        raise httpx2.ConnectError('putus')

    with pytest.raises(GalatPenilaian, match='internet'):
        PenilaiClaude(klien_tiruan(putus), 'tiruan').nilai(b'foto')


def test_katalog_hanya_berisi_model_yang_bisa_melihat_foto():
    def model(kode, bisa_melihat):
        bisa, foto = {'supported': True}, {'supported': bisa_melihat}
        return {'id': kode, 'type': 'model', 'display_name': kode.title(), 'created_at': '2026-01-01T00:00:00Z',
                'capabilities': {'image_input': foto, 'structured_outputs': bisa, 'effort': bisa}}

    isi = {'data': [model('contoh-cepat', True), model('contoh-teks', False), model('contoh-opus', True)],
           'has_more': False, 'first_id': 'a', 'last_id': 'b'}
    klien = klien_tiruan(lambda permintaan: httpx2.Response(200, json=isi))
    assert list(KatalogModel(klien).daftar().values()) == ['contoh-opus', 'contoh-cepat']
