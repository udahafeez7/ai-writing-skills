"""Scan plain text or LaTeX prose for the IEEE-style items a language checker flags most often.
It reports candidates for a human to judge. It never edits a file.

Usage: python language_scan.py manuscript.txt [--only spelling,serial,numbers,prefix,because,dash]

Checks
  spelling  British forms that IEEE house style writes the American way
  serial    "A, B and C" lists that lack the comma before and/or (candidates; clause joins also match, so read each)
  numbers   numbers ten and above written as words (spell out below ten, use numerals from 10)
  prefix    open or hyphenated prefixes that IEEE style closes (co-author, re-run, multi-level, non-fuzzy)
  because   comma before a restrictive "because"
  dash      em dashes and en dashes outside numeric ranges
"""
import re, sys

UK = {"artefact": "artifact", "behaviour": "behavior", "catalogue": "catalog", "centre": "center", "defence": "defense",
      "grey": "gray", "honour": "honor", "judgement": "judgment", "labelled": "labeled", "licence": "license",
      "modelling": "modeling", "normalisation": "normalization", "normalised": "normalized", "optimisation": "optimization",
      "organisation": "organization", "prioritisation": "prioritization", "realised": "realized", "recognised": "recognized",
      "standardised": "standardized", "summarise": "summarize", "afterwards": "afterward", "analysed": "analyzed", "analysing": "analyzing",
      "colour": "color", "favour": "favor", "programme": "program", "whilst": "while", "amongst": "among",
      "minimise": "minimize", "maximise": "maximize", "utilise": "utilize", "generalise": "generalize", "emphasise": "emphasize"}
PREFIX = {"co-author": "coauthor", "re-run": "rerun", "re-ran": "reran", "re-read": "reread", "re-examine": "reexamine", "multi-level": "multilevel",
          "multi-stage": "multistage", "multi-factor": "multifactor", "non-fuzzy": "nonfuzzy", "non-overlap": "nonoverlap",
          "sub-model": "submodel", "sub-score": "subscore", "inter-rater": "interrater"}
NUM_WORDS = ("ten|eleven|twelve|thirteen|fourteen|fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred")
CHECKS = ["spelling", "serial", "numbers", "prefix", "because", "dash"]

def sentences(text):
    for m in re.finditer(r"[^.!?\n][^.!?]*(?:[.!?]|$)", text):
        yield m.start(), m.group(0)

def scan(text, only):
    hits = []
    def add(kind, pos, snippet, hint=""):
        line = text.count("\n", 0, pos) + 1
        hits.append((line, kind, snippet.strip().replace("\n", " ")[:110], hint))
    if "spelling" in only:
        for m in re.finditer(r"\b(" + "|".join(UK) + r")(s|d|ed|ing)?\b", text, re.I):
            add("spelling", m.start(), m.group(0), "use " + UK[m.group(1).lower()])
    if "prefix" in only:
        for m in re.finditer(r"\b(" + "|".join(PREFIX) + r")(s|ed|ing)?\b", text, re.I):
            add("prefix", m.start(), m.group(0), "use " + PREFIX[m.group(1).lower()])
    if "numbers" in only:
        for pos, s in sentences(text):
            lead = len(s) - len(s.lstrip())
            for m in re.finditer(r"(?<![\w-])(?:(?:" + NUM_WORDS + r")(?:-(?:one|two|three|four|five|six|seven|eight|nine))?)\b", s, re.I):
                if m.start() > lead:  # skip the first word of a sentence
                    add("numbers", pos + m.start(), s[max(0, m.start() - 25):m.end() + 25], "numeral from 10 up unless it starts the sentence")
    if "serial" in only:
        for pos, s in sentences(text):
            for m in re.finditer(r"\b[\w-]+, [\w-]+(?: [\w-]+){0,3} (?:and|or) [\w-]+", s):
                if "," not in m.group(0).split(" and ")[0].split(" or ")[0][m.group(0).find(",") + 1:]:
                    add("serial", pos + m.start(), m.group(0), "comma before and/or if this is a list of three or more")
    if "because" in only:
        for m in re.finditer(r", because\b", text):
            add("because", m.start(), text[max(0, m.start() - 40):m.end() + 20], "drop the comma if the clause is restrictive")
    if "dash" in only:
        for m in re.finditer(r"—|(?<!\d)–(?!\d)|(?<=\w) -- (?=\w)", text):
            add("dash", m.start(), text[max(0, m.start() - 30):m.end() + 30], "comma, colon, parentheses or a new sentence")
    return sorted(hits)

if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    only = CHECKS
    if "--only" in sys.argv:
        only = sys.argv[sys.argv.index("--only") + 1].split(",")
        args = [a for a in args if a != sys.argv[sys.argv.index("--only") + 1]]
    if not args:
        raise SystemExit(__doc__)
    text = open(args[0], encoding="utf-8").read()
    hits = scan(text, only)
    for line, kind, snip, hint in hits:
        print("%5d  %-8s %s  [%s]" % (line, kind, snip, hint))
    counts = {k: sum(1 for h in hits if h[1] == k) for k in only}
    print("\ncandidates:", counts, "| total", len(hits))
