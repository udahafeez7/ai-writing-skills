---
name: resume-ai-dashboard
description: Check one or many resumes or CVs for default-model writing patterns, show a small dashboard with a pattern-density percentage per resume, and write a ready-to-copy corrected version for each. Use whenever the user shares resumes, CVs, cover letters or a folder of candidate documents and asks which ones look AI-written, wants a percentage or ranking, a screening view, or wants the resumes fixed so they sound natural, in English or Indonesian.
---

# Resume AI-pattern dashboard

Goal: for each resume, give an honest pattern-density index, show where the patterns are, and hand back a corrected version the user can copy. The index flags passages worth editing. It does not say who wrote the text.

## What the percentage means

The score is a pattern-density index from 0 to 100: weighted hits of listed patterns per 100 words, reduced when the text carries specifics (numbers, names, dates, tools). It is not the probability that AI wrote the resume. Say this in the reply every time, in one line. Never call a person dishonest because of a score. A resume with a high index may be a human who copied template phrases, and a low index does not prove a human wrote it. Bands: below 25 low, 25 to 54 medium, 55 and above high, and "terlalu pendek" under 40 words (not scored).

The patterns come from `detect-ai-writing/references/patterns.md`, the banned filler list in `compose-natural-writing/references/kata-pengisi.md`, two structural cues (uniform sentence length, formal connectors opening most sentences) and a resume cliché list that is the skill author's hypothesis. Hiring decisions should never rest on this score alone: when few resumes in a pile are AI-written, most flags are false even for a good detector (Tsigaris and Teixeira da Silva 2026 in `detect-ai-writing/references/evidence.md`).

## Workflow

1. **Collect.** Put the resumes in one folder (txt, md, docx, pdf with `pdftotext`) or point at files. One txt or md file may hold several resumes separated by `=== name ===` lines. Files the user uploaded are originals: work on copies.
2. **Score.** Run `python scripts/score.py <folder-or-files> --out scores.json`. The script prints a ranked list and writes the full data (hits, quotes, specifics, text).
3. **Review the hits yourself.** Open `scores.json` and read the hits for each resume. A regex can misfire (a literal "robust" in a technical sense, a quoted phrase). Remove false hits or note them. Do not change scores by hand without saying so.
4. **Write the corrected version for each resume** and put it in that resume's `rewrite` field. Follow the `compose-natural-writing` checklist and these resume rules:
   - Use only facts that are in that resume. Never invent employers, dates, numbers, tools or achievements. Never use facts from another resume or an earlier turn.
   - Replace clichés with what the person did. If the resume has no fact to put there, delete the phrase. Do not leave bracket placeholders in the corrected text.
   - Put what is missing in the `gaps` list as short instructions to the owner ("Tambahkan hasil berangka untuk peran di X"). The owner fills these in, not you.
   - Never use a Tingkat 1 word from `kata-pengisi.md` ("semata-mata" and the rest) in the corrected version.
   - Keep the language of the original resume. Keep section order unless the user asks otherwise.
   - If a resume has under 40 words or no readable text, leave `rewrite` empty and say why.
5. **Render.** Run `python scripts/render_dashboard.py scores.json --out dashboard.html`. The page shows tiles (count, average, number high, number with a fix), a ranked list with a bar and percentage, the original text with patterns highlighted, the pattern list, the specifics count, a corrected version in a copy box with a "Salin perbaikan" button, and the owner's gaps.
6. **Deliver.** Publish the page as an artifact when the Artifact tool is available (private by default), otherwise send `dashboard.html` as a file. Resumes contain personal data: do not publish publicly and do not share the link unless the user asks. Mention this in one line.
7. **Reply briefly.** One sentence on the result (how many are high, medium, low), the one-line meaning of the percentage, and anything you could not check. Do not paste the resumes back into chat.

## What the index counts

Word and phrase families (significance, cluster vocabulary, copula avoidance, negative parallelism, clichéd openers, restating closers, bright-future closers, banned filler, vague attribution, unsupported "potential" claims, chat leftovers, placeholders, -ing riders, resume clichés, forced triads), plus document-shape cues that a real December 2022 ChatGPT essay exposed: the same four-word phrase repeated, paragraphs opened by stock transitions (Another, However, In conclusion), uniform sentence length, formal connectors opening most sentences, and a long text with no number, name, tool or sign of the writer's voice. Counter-evidence lowers the index: numbers, names, tools, quoted speech, parentheses, questions and stated opinion ("saya kira", "I think"). Calibration set: `evals/fixtures.txt` (two authored pattern-heavy texts, one genuine ChatGPT essay, one mixed, one human) plus a 2020 human essay scored 5 and a 2025 ChatGPT Indonesian essay scored 100 during development.

## Honest limits to state when relevant

- The regex lists are small and dated. New phrasing will score low, and common human phrases will score high.
- Short resumes give unstable scores.
- Bulleted resumes with real numbers usually score low even when a model drafted them.
- Scores across languages are not comparable with certainty because the Indonesian list is a hypothesis.
- The index saturates at 100, so two high texts cannot be ranked against each other by score; use the pattern count and families instead.
- A long reflective text with no numbers and no dialogue can collect a few shape-level points even when a person wrote it. Say so when the only hits are shape-level.

## Files

- `scripts/score.py`: scoring and data extraction (standard library only).
- `scripts/render_dashboard.py`: single-file HTML dashboard. Text is inserted with `textContent`, so resume content cannot inject markup.
- `evals/fixtures.txt`: one bundle file with five samples, each introduced by a line like `=== name ===`: two authored pattern-heavy texts, one mixed, one specific human text, and the six-paragraph metaverse essay ChatGPT produced on 5 December 2022 (published as AI output on ryanschultz.com). Expected bands: high, high, medium, low, high.
