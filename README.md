<h1 align="center">ai-writing-skills</h1>

<p align="center">
  <b>Tulisan yang tetap terdengar seperti penulisnya.</b><br>
  Empat skill untuk Claude yang digunakan untuk memeriksa, menulis, menyunting naskah ilmiah, dan memantau gaya tulisan.
</p>

<p align="center">
  <img alt="versi" src="https://img.shields.io/badge/versi-1.1.0-5B3FE0">
  <img alt="skill" src="https://img.shields.io/badge/skill-4-0B7F82">
  <img alt="bahasa" src="https://img.shields.io/badge/bahasa-Indonesia%20%7C%20English-C93A2E">
  <img alt="lisensi" src="https://img.shields.io/badge/lisensi-MIT-FFC233">
</p>

## Empat skill, empat pekerjaan

| | Skill | Apa yang dikerjakannya | Coba katakan |
| --- | --- | --- | --- |
| 🔴 | `detect-ai-writing` | Digunakan untuk membaca teks dan menandai pola yang sering muncul pada tulisan mesin. Setiap tanda disertai kutipan pendek serta tingkat kekuatan buktinya. | "Cek abstrak ini. Ada bagian yang terdengar AI?" |
| 🟢 | `compose-natural-writing` | Digunakan untuk menulis dan menyunting dalam bahasa Indonesia baku ataupun bahasa Inggris. Kalimatnya dibuat spesifik, dan kata pengisi seperti "semata-mata" tidak diperkenankan muncul. | "Rapikan paragraf ini supaya tidak kaku." |
| 🔵 | `academic-language-ieee` | Digunakan untuk menyunting bahasa naskah jurnal IEEE: ejaan Amerika, koma serial, angka, awalan tertutup, dan koma antarklausa, lalu mencatat tiap putaran pemeriksa bahasa IEEE beserta saran yang ditolak. Perubahan tidak boleh menggeser angka, sitasi, atau rujuk silang. | "Rapikan bahasa naskah IEEE Access ini dan catat putarannya." |
| 🟣 | `resume-ai-dashboard` | Digunakan untuk memeriksa banyak resume sekaligus. Hasilnya berupa dasbor yang memuat persentase per resume beserta versi perbaikan yang dapat langsung disalin. | "Periksa folder resume ini dan tampilkan dasbornya." |

## Mengapa skill ini tidak pernah menyatakan "ini ditulis AI"?

Hal tersebut adalah aturan yang disengaja. Skill ini hanya melaporkan apa yang terlihat pada teks dan tingkat keyakinannya. Pengguna memperoleh daftar yang dapat diperiksa dan diperbaiki, bukan tuduhan yang tidak dapat dibantah. Alasannya sebagai berikut:

- **27%.** Satu detektor gratis menandai median 27% tulisan akademik manusia sebelum tahun 2019 sebagai buatan AI.
- **18 dari 98.** Detektor yang baik pun sering keliru apabila hanya sedikit teks dalam tumpukan yang benar-benar ditulis AI. Contoh hitungan: sensitivitas 80%, spesifisitas 98%, 10% teks AI, maka 18 dari 98 tanda keliru (Tsigaris dan Teixeira da Silva, 2026).
- **Satu tanda tidak membuktikan apa pun.** Satu tanda pisah panjang atau satu kata formal juga lazim ditemukan pada penulis manusia yang rapi.

Karena itu, skill ini menulis laporan seperti berikut:

> "Paragraf ini menunjukkan 5 tanda dari 3 kelompok. Teksnya 120 kata, jadi keyakinan saya paling tinggi sedang."

dan tidak pernah seperti berikut:

> ~~"Ini ditulis AI."~~

## Cara membaca persentase di dasbor

Angka pada dasbor adalah indeks kepadatan pola dengan rentang 0 sampai 100. Angka tersebut **bukan** peluang bahwa AI yang menulis. Semakin banyak pola dari kelompok yang berbeda dan semakin sedikit fakta konkret pada teks, semakin tinggi angkanya.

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

Mulai ulang Claude Code, kemudian ajukan permintaan seperti contoh pada tabel. Dasbor juga dapat dijalankan melalui terminal:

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
4. Pola gaya penulis, yang dipelajari dari contoh sebelum dan sesudah, di `skills/compose-natural-writing/references/gaya-penulis.md`.

Pola khusus bahasa Indonesia di `compose-natural-writing/references/id-baku.md` adalah tambahan penyusun, bukan hasil dari sumber di atas, dan ditandai sebagai hipotesis.

## Batasan

- Daftar pola menunjukkan kemungkinan, bukan bukti. Penilai manusia dan detektor otomatis sama-sama dapat melakukan kesalahan.
- Kata yang dianggap sebagai tanda AI berubah dari waktu ke waktu dan berbeda antarmodel. Kata "delve", misalnya, menurun tajam setelah banyak dibicarakan.
- Skill ini digunakan untuk menyunting tulisan sendiri dan memeriksa naskah sesuai dengan kaidah bahasa yang baik. Skill ini tidak dimaksudkan untuk menuduh pihak lain ataupun melakukan tindakan penipuan terhadap pemeriksa.

Lisensi: MIT.
