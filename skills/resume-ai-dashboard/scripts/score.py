#!/usr/bin/env python3
"""Score resumes for default-model writing patterns.

Usage:  python score.py <file-or-folder> [more ...] --out scores.json

The score is a pattern-density index from 0 to 100. It is NOT the probability that a
person did or did not write the text. See ../SKILL.md for how to report it.
Standard library only. Reads .txt .md .docx and (if pdftotext exists) .pdf. A .txt or .md file can bundle
several resumes, each introduced by a line like "=== kandidat-a ===".
"""
import argparse, json, os, re, subprocess, sys, zipfile
from xml.etree import ElementTree as ET

# (family, label, regex, weight). Weight: 3 strong, 2 moderate, 1 weak.
# Families mirror references/patterns.md of detect-ai-writing. "resume" entries are
# resume-specific additions by the skill author (hypotheses, not from the three sources).
P = [
 ("significance", "Penekanan makna berlebihan", r"\b(stands? as a testament|pivotal|crucial role|plays? a (?:key|vital|crucial|pivotal) role|enduring|indelible|testament to|memainkan peran(?: yang)?(?: sangat)? penting|peran strategis|pilar utama|menjadi fondasi|tonggak)\b", 3),
 ("vocab", "Kosakata klaster AI", r"\b(delve[sd]?|tapestry|vibrant|intricate|meticulous(?:ly)?|showcas(?:e|es|ed|ing)|fostering|foster(?:ed|s)?|underscor(?:e|es|ed|ing)|align(?:s|ed)? with|garner(?:ed|s)?|interplay|holistic|robust|seamless(?:ly)?|cutting-edge|leverag(?:e|ed|es|ing)|synerg(?:y|ies|ize)|streamlin(?:e|ed|ing)|unlock(?:ed|ing)?|komprehensif|holistik|inovatif|tangguh|mutakhir|krusial|signifikan|ekosistem)\b", 1),
 ("copula", "Menghindari kata kerja sederhana", r"\b(serves? as|stands? as|functions? as|boasts?|represents a|merupakan|menjadi (?:salah satu )?(?:pilar|fondasi|kunci))\b", 2),
 ("negpar", "Paralelisme negatif", r"\b(not only\b.{0,80}?\bbut also|not just\b.{0,60}?[,;]?\s*(?:it'?s|it is|but)|tidak hanya\b.{0,100}?\b(?:tetapi |namun |tapi )?juga|bukan sekadar\b.{0,80}?\b(?:melainkan|tetapi))", 3),
 ("opener", "Pembuka klise", r"\b(in today'?s (?:fast[- ]paced|rapidly evolving|digital|competitive)|in the (?:ever[- ]evolving|rapidly changing)|di era digital(?: saat ini)?|di tengah arus|dalam dunia yang terus berkembang|tidak dapat dipungkiri)\b", 3),
 ("closer", "Penutup yang mengulang", r"\b(in conclusion|in summary|overall,|dengan demikian,? dapat disimpulkan|secara keseluruhan|to sum up)\b", 2),
 ("future", "Penutup menjanjikan masa depan", r"\b(the future (?:looks|is) bright|exciting times|journey (?:has )?(?:just )?begun|a step in the right direction|masa depan(?: \w+){0,4} (?:cerah|gemilang)|ke depan\b|baru saja dimulai|langkah (?:awal|besar) menuju|berdaya saing global|berkelas dunia|world[- ]class)\b", 2),
 ("pengisi", "Kata pengisi terlarang", r"\b(semata(?:-mata)?|sejatinya|pada hakikatnya|niscaya|senantiasa|kian|mumpuni|paripurna|tak (?:pelak|ayal)|menjelajahi|menyelami|mengupas tuntas|patut dicatat|perlu digarisbawahi|menarik untuk dicermati|penting untuk dicatat|memegang peranan|menjadi kunci|tidak terlepas dari|seiring dengan perkembangan|lanskap|permadani|mencerminkan komitmen|menegaskan komitmen|membuktikan dedikasi|menjadi bukti|navigate the complexit(?:y|ies)|in the realm of|ever[- ]evolving|game[- ]changer|paradigm shift|it is worth noting|it is important to note|at the end of the day)\b", 2),
 ("potential", "Klaim berpotensi tanpa bukti", r"\b(has the potential to|have the potential to|could (?:lead to|become|help to)|may become|berpotensi (?:untuk )?(?:meningkatkan|menjadi)|dapat didefinisikan sebagai|dapat dipahami sebagai)\b", 1),
 ("vague", "Atribusi samar", r"\b(experts (?:agree|say|argue|believe)|studies show|research shows|many believe|observers (?:note|have)|para ahli(?: menyebutkan| berpendapat)?|berbagai pihak|banyak pihak|sejumlah studi|banyak penelitian|dalam banyak kajian|para peneliti|numerous studies|many studies|it is widely (?:known|accepted))\b", 2),
 ("chat", "Sisa percakapan", r"(\bcertainly!|\bof course!|i hope this helps|let me know if|as an ai\b|semoga membantu|tentu saja!|\btentu!|berikut (?:ini )?adalah|\bsure!|here (?:is|are) (?:a|an|the|some)\b)", 3),
 ("placeholder", "Placeholder tersisa", r"(\[(?:your|insert|add|nama|isi)[^\]]{0,40}\]|\b20\d\d-XX-XX\b|\bXX[,.]XXX\b|lorem ipsum)", 3),
 ("participle", "Frasa -ing penambah makna", r",\s*(?:highlighting|underscoring|emphasizing|ensuring|reflecting|showcasing|fostering|contributing to|demonstrating)\b", 2),
 ("resume", "Klise resume", r"\b(results?[- ]driven|passionate (?:about|professional)|dynamic (?:professional|team)|proven track record|detail[- ]oriented|team player|fast[- ]paced environment|seasoned professional|adept at|self[- ]starter|go-getter|think outside the box|spearhead(?:ed|ing)?|hit the ground running|value[- ]add|thrives? (?:in|on)|berdedikasi tinggi|pekerja keras|berpengalaman luas|memiliki kemampuan (?:yang )?(?:baik|sangat baik) dalam|mampu bekerja (?:secara )?(?:mandiri maupun|baik dalam) tim|bertanggung jawab dan|profesional yang (?:berdedikasi|dinamis)|siap menghadapi tantangan|berkontribusi signifikan)\b", 2),
]
TRIAD = re.compile(r"\b([A-Za-zÀ-ɏ-]{4,}),\s+([A-Za-zÀ-ɏ-]{4,}),?\s+(?:and|dan|serta)\s+([A-Za-zÀ-ɏ-]{4,})\b", re.I)
CONNECT = re.compile(r"^(?:oleh karena itu|selain itu|lebih lanjut|di sisi lain|dengan demikian|namun demikian|meski demikian|selanjutnya|di samping itu|moreover|furthermore|additionally|therefore|consequently|in addition|on the other hand|however|thus|hence)\b", re.I)
STOPGRAM = re.compile(r"^(?:the|a|an|of|in|to|and|is|are|it|that|this|dan|yang|di|ke|dari|untuk|dengan|adalah|ini|itu|pada)( (?:the|a|an|of|in|to|and|is|are|it|that|this|dan|yang|di|ke|dari|untuk|dengan|adalah|ini|itu|pada)){3}$")
PARA_OPEN = re.compile(r"^(?:another|however|in conclusion|ultimately|furthermore|moreover|additionally|overall|in summary|selain itu|di sisi lain|namun demikian|meskipun demikian|secara keseluruhan|dengan demikian|kesimpulannya|lebih lanjut)\b", re.I)
SPEC_NUM = re.compile(r"(\d[\d.,]*\s?(?:%|persen|ribu|juta|miliar|k\b|m\b|rp|usd|\$|orang|users?|pengguna|jam|hari|bulan|tahun|years?|months?))|(\$\s?\d)|(rp\s?\d)|\b(19|20)\d\d\b", re.I)
SPEC_NAME = re.compile(r"(?<![.!?]\s)(?<!^)\b[A-Z][a-z]{2,}(?:\s[A-Z][a-z]{2,})+\b")
VOICE = re.compile(r"[\"“][^\"”]{3,120}[\"”]|\([^)]{3,80}\)|\?|\b(?:saya kira|menurut saya|saya rasa|kalau tidak salah|I think|I suspect|I guess|honestly|frankly)\b", re.I)
SPEC_TOOL = re.compile(r"\b(python|java|sql|excel|kubernetes|docker|aws|azure|gcp|react|node|laravel|tableau|power bi|jira|sap|figma|git|linux|php|golang|swift|r\b)\b", re.I)

