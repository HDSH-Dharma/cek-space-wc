# Cek Space WC

Unggah foto toilet, lalu AI memperkirakan selebar apa tempat berdiri di samping klosetnya. Jawabannya untuk dua ukuran, 55 cm dan 75 cm: **Cukup**, **Tidak cukup**, atau **Tidak bisa dipastikan**.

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
3. Punya ukuran aslinya? Isi di tabel paling bawah, lalu skornya muncul: berapa kali AI salah bilang cukup, berapa kali benar, dan berapa cm melesetnya.

## Seberapa tepat?

Pertanyaan ke AI dan cara menghitung skornya diambil dari uji awal di [wc-companion](https://github.com/HDSH-Dharma/wc-companion). Pada 35 foto dari 34 kamar mandi rumah, model yang diuji (keluarga Opus) salah bilang "cukup" 1 dari 39 kali, dengan batas atas 95% sebesar 13%.

Angka itu belum tentu berlaku untuk fotomu:

- Foto yang diuji sudah disaring, dan semuanya kamar mandi rumah.
- Ukuran pembandingnya sendiri belum stabil di dekat batas.
- Di alat ini tiap foto ditanyakan sendiri-sendiri dan ada tambahan pertanyaan "apakah klosetnya terlihat". Bentuk ini belum diuji ulang.
- Kaca shower, cermin, dan sudut miring bisa mengecoh.

## Privasi

Foto dikecilkan dan data lokasinya dibuang sebelum dikirim ke Anthropic. Alat ini tidak menyimpan foto, tetapi Anthropic bisa menyimpannya sesuai kebijakan privasinya. Jangan unggah foto yang ada orangnya.

## Isi folder

- `app.py`: mengatur alur halaman.
- `pertanyaan/`: pertanyaan yang dikirim ke AI.
- `penilai/`: menyiapkan foto dan meminta jawaban AI. Untuk memakai AI lain, buat kelas baru dari `PenilaiRuang`.
- `skor/`: membandingkan jawaban AI dengan ukuran asli.
- `tampilan/`: bagian-bagian halaman.
- `tests/`: jalankan dengan `pip install -r requirements-dev.txt`, lalu `pytest`.
