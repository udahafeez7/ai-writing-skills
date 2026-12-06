<h1 align="center">ai-writing-skills</h1>

<p align="center">
  <b>Tulisan yang masih terdengar seperti kamu.</b><br>
  Tiga skill untuk Claude yang memeriksa, menulis, dan memantau gaya tulisan.
</p>

<p align="center">
  <img alt="versi" src="https://img.shields.io/badge/versi-1.0.0-5B3FE0">
  <img alt="skill" src="https://img.shields.io/badge/skill-3-0B7F82">
  <img alt="bahasa" src="https://img.shields.io/badge/bahasa-Indonesia%20%7C%20English-C93A2E">
  <img alt="lisensi" src="https://img.shields.io/badge/lisensi-MIT-FFC233">
</p>

## Tiga skill, tiga pekerjaan

| | Skill | Apa yang dikerjakannya | Coba katakan |
| --- | --- | --- | --- |
| 🔴 | `detect-ai-writing` | Membaca teksmu dan menandai pola yang sering muncul pada tulisan mesin. Tiap tanda disertai kutipan pendek dan seberapa kuat buktinya. | "Cek abstrak ini. Ada bagian yang terdengar AI?" |
| 🟢 | `compose-natural-writing` | Menulis dan menyunting dalam bahasa Indonesia baku atau Inggris. Kalimatnya spesifik, dan kata pengisi seperti "semata-mata" tidak boleh lolos. | "Rapikan paragraf ini supaya tidak kaku." |
| 🟣 | `resume-ai-dashboard` | Memeriksa banyak resume sekaligus. Hasilnya dasbor dengan persentase per resume dan versi perbaikan yang bisa langsung disalin. | "Periksa folder resume ini dan tampilkan dasbornya." |

## Kenapa skill ini tidak pernah bilang "ini ditulis AI"?

Itu aturan yang disengaja. Skill hanya melaporkan apa yang terlihat di teks dan seberapa yakin ia. Kamu mendapat daftar yang bisa dicek dan diperbaiki, bukan tuduhan yang tidak bisa dibantah. Alasannya:

- **27%.** Satu detektor gratis menandai median 27% tulisan akademik manusia dari sebelum 2019 sebagai buatan AI.
- **18 dari 98.** Detektor yang bagus pun sering salah bila hanya sedikit teks di tumpukan yang benar-benar AI. Contoh hitungan: sensitivitas 80%, spesifisitas 98%, 10% teks AI, maka 18 dari 98 tanda keliru (Tsigaris dan Teixeira da Silva, 2026).
- **Satu tanda tidak membuktikan apa pun.** Satu tanda pisah panjang atau satu kata formal juga ditemukan pada penulis manusia yang rapi.

Jadi skill menulis seperti ini:

> "Paragraf ini menunjukkan 5 tanda dari 3 kelompok. Teksnya 120 kata, jadi keyakinan saya paling tinggi sedang."

dan tidak pernah seperti ini:

> ~~"Ini ditulis AI."~~

## Cara membaca persentase di dasbor

Angkanya adalah indeks kepadatan pola, dari 0 sampai 100. Ini **bukan** peluang bahwa AI yang menulis. Makin banyak pola dari kelompok yang berbeda, dan makin sedikit fakta konkret di teks, makin tinggi angkanya.

| Indeks | Pita |
| --- | --- |
| di bawah 25 | 🟢 Rendah |
| 25 sampai 54 | 🟡 Sedang |
| 55 ke atas | 🔴 Tinggi |

Teks di bawah 40 kata ditandai "terlalu pendek". Skor berhenti di 100, jadi dua teks yang sama-sama 100 tidak bisa dibandingkan satu sama lain.

## Pasang dalam semenit

```bash
git clone https://github.com/udahafeez7/ai-writing-skills
cd ai-writing-skills
cp -R skills/* ~/.claude/skills/
```

Mulai ulang Claude Code, lalu tulis permintaan seperti contoh di tabel. Dasbor juga bisa dijalankan dari terminal:

```bash
python skills/resume-ai-dashboard/scripts/score.py <folder-atau-berkas> --out scores.json
python skills/resume-ai-dashboard/scripts/render_dashboard.py scores.json --out dashboard.html
```

Isi kolom `rewrite` dan `gaps` di `scores.json` sebelum merender (Claude melakukannya saat skill dipakai). Contoh uji ada di `skills/resume-ai-dashboard/evals/fixtures.txt`.

> **Resume berisi data pribadi.** Jangan unggah resume asli ke repositori publik.

## Dari mana polanya

1. Wikipedia, *Signs of AI writing* (WikiProject AI Cleanup), dibaca penuh pada 6 Desember 2026. Teks halaman berlisensi CC BY-SA; daftar di sini adalah ringkasan dengan kata-kata sendiri.
2. Artikel PubMed dan makalah dari Consensus, lengkap dengan DOI di `skills/detect-ai-writing/references/evidence.md`.
3. Daftar kata pengisi terlarang di `skills/compose-natural-writing/references/kata-pengisi.md`.

Pola khusus bahasa Indonesia di `compose-natural-writing/references/id-baku.md` adalah tambahan penyusun, bukan hasil dari sumber di atas, dan ditandai sebagai hipotesis.

## Batasan

- Daftar pola menunjukkan kemungkinan, bukan bukti. Penilai manusia dan detektor otomatis sama-sama bisa salah.
- Kata yang dianggap tanda AI berubah dari waktu ke waktu dan berbeda antarmodel. Kata "delve" misalnya menurun tajam setelah ramai dibicarakan.
- Skill ini untuk menyunting tulisan sendiri dan memeriksa naskah dengan adil. Skill ini tidak dimaksudkan untuk menuduh orang atau menipu pemeriksa.

Lisensi: MIT.
