#!/usr/bin/env python3
"""Score a reel script and print its caption lines.

  python3 check_script.py script.txt [--captions]

The script file: one spoken line per line, the CTA last ("Comment WORD and I'll send you ..."). A HARD problem costs 15
points, a soft one 5. Done = 90 or more and no HARD lines. Tuned for English; Polish scripts get the same punctuation,
length, hook, re-hook and CTA checks (with Polish words).
"""
import argparse, math, re

HARD = [
    (r"[\u2014\u2013]", "em or en dash (nobody speaks one; use a period, a comma or 'and')"),
    (r";", "semicolon"),
    (r"(?i)\bnot just\b", '"not just X" (say the one thing)'),
    (r"(?i)\b(?:it'?s|it is|this is|that'?s|that is) not (?:about )?\w+[^.]*?, (?:it'?s|it is|this is)\b", '"it\'s not X, it\'s Y"'),
    (r"(?i)here(?:'s| is) the thing|let that sink in|read the (?:tiny|fine) print|the truth is|in today'?s|buckle up|imagine this|"
     r"it'?s worth noting|at the end of the day|whether you'?re a", "filler or stage direction"),
    (r"(?i)\b(spoiler|plot twist)\s*:|here'?s where it gets interesting|the best part\?", "fake suspense"),
    (r"(?i)\b(delve|unlock|unleash|harness|leverage|seamless|robust|cutting[- ]edge|game[- ]?changer|revolutionary|"
     r"transformative|landscape|realm|tapestry|elevate|empower|supercharge|deep dive|next level|dive in)\b", "AI word"),
    (r"(?i)\b(panic button|goldmine|secret sauce)\b", "metaphor punchline"),
    (r"(?i)\bDM me\b|\blink in (my )?bio\b", '"DM me" or "link in bio" loses which reel the lead came from: ask for a comment'),
]
NUM = (r"\d|\b(one|two|three|four|five|six|seven|eight|nine|ten|twelve|twenty|thirty|fifty|hundred|thousand|million|"
       r"billion|jeden|dwa|trzy|cztery|pięć|sześć|dziesięć|sto|tysiąc|tysięcy|milion|miliony|milionów)\b")
REHOOK = (r"(?i)" + NUM + r"|\b(but|and then|turns out|now|first|second|third|finally|which means|ale|potem|teraz|"
          r"po pierwsze|po drugie|po trzecie|na koniec|okazuje się)\b")
YOU = r"(?i)\b(you|your|you're|yours|ty|cię|ciebie|tobie|ci|twój|twoja|twoje|twoi|twoich|twoim|twojej|twojego|twoją|tobą|masz|jesteś|tracisz|możesz)\b"
CTA = r"(?i)\b(comment|skomentuj|napisz|wpisz|komentarzu)\b"
STOP = set("a an the to of and your my in on for with is at or but that this our their i w z na do o że ale to się od po "
           "dla jak czy twój twoja moje mój".split())


def sentences(t):
    return [s.strip() for s in re.split(r"(?<=[.?!])\s+|\n+", t) if s.strip()]


def keywords(text):
    return re.findall(r"\b[A-ZĄĆĘŁŃÓŚŹŻ]{3,}\b", text)


