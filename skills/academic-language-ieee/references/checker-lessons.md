# What the IEEE manuscript checker taught, with a worked case

Case: a 23-page PRISMA systematic review for IEEE Access, language rounds on 12 December 2026. Scores are from the checker's own report, read from the results page. Subscores differ by run; Correctness is the one the edits move.

## Score table

| Run | Source | Global | Correctness | Correctness errors | Main cause of what remained |
|---|---|---|---|---|---|
| 1 | raw `.tex` | 58 | 16 | 258 flags | LaTeX markup read as text |
| 2 | text-only copy | 63 | 28 | 181 | British spelling, serial commas |
| 3 | + American spelling, closed prefixes, heading fix | 72 | 46 | 135 | list commas, numerals |
| 4 | + numerals, clause commas | 76 | 55 | 113 | remaining three-item lists |
| 5 | + 37 pairs (serial commas, articles, tense) | 82 | 65 | 87 | "neuro-fuzzy" flags |
| 6 | + 12 pairs (heading capitals, en dashes, wording) | 84 | 69 | 77 | "neuro-fuzzy" (about 60), accepted refusals |

The jump from run 1 to run 2 came from changing the input, not the text. The last two runs came from the serial comma pass done properly.

## Checker suggestions to refuse (and why)

| Suggestion | Why it is wrong here |
|---|---|
| neuro-fuzzy to neurofuzzy | The field and the paper's own title use the hyphen |
| "Consensus" to lower case | It is the name of a search engine |
| "none report" to "none reports" | The singular is correct only when "none" means "not one"; the plural reading is intended and accepted in IEEE style |
| "the one fuzzy study" | "One" is right: it is the only one |
| "reports" to "reported", "builds" to "built" | Present tense for what the literature reports |
| split a sentence at a semicolon | The semicolon joins two linked counts |
| "Phases 3 and 4 records" | Two separate counts follow |
| "in terms of title and abstract" | A fixed phrase in the method |
| any edit that changes a number | That is a content edit |

## Reading a checker score

- A score is a ratio of flags to words in the first 6,000 words, so a long front matter with few flags and a long table-free body score differently. Compare only runs of the same text-only copy.
- Accepting an automatic fix to chase the score is how correct English becomes incorrect. Stop when the remaining flags are the refused list.
- The portal's "Proofread My Paper" is a paid service. Do not click it.
- IEEE states no minimum score; a mid-80s score with a clean refusal list is a reasonable place to continue.

## Mistakes that cost a round

1. Uploading the raw `.tex`.
2. A serial-comma scan that required a second comma in the sentence, so plain three-item lists were skipped.
3. A numeral pass that built "Twenty-8" from "Twenty-eight": hyphenated number words need a lookbehind, and the value multiset check catches it.
4. A layout-only side effect: after the spelling and comma patches a section heading fell on the last line of a page; the fix is `\enlargethispage`, not text.
5. A version-string `sed` chain that made an old text contained in its new text; the fail-closed patcher refuses this, so rewrite the generator.

## Also on the portal (IEEE Publishing Portal, Research Exchange)

- Publication recommendations is a venue finder; the IEEE Access card starts the submission, and that click belongs to the author.
- The checker's "Continue to submission" creates a draft named after the uploaded file. Rename the title in the Title step and remove the text-only file from the draft; the Upload Manuscript step starts empty.
- Article type for a survey is Regular Manuscript in the checker and Article Type step; Survey appears as the Manuscript Type in Additional Information.
- Main Manuscript takes MS Word or a LaTeX archive; a PDF is added beside it as a second main document. Choose the main `.tex` after upload.
- A conflict-of-interest document is required when the manuscript discloses one. Do not tick "none".
- Each supplementary file needs a label and a description or the step stays red.
- Match Organizations: pick the parent institution, or the faculty entry if the parent is missing; the affiliation text published is the one typed in the manuscript.