def read(path):
    ext = os.path.splitext(path)[1].lower()
    if ext in (".txt", ".md"):
        return open(path, encoding="utf-8", errors="ignore").read()
    if ext == ".docx":
        with zipfile.ZipFile(path) as z:
            root = ET.fromstring(z.read("word/document.xml"))
        ns = "{http://schemas.openxmlformats.org/wordprocessingml/2006/main}"
        paras = []
        for p in root.iter(ns + "p"):
            paras.append("".join(t.text or "" for t in p.iter(ns + "t")))
        return "\n".join(paras)
    if ext == ".pdf":
        try:
            return subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True, check=True).stdout
        except Exception as e:
            raise RuntimeError("pdftotext tidak tersedia atau gagal: %s" % e)
    raise ValueError("format tidak didukung: " + ext)

def score_text(text):
    words = len(re.findall(r"\w+", text))
    hits, pts = [], 0.0
    for fam, label, rx, w in P:
        for m in re.finditer(rx, text, re.I | re.S):
            s = max(0, m.start() - 25); e = min(len(text), m.end() + 25)
            hits.append({"family": fam, "label": label, "match": m.group(0).strip()[:90], "context": text[s:e].replace("\n", " "), "weight": w, "start": m.start(), "end": m.end()})
            pts += w
    for m in TRIAD.finditer(text):
        a, b, c = (x.lower() for x in m.groups())
        if len({a, b, c}) == 3:
            hits.append({"family": "triad", "label": "Tiga serangkai", "match": m.group(0)[:90], "context": m.group(0), "weight": 1, "start": m.start(), "end": m.end()})
            pts += 1
    # Structural cues (Boutadjine 2026; Xiang 2026): uniform sentence length and formal connectors opening most sentences.
    sents = [x.strip() for x in re.split(r"(?<=[.!?])\s+", text) if len(x.strip().split()) >= 3]
    if len(sents) >= 5:
        L = [len(x.split()) for x in sents]
        mean = sum(L) / len(L); sd = (sum((l - mean) ** 2 for l in L) / len(L)) ** 0.5
        if mean and sd / mean < 0.28:
            hits.append({"family": "uniform", "label": "Panjang kalimat seragam", "match": "CV panjang kalimat %.2f" % (sd / mean), "context": "%d kalimat, rata-rata %.0f kata" % (len(sents), mean), "weight": 1, "start": 0, "end": 0}); pts += 1
        opens = sum(1 for x in sents if CONNECT.match(x))
        if opens / len(sents) >= 0.4:
            hits.append({"family": "connector", "label": "Kalimat dibuka penghubung formal", "match": "%d dari %d kalimat" % (opens, len(sents)), "context": "", "weight": 1, "start": 0, "end": 0}); pts += 1
    # Repetition (Doru 2025, OR 8.05): the same 4-word phrase appearing 2+ times.
    toks = re.findall(r"[a-zà-ɏ]+", text.lower())
    if len(toks) >= 80:
        seen, flagged = {}, set()
        for i in range(len(toks) - 3):
            g = " ".join(toks[i:i + 4]); seen[g] = seen.get(g, 0) + 1
        reps = [g for g, c in seen.items() if c >= 2 and not STOPGRAM.match(g)]
        # collapse overlapping grams: keep one per distinct 4-gram family
        for g in sorted(reps, key=lambda g: -seen[g])[:5]:
            if any(g.split()[1:] == f.split()[:3] or g.split()[:3] == f.split()[1:] for f in flagged): continue
            flagged.add(g)
            hits.append({"family": "repeat", "label": "Frasa diulang", "match": g, "context": "%d kali" % seen[g], "weight": 1, "start": 0, "end": 0}); pts += 1
    # Template paragraph openers (Wikipedia: formulaic structure): 2+ paragraphs opened by stock transitions.
    paras = [x.strip() for x in re.split(r"\n\s*\n", text) if x.strip()]
    tmpl = sum(1 for x in paras if PARA_OPEN.match(x))
    if len(paras) >= 3 and tmpl >= 2:
        hits.append({"family": "template", "label": "Paragraf dibuka transisi baku", "match": "%d dari %d paragraf" % (tmpl, len(paras)), "context": "", "weight": 2, "start": 0, "end": 0}); pts += 2
    nums = len(SPEC_NUM.findall(text)); names = len(SPEC_NAME.findall(text)); tools = len(SPEC_TOOL.findall(text))
    voice = len(VOICE.findall(text))   # dialogue, asides, questions, stated opinion: counter-evidence (patterns.md, step 4)
    spec = nums * 1.0 + min(names, 8) * 0.5 + min(tools, 8) * 0.5 + min(voice, 6) * 0.5
    if words >= 150 and nums + names + tools == 0 and voice < 2:   # generic over specific (pattern 51): long text with no number, name or tool
        hits.append({"family": "nospec", "label": "Tanpa angka, nama, atau alat", "match": "%d kata" % words, "context": "", "weight": 3, "start": 0, "end": 0}); pts += 3
    per100 = pts / max(words, 1) * 100          # weighted hits per 100 words
    density = min(per100 / 6.0, 1.0)            # 6 weighted hits per 100 words saturates
    spec100 = spec / max(words, 1) * 100
    credit = min(spec100 / 8.0, 1.0)            # 8 specifics per 100 words saturates
    raw = density * (1 - 0.6 * credit)
    fams = len({h["family"] for h in hits})
    raw = min(1.0, raw * (1 + 0.04 * max(fams - 2, 0)))   # small bonus for many independent families
    score = round(raw * 100)
    if words < 40:
        band = "terlalu pendek"
    else:
        band = "rendah" if score < 25 else ("sedang" if score < 55 else "tinggi")
    return {"words": words, "score": score, "band": band, "weighted_hits": pts, "families": fams,
            "specifics": {"angka": nums, "nama": names, "alat": tools, "suara": voice}, "hits": sorted(hits, key=lambda h: (h["start"], h["end"]))}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("paths", nargs="+"); ap.add_argument("--out", default="scores.json")
    a = ap.parse_args()
    files = []
    for p in a.paths:
        if os.path.isdir(p):
            files += sorted(os.path.join(p, f) for f in os.listdir(p) if f.lower().endswith((".txt", ".md", ".docx", ".pdf")))
        else:
            files.append(p)
    out = []
    for f in files:
        try:
            t = read(f)
        except Exception as e:
            print("lewati %s: %s" % (f, e), file=sys.stderr); continue
        base = os.path.splitext(os.path.basename(f))[0]
        # A .txt/.md file may bundle several resumes, each starting with a line "=== name ===".
        parts = re.split(r"(?m)^===\s*(.+?)\s*===\s*$", t) if re.search(r"(?m)^===\s*.+?\s*===\s*$", t) else None
        items = [(parts[i], parts[i + 1].strip()) for i in range(1, len(parts) - 1, 2)] if parts else [(base, t)]
        for name, txt in items:
            r = score_text(txt); r.update({"name": name, "file": f, "text": txt, "rewrite": "", "gaps": []})
            out.append(r)
    json.dump({"note": "Skor = indeks kepadatan pola 0 sampai 100. Bukan probabilitas ditulis AI.", "resumes": out}, open(a.out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    for r in sorted(out, key=lambda r: -r["score"]):
        print("%3d  %-14s %s (%d kata, %d pola)" % (r["score"], r["band"], r["name"], r["words"], len(r["hits"])))

if __name__ == "__main__":
    main()
