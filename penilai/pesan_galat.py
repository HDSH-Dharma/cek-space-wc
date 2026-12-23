import anthropic

PESAN = (
    (anthropic.AuthenticationError, 'Kunci API salah atau sudah tidak berlaku.'),
    (anthropic.PermissionDeniedError, 'Kunci API ini tidak punya izin untuk model tersebut.'),
    (anthropic.NotFoundError, 'Model ini tidak tersedia. Pilih model lain.'),
    (anthropic.RateLimitError, 'Terlalu banyak permintaan. Tunggu sebentar, lalu coba lagi.'),
    (anthropic.APIConnectionError, 'Tidak bisa terhubung ke server AI. Periksa internetmu.'),
)


def jelaskan(galat: anthropic.APIError) -> str:
    """Mengubah galat API jadi kalimat yang bisa ditindaklanjuti pengguna."""
    for jenis, pesan in PESAN:
        if isinstance(galat, jenis):
            return pesan
    return f'Server AI menolak permintaan: {galat.message}'
