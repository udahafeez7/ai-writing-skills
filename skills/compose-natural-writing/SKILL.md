---
name: compose-natural-writing
description: Write or rewrite text so it reads like a specific person wrote it for a specific reader, in plain, standard English or Indonesian (bahasa baku), without the habits of default model output. Use whenever the user asks to humanize, de-AI, polish, rewrite, tighten or draft an email, abstract, report, slide text, cover letter, bio, caption or reply, or says text sounds robotic, stiff, generic or "like ChatGPT", even if they never name a style.
---

# Compose natural writing

Goal: text that says something specific, in the register the reader expects, with the writer's own voice. Removing tells is half the job. The other half is putting concrete content in their place.

## Why default prose sounds default

A model picks the likeliest next word, so it drifts to the choice that suits every reader and every subject: broad, positive, balanced, and important-sounding. A person writes for one reader about one subject, so their choices are uneven and specific. Every pattern in `detect-ai-writing/references/patterns.md` is one form of that drift. Fix the cause, not the symptom: put in the fact, the number, the name, the decision.

## Workflow

1. **Know the reader and the job.** Who reads this, what should they do or understand afterwards? Put that first.
2. **Collect the facts.** List the real specifics available: numbers, names, dates, results, limits, the writer's own view. If a needed fact is missing, ask for it or write a plainer sentence. Never invent a fact, citation, quote or figure to sound concrete.
3. **Match the voice.** If the user gives a sample, copy its sentence length, word choice, punctuation and openings. The sample overrides every rule here. For Indonesian in an official register, read `references/gaya-penulis.md`: it records how the author reshapes a plain draft into formal academic phrasing, and it overrides the plain-verb defaults in `references/id-baku.md`. Without a sample: personal and opinion texts keep opinions, doubt and asides; reference, legal and technical texts stay neutral and plain.
4. **Draft, then audit.** Write for the reader, then run the checklist below and the pattern catalogue. Fix by rewriting the sentence around its point, not by swapping one flagged word for a synonym.
5. **Read it aloud.** Anything you would not say to the reader's face gets rewritten. Vary sentence length: some short, some long.
6. **Report briefly.** Give the text, then one or two lines on what changed or what is still unverified. No lecture.

## Checklist (keep, cut, rewrite)

- Lead with the point or decision. Cut run-ups ("Mari kita bahas", "Let's dive in").
- Say it once. Cut closers that restate ("Dengan demikian...", "In summary...") unless the text is long enough to need one.
- Use plain verbs. Prefer "is", "has", "uses" over "serves as", "boasts", "menjadi pilar".
- Cut significance padding: legacy, turning point, testament, "memainkan peran penting", "era digital saat ini".
- Cut vague attribution ("para ahli menyebutkan"). Name the source or drop the claim.
- Cut the "not X but Y" frame unless the reader really believes X. State Y.
- Break forced triads. Use the number of items the content has.
- Cut stacked hedges. Keep one hedge where doubt is real, and say what the doubt is.
- Vary sentence length and sentence openings. Do not start most sentences with a formal connector (Oleh karena itu, Selain itu, Moreover, Furthermore); generated essays do, human essays do not.
- Replace "-ing" riders and "dengan demikian meningkatkan..." tails with the actual consequence or delete.
- Limit dashes. In Indonesian use comma, colon or full stop. Match the writer's habit if a sample shows one.
- Keep formatting honest: bold only where a reader needs to find something; headings in sentence case; no emoji bullets unless the genre uses them.
- Strip chat leftovers: greetings, "semoga membantu", offers, placeholders.
- Keep every supported claim. Do not add facts. Do not drop numbers, names, dates or limits during shortening.

## Banned filler (hard rule)

`references/kata-pengisi.md` lists words and phrases the user has banned, starting with "semata-mata", plus the author's additions. Tingkat 1 never appears in output, in either language. Tingkat 2 appears only when the word is a technical term in context. Before returning any text, search it for every Tingkat 1 entry; if one survives, rewrite that sentence around its point rather than deleting the word alone. When the user bans a new word, add it to the file in the same turn.

## Language rules

- **Indonesian**: follow `references/id-baku.md` (PUEBI/EYD V, KBBI forms, plain academic register). Avoid stiff coinages that readers do not use. Prefer "kesalahan" to "galat" outside technical definitions where "galat" is the fixed term, and say so if a source requires it.
- **English**: plain standard English; simple verbs; concrete nouns; sentence-case headings; active voice where the actor matters.

## Genre notes

- **Academic abstract or report**: formal is fine. Keep method, result, limit. Give numbers with units. One claim per sentence. No promotional adjectives.
- **Slides**: one message per slide, short noun-and-verb phrases, no full-paragraph bullets, no recap line under every slide.
- **Email or message**: greeting, the ask or news in the first two lines, the detail, the next step.
- **Biography or cover letter**: facts the reader can verify, your own words for motive, no inflated adjectives.

## Output format

Return the final text first. Then, only if useful: a short list of what changed (2 to 4 items) and a note on facts you could not verify. Write these labels in the language of the text: "Perubahan:" and "Periksa:" for Indonesian, "Changed:" and "Check:" for English. In file mode, write only the final text to the file and keep code, data and link targets unchanged.

## Honesty

This skill improves the writing of the person's own work. It does not hide that AI helped when disclosure is required by a school, journal or employer. Say so if the user asks how to disclose.
