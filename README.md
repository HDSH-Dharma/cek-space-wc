# Cek Space WC

Unggah foto toilet, lalu AI menilai apakah lantai di samping klosetnya cukup lega untuk orang yang membantu. Jawabannya **Cukup**, **Tidak cukup**, atau **Tidak bisa dipastikan**.

"Cukup" berarti di salah satu sisi kloset ada lantai kosong 60 x 70 cm, dari samping dudukan sampai 30 cm di depan ujung kloset. Alasannya ada di [laporan penelitiannya](https://github.com/HDSH-Dharma/wc-companion/blob/main/laporan/uji-4.md).

![Halaman utama](docs/tampilan.png)

> Alat uji coba. "Cukup" di sini hanya soal ukuran, belum tentu aman untuk membantu orang pindah ke kloset. Kalau ada orang di lokasi, pita ukur lebih bisa dipercaya.

## Menjalankan

Butuh Python 3.11 ke atas dan kunci API dari [Claude Console](https://platform.claude.com). Tiap foto memakai saldo API.

```bash
git clone https://github.com/HDSH-Dharma/cek-space-wc && cd cek-space-wc
```

```bash
pip install -r requirements.txt
```

```bash
streamlit run app.py
```

Kunci API bisa diketik di halaman, atau disimpan lebih dulu di variabel `ANTHROPIC_API_KEY`. Jangan memasang alat ini di internet dengan kuncimu sendiri, karena semua pengunjung akan memakai saldomu.

## Memakai

1. Unggah satu foto atau lebih (JPG, PNG, WEBP). Ambil dari depan, dengan kloset dan lantai di kedua sisinya terlihat.
2. Tekan **Nilai foto**.
3. Sudah mengukur di lokasi? Pilih keadaan aslinya di bagian bawah, lalu skornya muncul: berapa kali AI salah bilang cukup, dan berapa kali benar.

## Seberapa tepat?

Pertanyaan ke AI dan cara menghitung skornya diambil dari uji 5 di [wc-companion](https://github.com/HDSH-Dharma/wc-companion). Pada 41 foto kamar mandi rumah, model yang diuji salah bilang "cukup":

| Model | Ulangan 1 | Ulangan 2 | Batas atas 95% |
|---|---|---|---|
| Opus | 0 dari 25 | 0 dari 25 | 13% |
| Sonnet | 1 dari 25 | 1 dari 25 | 20% |

Angka itu belum tentu berlaku untuk fotomu:

- **Kaca shower mengecoh AI.** Di dua foto yang areanya tertutup kaca, kedua model bilang cukup.
- Fotonya sudah disaring sehingga lebih jelas daripada foto biasa, dan semuanya kamar mandi rumah.
- Belum dibandingkan dengan orang yang melihat fotonya sendiri.
- Di alat ini tiap foto ditanyakan sendiri-sendiri, dan AI juga ditanya apakah klosetnya terlihat. Bentuk ini belum diuji ulang, dan alatnya belum pernah dicoba dengan kunci API sungguhan.

## Privasi

Foto dikecilkan dan data lokasinya dibuang sebelum dikirim ke Anthropic. Alat ini tidak menyimpan foto, tetapi Anthropic bisa menyimpannya sesuai kebijakan privasinya. Jangan unggah foto yang ada orangnya.

## Isi folder

- `app.py`: mengatur alur halaman.
- `pertanyaan/`: pertanyaan yang dikirim ke AI.
- `gambar/`: gambar area yang harus kosong.
- `penilai/`: menyiapkan foto dan meminta jawaban AI. Untuk memakai AI lain, buat kelas baru dari `PenilaiRuang`.
- `skor/`: membandingkan jawaban AI dengan keadaan aslinya.
- `tampilan/`: bagian-bagian halaman.
- `tests/`: jalankan dengan `pip install -r requirements-dev.txt`, lalu `pytest`.
