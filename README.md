# ai-writing-skills

Dua skill untuk Claude (format `SKILL.md`) yang membantu mendeteksi tulisan bernada AI dan menulis keluaran yang terdengar alami.

| Skill | Fungsi |
| --- | --- |
| `detect-ai-writing` | Mengaudit teks, menandai pola bernada AI beserta buktinya, memberi tingkat keyakinan, dan menahan diri dari tuduhan. |
| `compose-natural-writing` | Menulis atau menulis ulang teks agar alami, spesifik, dan baku (Indonesia dan Inggris), lalu memeriksa hasilnya terhadap daftar pola. |

## Sumber pola

1. Wikipedia, *Wikipedia:Signs of AI writing* (WikiProject AI Cleanup), dibaca penuh pada 6 Desember 2026. Teks halaman berlisensi CC BY-SA; daftar di repositori ini adalah ringkasan dengan kata-kata sendiri.
2. PubMed, artikel dengan DOI di `references/evidence.md`.
3. Consensus (pencarian makalah), makalah di `references/evidence.md`.

Pola khusus bahasa Indonesia di `compose-natural-writing/references/id-baku.md` adalah tambahan penyusun, bukan hasil dari tiga sumber di atas, dan ditandai demikian.

## Batasan yang perlu diingat

- Daftar pola menunjukkan kemungkinan, bukan bukti. Wikipedia dan banyak studi menegaskan bahwa penilai manusia dan detektor otomatis sama-sama bisa salah.
- Kata yang dianggap tanda AI berubah dari waktu ke waktu dan berbeda antarmodel. Kata "delve" misalnya menurun tajam setelah ramai dibicarakan.
- Skill ini untuk menyunting tulisan sendiri dan memeriksa naskah dengan adil. Skill ini tidak dimaksudkan untuk menuduh orang atau menipu pemeriksa.

## Pemasangan

Salin folder di dalam `skills/` ke direktori skill Claude Anda, atau unggah tiap folder sebagai skill melalui antarmuka Claude jika organisasi Anda mengizinkan.

Lisensi: MIT.
