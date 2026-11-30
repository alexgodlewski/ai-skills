# Script: the body, the CTA and the captions

## Start from Setor's version

`content_reel_script` ("Nagraj to") with the outlier's `reelId` makes the owner's own version in their content language
in about a minute: what to say with seconds, what to film in each shot, the edit and the caption. Read it back with
`content_search` (the reel's `yourVersion`). It is a first draft. Run everything below on it, then write the final.

## The parts of a reel that works

| Part | Time | Job |
|---|---|---|
| Hook | 0 to 3 s | Stakes for the viewer plus the big moving object (`hooks.md`) |
| Stakes | 3 to 8 s | Why it matters to them now |
| Promise | inside the first 8 s | What they get by the end, so they wait for it |
| Beats | the middle | One idea per beat, each with one concrete detail |
| Re-hooks | every 5 to 8 s | A number, a turn ("but"), a reveal, "first / second / third", a time jump |
| Proof | near the end | A real number, a real result, a real screen |
| Payoff and CTA | last 3 to 5 s | Close the loop from the hook, then one ask. End on the last word |

Length: 30 to 55 seconds is the default (the winners sit there), about 4 spoken words a second, so 120 to 220 words.
Length is not the lever: do not cut a good idea to hit a number.

## How the lines must sound

- **Plain words**, the way a 12 year old would follow them. Short words, sentences of 8 to 16 words, joined with
  "and", "so", "because". Say numbers the way they are spoken ("a hundred and fifty thousand"), show them as digits.
- **Cut the obvious.** For every clause ask: would the viewer assume this anyway? If yes, cut it.
- **Result before method.** Say the result first (a true one), then how it works.
- **Speak the buyer's language.** Their words for their problem (persona problems), the names they follow.
- **Authority voice.** No hedges ("maybe", "kind of", "I think"), no notes about the method ("in this video I will").
- **Teach what, not how.** No click by click steps in the reel. The steps are the free thing in the DM.
- **True claims only.** Every number, name and result is on the facts sheet below. A tool does what it really does.

The AI tells that make people swipe (never use them):
- em dashes, en dashes, semicolons; emoji in the spoken script
- "It's not X, it's Y", "not just X but Y", rule of three lists in one sentence
- "Here's the thing", "Let that sink in", "The truth is", "Buckle up", "Imagine this", "At the end of the day"
- fake suspense ("Plot twist:", "The best part?"), more than one dramatic one word sentence
- delve, unlock, unleash, harness, leverage, seamless, robust, game changer, revolutionary, transformative, landscape,
  elevate, empower, supercharge, deep dive, next level
- metaphor punchlines ("a goldmine", "the secret sauce")

Read every line out loud. If you would not say it to a friend across a table, rewrite it.

## The CTA

Shape: **"Comment [WORD] and I'll send you [the real thing]."** (In Polish: "Napisz [SŁOWO] w komentarzu, a wyślę ci
[konkretną rzecz].")
- **One keyword per reel**, a real word people say out loud. Not an acronym: a voice or a person spells "R.O.A.S."
  letter by letter. In capitals on screen and in the caption.
- **The free thing offers more than the reel:** the full steps, the template, the checklist, the prompt, a demo. The
  reel taught what; the DM gives how.
- **No example keywords** anywhere else in the script, caption or screen.
- **Never "DM me" or only "link in bio".** A DM from nowhere and a bio click lose the reel the lead came from. A comment
  with the word tells Setor which reel brought them.
- **A reel about the owner's offer** ends on the offer with the same shape: "Comment [WORD] and I'll send you [a demo /
  the price list / a free audit]."

## The free thing (what the keyword sends)

It gives the "how" the reel left out, and it is worth more than the reel: the full steps, a template, a checklist, a
prompt pack, a short video, or a demo or free audit of the owner's offer. You write its content; the owner checks it.
Where it lives, so the DM button can open it:
- a Google Doc with sharing set to "Anyone with the link can view" (the simplest),
- a public Notion page, a page on their website, or a PDF in Google Drive shared the same way,
- for an offer: their booking page or a page about the offer.

The flow needs the real link before it is created (`flows.md`). Never put a placeholder link in a live flow.

## The facts sheet

Before the final script, list every fact it uses: the line, the number or name, and where it comes from (the owner's
words, their Setor numbers, the outlier reel's link, a web page). A line without a source is cut or the owner is asked.

## The script file

One spoken line per line, the CTA last. Then check it:

```
python3 check_script.py script.txt --captions
```

It needs a score of 90 or more and no HARD lines. `--captions` prints the caption lines (4 to 5 words, exactly the voice,
never ending on a, the, to, of, and, your). Fix and run again, at most 5 rounds, and keep a short log of what changed.

## What you hand the owner (per reel)

Save it as `brief.md` in the reel's folder (or one message in the chat):

1. Hook A and hook B: spoken line, on-screen title, frame 0 object.
2. The script as a table: seconds, what they say, what is on screen, the shot (`filming.md`).
3. The caption lines.
4. The post caption: the hook line, one or two lines of value, "Comment [WORD] and I'll send you [the thing].", then 3
   to 5 hashtags. Written the way their recent captions read (`content_planning` lists them).
5. The keyword (how you checked it is free) and the free thing: its content, or the outline to finish, and its link.
6. The facts sheet.
