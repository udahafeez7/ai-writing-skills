---
name: academic-language-ieee
description: Edit and check academic manuscript language to IEEE journal standards (American spelling, serial comma, numerals, closed prefixes, clause commas) and pass the IEEE Publishing Portal manuscript checker without distorting the science. Use whenever the user prepares or revises a paper for IEEE Access or another IEEE journal, shares a language-check report or score (Enago, Grammarly, LanguageTool), asks to polish academic English, fix British versus American spelling, punctuation, numbers or article use in a manuscript, or wants a lessons-learned record of a language-editing round, even if they never say "IEEE".
---

# Academic language for IEEE manuscripts

Goal: a manuscript whose language raises no avoidable flags, with every number, citation and cross-reference unchanged. This skill records what moved an IEEE checker score from 58 to 84 on a 23-page systematic review in five rounds, and which checker suggestions to refuse.

## Rules that hold in every round

1. **Language edits never change content.** The sets of `\cite`, `\ref`, `\label` and the multiset of all numbers must be identical before and after, except for items deliberately changed. If a number changes, that is a content edit, not a language edit.
2. **Every file change goes through a fail-closed patch** (`scripts/fc_patch.py`): each old text must occur exactly once, the patch is idempotent, a backup `<file>.pre-<tag>.bak` is made once, CRLF is kept, and a wrong old text aborts without writing. Run `scripts/test_fc_patch.py`, then run the same five tests on each real patch: apply, repeat (same hash), reverse order, CRLF, one changed old text aborts.
3. **Never edit what you cannot show.** Rebuild the PDF after each patch, compare the page of every heading, table caption and figure with the previous version, and diff the text of a clean-folder build against the working build.
4. **Accept a suggestion only if it is correct in IEEE style.** A checker's score is a means. A wrong "fix" that lowers precision is worse than a flag left standing.
5. **Name any AI system used.** IEEE asks authors to identify the AI system and the sections it touched in the Acknowledgment. Do not describe AI-assisted work as independent.
6. **Humanized prose.** No em dashes, no forced triads, no "not X but Y" staging, no closing one-liners. See `compose-natural-writing`.

## Workflow

1. **Get a checker-readable copy.** IEEE's manuscript checker reads LaTeX markup as text, so a raw `.tex` scored 58 with 253 Correctness errors. Build a text-only DOCX: drop tables, figures, bibliography, appendices and biographies; turn `\cite` into numbers from the `.bbl` order, `\ref` into numbers from the `.aux`, and inline math into plain text. The checker scores only the first 6,000 words and accepts DOC, DOCX and TEX, not PDF. This copy is for the checker only and is never submitted.
2. **Run the checker and keep the report.** Record Global score, Correctness score, error count and the main source of the remaining flags.
3. **Scan before you patch.** `python scripts/language_scan.py prose.txt` lists spelling, serial-comma, numeral, prefix, "because" comma and dash candidates. It reports candidates only; read each one.
4. **Patch in the order below.** Each round is one patch file with literal old and new strings.
5. **Rebuild, compare, re-run the checker.** Record the new score and the rejected suggestions with reasons. Stop when the remaining flags are dominated by rejected items. The sample paper stopped at 84, with about 60 of the 77 remaining flags on the field term "neuro-fuzzy".
6. **Independent second opinion.** Run LanguageTool locally (`pip install language-tool-python`, needs Java) on the text-only copy. On the final text it left about 172 matches, nearly all dictionary hits for technical terms, none needing a change.

## Order of fixes that raised the score

Details and examples are in `references/ieee-style-rules.md`.

1. American spelling (-ization, -ized, labeled, judgment, artifact, catalog, defense, center, afterward).
2. Serial comma on every list of three or more, including table cells and appendix headings. Scan plain text with the pattern `, X and|or Y` and do not require a second comma in the sentence; that condition missed plain three-item lists and cost one round.
3. No comma before restrictive "because", except after a negated main clause.
4. Closed prefixes: coauthor, rerun, reread, reexamine, multilevel, multistage, multifactor, nonfuzzy, nonoverlap, submodel, subscore, interrater (but keep the name of a quoted design as written).
5. Numerals from 10 up (not at the start of a sentence); when a series or an "X of the Y" pair mixes the two, all members become numerals. Check the value multiset after mapping words to numbers.
6. Comma between two independent clauses joined by and or but, reviewed one by one, including clauses followed by `\hyperref` or `Section~`.
7. Comma after an introductory phrase; capital letter after the colon in a subsection heading; an en dash (`--`) in numeric ranges and confidence intervals without "from".
8. "As follows:" before an in-line list.

## Refuse these checker suggestions

See `references/checker-lessons.md` for the full table. The short version: field terms written as in the literature (neuro-fuzzy, not neurofuzzy), the name of a search engine (Consensus, capitalized), "none report" with a singular reading of "none", "the one fuzzy study", present tense for what a study reports, splitting a sentence at a semicolon, "Phases 3 and 4" where two separate counts follow, and any change that would alter a count or citation.

## Layout guard

After every patch, check that no section heading falls on the last line of a page. If one does, add `\enlargethispage{-2\baselineskip}` before the `\section`, not text. If an appendix moves page, update every page number that cites it (for example a PRISMA checklist) and rebuild the cover letter and checklist with the new version string.

## Do not

- Click or buy paid proofreading in the portal, and do not apply automatic fixes to the manuscript.
- Upload the text-only copy as the submission.
- Rewrite a number, a citation key or a label to satisfy a flag.
- Report a score you did not read from the report.

## Record each round

Write a table with: run, source version, Global score, Correctness score, error count, main remaining cause; then what was applied, what was rejected and why, and the source hash. The sample paper's record is in `references/checker-lessons.md`.
