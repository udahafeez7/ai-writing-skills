# Kata dan frasa pengisi yang dilarang

Dua tingkat. **Tingkat 1 (larangan)**: jangan pernah dipakai dalam keluaran; bila muncul di draf, tulis ulang kalimatnya di sekitar maksud sebenarnya. **Tingkat 2 (periksa konteks)**: boleh bila kata itu istilah teknis atau memang diperlukan (misalnya "signifikan" dalam uji statistik); hapus bila hanya hiasan.

Sumber tiap baris: (P) permintaan pengguna, (A) hipotesis penyusun dari pengamatan keluaran model berbahasa Indonesia, (W) ada padanannya di daftar Wikipedia *Signs of AI writing*, (R) didukung riset di `detect-ai-writing/references/evidence.md`. Daftar ini bukan hasil korpus; perlakukan sebagai hipotesis yang terus ditambah.

## Tingkat 1: larangan, bahasa Indonesia

| Kata atau frasa | Sumber | Ganti dengan |
| --- | --- | --- |
| semata-mata, semata | P | hapus; "hanya" bila benar-benar membatasi |
| sejatinya, pada hakikatnya, pada dasarnya (sebagai pembuka) | A | hapus |
| tidak dapat dipungkiri, tak dapat dipungkiri, tak pelak, tak ayal | A, W (significance) | hapus; nyatakan faktanya |
| niscaya, senantiasa, kian | A | "pasti", "selalu", "makin" bila perlu |
| mumpuni, paripurna, mutakhir (untuk hal biasa) | A | sebut kemampuan atau versi yang dimaksud |
| menjelajahi, menyelami, mengupas tuntas, mengurai (kiasan untuk "membahas") | A, W (delve) | "membahas", "menguji", "mengukur" |
| patut dicatat, perlu digarisbawahi, menarik untuk dicermati, penting untuk dicatat | A, W (it is worth noting) | hapus; langsung ke isinya |
| memainkan peran penting, memegang peranan, menjadi kunci, menjadi pilar, menjadi fondasi, merupakan tonggak | A, W (significance) | kata kerja biasa: "mengatur", "menghitung", "dipakai untuk" |
| tidak terlepas dari, seiring dengan perkembangan, di tengah arus, di era digital saat ini, dalam dunia yang terus berkembang | A, W (opener) | hapus pembuka; mulai dari fakta |
| lanskap (kiasan), permadani, ekosistem (kiasan untuk "lingkungan kerja") | A, W (landscape, tapestry) | sebut hal konkretnya |
| mencerminkan komitmen, menegaskan komitmen, membuktikan dedikasi, menjadi bukti | A, W (testament) | hapus klaim; tunjukkan tindakan |
| bukan sekadar X, melainkan Y; tidak hanya X, tetapi juga Y (bila X tidak pernah diklaim siapa pun) | A, W (negative parallelism) | nyatakan Y |
| dengan demikian dapat disimpulkan, secara keseluruhan (penutup yang mengulang) | A, W (summary) | hapus bila hanya mengulang |
| semoga bermanfaat, semoga membantu, silakan hubungi kami bila | W (chat leftover) | hapus |

## Tingkat 1: larangan, bahasa Inggris

delve, tapestry, testament, underscore (kata kerja), showcase, foster, leverage, robust (kiasan), seamless, cutting-edge, holistic, synergy, unlock, navigate the complexities, in the realm of, in today's fast-paced, ever-evolving, game-changer, paradigm shift, it is worth noting, it is important to note, at the end of the day, not only... but also (bila X tidak pernah diklaim), in conclusion (penutup yang mengulang). Sumber: W dan R (Kobak 2025, Berni 2026).

## Tingkat 2: periksa konteks

signifikan (boleh dalam uji statistik dengan nilai p), optimal (boleh bila ada fungsi tujuan), komprehensif, holistik, inovatif, strategis, berkelanjutan, transformatif, dinamis, relevan, sinergi, kolaboratif, berbagai, sejumlah, beberapa (tanpa angka), secara (yang bisa dihapus: "secara efektif"), guna, dalam rangka, demi (sebagai kata depan tujuan; "untuk" biasanya cukup), merupakan (ganti "adalah" atau hapus), sebuah/suatu (hapus bila tidak menandai kekhususan).

## Cara menambah

Tambahkan satu baris per kata di tabel yang sesuai, beri sumber (P bila dari pengguna), dan tambahkan kata yang sama ke daftar `pengisi` dalam `resume-ai-dashboard/scripts/score.py` agar dasbor ikut menandainya. Kata yang ternyata lazim pada penulis manusia di bidang Anda dipindahkan ke Tingkat 2, jangan dihapus, supaya riwayatnya tetap ada.
