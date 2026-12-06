# ai-writing-skills

Dua skill untuk Claude (format SKILL.md): satu untuk memeriksa apakah tulisan terdengar seperti keluaran mesin, satu lagi untuk menulis atau menulis ulang teks agar alami, spesifik, dan baku, dalam bahasa Indonesia dan Inggris.

| Skill | Fungsi |
| --- | --- |
| detect-ai-writing | Mengaudit teks, menandai pola bernada AI beserta kutipan buktinya, memberi tingkat keyakinan, dan menahan diri dari tuduhan. |
| compose-natural-writing | Menulis atau menulis ulang teks dengan fakta nyata dan suara penulis, lalu memeriksa hasilnya terhadap daftar pola. |

## Pasang

### Sebagai plugin Claude Code

```
/plugin marketplace add udahafeez7/ai-writing-skills
/plugin install ai-writing-skills@ai-writing-skills
```

Catatan: jalur plugin ini belum saya uji di semua versi Claude Code. Kalau gagal, pakai cara manual di bawah.

### Manual

```
git clone https://github.com/udahafeez7/ai-writing-skills.git
mkdir -p ~/.claude/skills
cp -R ai-writing-skills/skills/* ~/.claude/skills/
```

Mulai ulang sesi Claude Code, lalu jalankan /skills untuk memastikan kedua skill muncul. Untuk satu proyek saja, salin ke .claude/skills/ di folder proyek.

### Aplikasi Claude

Zip tiap folder skill (bukan seluruh repositori), lalu unggah lewat pengaturan skill bila organisasi Anda mengizinkan.

## Cara pakai

- "Audit paragraf ini dengan detect-ai-writing."
- "Tulis ulang dengan compose-natural-writing, pakai bahasa Indonesia baku."

Untuk hasil yang mirip suara Anda, sertakan contoh tulisan Anda sendiri. Skill akan meniru panjang kalimat, pilihan kata, dan tanda bacanya.

## Isi repositori

```
skills/detect-ai-writing/SKILL.md
skills/detect-ai-writing/references/patterns.md   (katalog 61 pola)
skills/detect-ai-writing/references/evidence.md   (bukti penelitian)
skills/compose-natural-writing/SKILL.md
skills/compose-natural-writing/references/id-baku.md
```

## Sumber pola dan atribusi

1. Wikipedia, [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing), halaman WikiProject AI Cleanup, dibaca penuh pada 6 Desember 2026. Teks Wikipedia berlisensi [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/). Daftar di sini adalah ringkasan dengan kata-kata sendiri, dan turunannya mengikuti lisensi yang sama untuk bagian itu.
2. PubMed, tiga makalah dengan DOI di references/evidence.md.
3. Consensus, pencarian makalah. Hanya penulis dan tahun yang dicantumkan, DOI belum diverifikasi ulang.

Pola khusus bahasa Indonesia (nomor 55 sampai 61) dan panduan bahasa baku adalah tambahan penyusun. Itu hipotesis, bukan hasil dari tiga sumber di atas.

## Batasan

- Pola menunjukkan kemungkinan, bukan bukti. Penilai manusia dan detektor otomatis sama-sama bisa salah, termasuk menuduh penulis manusia.
- Daftar kata cepat usang dan berbeda antarmodel. Contohnya, "delve" turun tajam setelah ramai dibicarakan.
- Skill ini untuk menyunting tulisan sendiri dan memeriksa naskah dengan adil. Skill ini tidak dimaksudkan untuk menuduh orang atau menipu pemeriksa. Bila sekolah, jurnal, atau tempat kerja Anda mewajibkan pengungkapan penggunaan AI, tetap ungkapkan.
- Skill belum diuji dengan rangkaian evaluasi formal.

## Lisensi

Kode dan teks skill: MIT (lihat LICENSE). Ringkasan yang bersumber dari Wikipedia mengikuti CC BY-SA 4.0.
