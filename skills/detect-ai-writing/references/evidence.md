# Evidence base

Status key: VERIFIED = metadata re-fetched on 6 Dec 2026 with DOI. LISTED = found during the literature search, cited by author and year only; check the paper before quoting numbers.

## PubMed (VERIFIED)

According to PubMed:

1. Kobak D, González-Márquez R, Horvát E-Á, Lause J. *Delving into LLM-assisted writing in biomedical publications through excess vocabulary.* Sci Adv 2025;11(27):eadt3813. DOI: https://doi.org/10.1126/sciadv.adt3813. Over 15 million PubMed abstracts (2010 to 2024): style words surged after LLMs appeared; at least 13.5% of 2024 abstracts were processed with LLMs, up to 40% in some subcorpora. Supports pattern 11 and 54.
2. Doru B, et al. *Detecting AI-generated versus human-written medical student essays: semirandomized controlled study.* JMIR Med Educ 2025;11:e62779. DOI: https://doi.org/10.2196/62779. 35 experts identified the AI text in 70% of rounds. Redundancy (OR 6.90), repetition (OR 8.05) and thread/coherence (OR 6.62) drove their decisions; content errors mattered little. Supports patterns 46 and 49.
3. Khera R, et al. *Scientific writing in the era of large language models: a computational analysis of AI- versus human-created content.* Stroke 2025;56(10):3078-3083. DOI: https://doi.org/10.1161/STROKEAHA.125.051913. Editorial-board experts flagged 83.3% of AI essays but also misclassified 31.8% of human essays; GPTZero got 100% and 95.5% but relied on a few sentences. AI text had lower perplexity (median 7.2 vs 15.0) and different readability. Supports patterns 47, 50 and the caveat on human error.

## Consensus (LISTED, from the search session)

Kobak et al. 2025 (excess vocabulary, same as above); Liang et al., Nat Hum Behav 2025 (LLM use in papers over time); Matsui 2025; Geng et al. 2025 (flagged words such as "delve" fell after public attention, a coevolution effect); Juzek 2024 (preference tuning favors certain words); Reinhart et al., PNAS 2025 (stylistic gap between model and human text); Pagan, PNAS 2026 (affective tone stays distinguishable); Georgiou 2026 (rapid review of 40 studies: cue families are conditional, none universal); Al-Rawas, Sci Rep 2026; Sciandra, Sci Rep 2026; Shan, EMNLP 2026 (generation versus light editing leaves different footprints); Terčon 2025 (survey of linguistic characteristics). DOIs were not re-fetched for this list.

## What the evidence says in short

- Excess-vocabulary markers are real at population scale and fall once they become well known.
- Individual texts are much harder: human experts range from near chance to about 83% depending on setting, and misjudge human writers a meaningful share of the time.
- Detectors can score well in a lab and still fail on edited, short or non-native text. Treat any score as one input.
- Redundancy, repetition, over-smooth coherence, generic content and low predictability are the most consistent stylistic cues.
