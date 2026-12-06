# Evidence base

Status key: VERIFIED = metadata re-fetched from PubMed on 6 Dec 2026 with DOI. USER-PDF = full text supplied by the user and read on 6 Dec 2026. LISTED = found during the literature search, cited by author and year only; check the paper before quoting numbers.

## PubMed (VERIFIED)

According to PubMed:

1. Kobak D, González-Márquez R, Horvát E-Á, Lause J. *Delving into LLM-assisted writing in biomedical publications through excess vocabulary.* Sci Adv 2025;11(27):eadt3813. DOI: https://doi.org/10.1126/sciadv.adt3813. Over 15 million PubMed abstracts (2010 to 2024): style words surged after LLMs appeared; at least 13.5% of 2024 abstracts were processed with LLMs, up to 40% in some subcorpora. Supports pattern 11 and 54.
2. Doru B, et al. *Detecting AI-generated versus human-written medical student essays: semirandomized controlled study.* JMIR Med Educ 2025;11:e62779. DOI: https://doi.org/10.2196/62779. 35 experts identified the AI text in 70% of rounds. Redundancy (OR 6.90), repetition (OR 8.05) and thread/coherence (OR 6.62) drove their decisions; content errors mattered little. Supports patterns 46 and 49.
3. Khera R, et al. *Scientific writing in the era of large language models: a computational analysis of AI- versus human-created content.* Stroke 2025;56(10):3078-3083. DOI: https://doi.org/10.1161/STROKEAHA.125.051913. Editorial-board experts flagged 83.3% of AI essays but also misclassified 31.8% of human essays; GPTZero got 100% and 95.5% but relied on a few sentences. AI text had lower perplexity (median 7.2 vs 15.0) and different readability. Supports patterns 47, 50 and the caveat on human error.
4. Berni A, Ting DSW, et al. *AI writing vocabulary in ophthalmology: faster non-native adoption, unchanged outcomes.* Am J Ophthalmol 2026;292:91-98. DOI: https://doi.org/10.1016/j.ajo.2026.08.011. 15,683 abstracts; a 41-word excess-vocabulary counter separated LLM from human abstracts at population level (AUC 0.88) but per-article discrimination was near chance (AUC 0.53). Non-native-English authors adopted the vocabulary faster. The authors state the measure should not classify individual articles. Supports pattern 54 and the core caveat of this skill: word counts rank populations, not people.
5. Popkov AA, Barrett TS. *AI vs academia: experimental study on AI text detectors' accuracy in behavioral health academic writing.* Account Res 2025;32(7):1072-1088. DOI: https://doi.org/10.1080/08989621.2024.2331757. 100 human articles from 2016 to 2018 and 200 chatbot texts: a free detector called a median 27.2% of the human academic text AI-generated; a paid detector did better but missed Claude output. Supports rule 3.
6. Erol G, et al. *Can we trust academic AI detective? Accuracy and limitations of AI-output detectors.* Acta Neurochir 2025;167(1):214. DOI: https://doi.org/10.1007/s00701-025-06622-4. 250 human and 750 ChatGPT texts; GPTZero, ZeroGPT and Corrector reached AUC 0.75 to 1.00, none fully reliable; false positives remain a risk to researchers.
7. Villa J, et al. *AI text detection in dentistry: a comparative analysis across generative models.* Res Integr Peer Rev 2026;11(1). DOI: https://doi.org/10.1186/s41073-026-00228-9. 120 full manuscripts; four of six detectors discriminated well with no false positives among 30 human texts at a 60% threshold, Turnitin moderate, DetectingAI ineffective. Full-length documents are easier than short passages; see pattern 62.

## Papers supplied by the user (USER-PDF)

8. Tsigaris P, Teixeira da Silva JA. *AI detecting AI in academic writing: why most AI detector findings are false.* Next Research 2026;7:101396. Epidemiological framing: a detector has sensitivity and specificity, but the share of flagged texts that are truly AI (the false discovery rate) depends on prevalence. With 80% sensitivity, 98% specificity and 10% prevalence, 18 of every 98 flags are wrong (FDR 18.4%); when editing lowers sensitivity, FDR rises to 61 to 78%. Supports rule 3 and the band wording of the resume dashboard.
9. Boutadjine A, Harrag F, Shaalan K. *Student or AI? Automated detection of AI-generated student essays.* Procedia Comput Sci 2026;275:984-993. Fine-tuned detectors on Arabic student essays (three datasets, average accuracy 95.5%). Relevant finding for this skill: generated essays showed higher sentence uniformity, more frequent formal connectors, consistent paragraph-level coherence markers and lower lexical diversity, and these regularities transferred across generators. Supports patterns 46, 50, 63.
10. Xiang L, Li N, Liu Y, Hu J. *AI-generated text detection: a comprehensive review of active and passive approaches.* Comput Mater Contin 2026;86(3). DOI: https://doi.org/10.32604/cmc.2025.073347. Survey: surface-feature detectors (vocabulary richness, sentence structure, n-grams, perplexity) lose power on newer models; simple paraphrasing cut DetectGPT accuracy from about 70% to below 5%; short texts degrade every detector; detectors trained on one model generalize poorly to others. Supports rules 4 and 5 and pattern 62.

Two further PDFs supplied in the same request (van Ooyen, pattern analysis in neuroscience; Sharma and Mir, deep-learning object detection) are not about text and were not used.


## Consensus (LISTED, from the search session)

Kobak et al. 2025 (excess vocabulary, same as above); Liang et al., Nat Hum Behav 2025 (LLM use in papers over time); Matsui 2025; Geng et al. 2025 (flagged words such as "delve" fell after public attention, a coevolution effect); Juzek 2024 (preference tuning favors certain words); Reinhart et al., PNAS 2025 (stylistic gap between model and human text); Pagan, PNAS 2026 (affective tone stays distinguishable); Georgiou 2026 (rapid review of 40 studies: cue families are conditional, none universal); Al-Rawas, Sci Rep 2026; Sciandra, Sci Rep 2026; Shan, EMNLP 2026 (generation versus light editing leaves different footprints); Terčon 2025 (survey of linguistic characteristics). DOIs were not re-fetched for this list.

## What the evidence says in short

- Excess-vocabulary markers are real at population scale and fall once they become well known.
- Individual texts are much harder: human experts range from near chance to about 83% depending on setting, and misjudge human writers a meaningful share of the time.
- Detectors can score well in a lab and still fail on edited, short or non-native text. Treat any score as one input.
- Redundancy, repetition, over-smooth coherence, uniform sentence length, formal connectors, generic content and low predictability are the most consistent stylistic cues.
- A score applied to one text inherits the base-rate problem: when few texts in a pile are AI-written, most flags are false even for a good detector. Report a pattern-density index, never a verdict.
- Paraphrasing or light editing removes most surface cues, so a low index is weak evidence of human authorship, and short texts are unstable in both directions.