def score(text):
    hard, soft = [], []
    words = text.split()
    n = len(words)
    secs = round(n / 4)
    if not 110 <= n <= 230:
        soft.append(f"length {n} words, about {secs} s (aim 120 to 220 words, 30 to 55 s)")
    S = sentences(text)
    hook = S[0] if S else ""
    if len(hook.split()) > 22:
        soft.append(f"the first sentence is {len(hook.split())} words (aim 22 or fewer)")
    if not re.search(YOU, " ".join(S[:2])):
        soft.append("the hook does not speak to the viewer (no you / your): name what THEY lose, gain or must do")
    if not re.search(NUM, hook, re.I) and not re.search(r"\b[A-Z][a-zA-Z]+\b", hook[1:]):
        soft.append("the first sentence has no number and no named thing")
    for rx, why in HARD:
        if re.search(rx, text):
            hard.append(why)
    one_word = [s for s in S if len(s.split()) == 1]
    if len(one_word) > 1:
        hard.append(f"{len(one_word)} one word dramatic sentences: {one_word[:3]}")
    long = [s for s in S if len(s.split()) > 32]
    if long:
        soft.append(f"{len(long)} sentence(s) over 32 words, e.g. \"{long[0][:70]}...\"")
    body_q = [s for s in S[1:-1] if s.endswith("?")]
    if len(body_q) > 1:
        soft.append(f"{len(body_q)} questions in the body (only the hook should ask)")
    gap = worst = 0
    for s in S[1:-1]:
        gap = 0 if re.search(REHOOK, s) else gap + len(s.split())
        worst = max(worst, gap)
    if worst > 32:
        soft.append(f"a stretch of {worst} words (about {round(worst / 4)} s) with no re-hook (a number, 'but', 'first', a reveal)")
    end = " ".join(S[-2:])
    if not re.search(CTA, end):
        hard.append("no 'Comment WORD' CTA at the end")
    kw_end = set(keywords(end))
    if re.search(CTA, end) and not kw_end:
        hard.append("the CTA has no keyword in CAPITALS")
    if len(kw_end) > 1:
        hard.append(f"more than one keyword in the CTA: {sorted(kw_end)} (one reel, one word)")
    body_caps = set(keywords(" ".join(S[:-2]))) & kw_end
    if body_caps:
        soft.append(f"the keyword {sorted(body_caps)} also shows up before the CTA (say it once, at the end)")
    total = max(0, 100 - 15 * len(hard) - 5 * len(soft))
    return total, hard, soft, n, secs


SIZE_COST = {1: 30, 2: 12, 3: 3, 4: 0, 5: 0, 6: 5}
UNIT = set("dollars dollar percent k million thousand to a złotych zł procent tysięcy".split())


def _break_cost(raw, clean, j):
    """Cost of starting a new caption line before word j."""
    c = 0
    if re.search(r"[.?!]$", raw[j - 1]):
        c -= 4                                   # the end of a sentence: the best place to break
    elif re.search(r"[,:;]$", raw[j - 1]):
        c -= 1                                   # a pause in the voice: a good place to break
    elif j > 0:
        c += 0.5
    if clean[j - 1].lower() in STOP:
        c += 6                                   # never end a line on a, the, to, of, and, your ...
    if clean[j - 1][:1].isupper() and clean[j][:1].isupper():
        c += 4                                   # keep names together (Google Business Profile)
    if re.search(r"\d", clean[j - 1]) and clean[j].lower() in UNIT:
        c += 3                                   # keep 3,000 dollars together
    return c


def caption_lines(text):
    """4 to 5 words a line (3 when it must), exactly the spoken words, broken where the voice pauses. A short sentence
    shares a line with the next one rather than standing alone as 1 or 2 words."""
    raw = text.split()
    clean = [w.strip(",.:;!?") for w in raw]
    n = len(raw)
    if not n:
        return []
    best, back = [0.0] + [math.inf] * n, [0] * (n + 1)
    for j in range(1, n + 1):
        for i in range(max(0, j - 6), j):
            inner = sum(9 for k in range(i, j - 1) if re.search(r"[.?!]$", raw[k]))   # a sentence end inside a line
            cost = best[i] + SIZE_COST[j - i] + inner + (_break_cost(raw, clean, j) if j < n else 0)
            if cost < best[j]:
                best[j], back[j] = cost, i
    cuts, j = [], n
    while j > 0:
        cuts.append((back[j], j))
        j = back[j]
    return [" ".join(w for w in clean[a:b] if w) for a, b in reversed(cuts)]


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("file")
    p.add_argument("--captions", action="store_true", help="also print the caption lines (4 to 5 words each)")
    a = p.parse_args()
    text = open(a.file, encoding="utf-8").read()
    total, hard, soft, n, secs = score(text)
    print(f"SCORE {total}/100, {n} words, about {secs} s")
    for h in hard:
        print("  HARD  ", h)
    for s in soft:
        print("  soft  ", s)
    print("  PASS" if not hard and total >= 90 else "  REWRITE")
    if a.captions:
        print("\nCAPTIONS")
        for i, line in enumerate(caption_lines(text), 1):
            print(f"{i:3d}  {line}")
