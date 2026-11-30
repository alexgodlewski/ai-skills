# setor-reels

**Turn Claude into your reel team: research, script, flow, publish, results. Built on Setor.**

Claude finds the reels that did 2x or more of their creator's normal views in your niche, from accounts your size. It
writes your version with a hook built to stop the scroll, plus two hook versions to test. It gives you the shot list and
edit notes (or, in Claude Code, makes the edit itself with HyperFrames: cut pauses, camera moves, captions, the hook, cards, music, versions A and B), builds the comment keyword to DM flow that hands every lead to your AI setter, schedules both versions as
trial reels at your best hours, and reads the numbers to pick the next reel.

It is the same system one business account used to go from a median of about 150 views a reel to top reels of 21,000 to
55,000 views. Every rule in it comes from the numbers of over 200 reels.

## What you need

- A [Setor](https://setor.ai) account with your Instagram connected (Content Research: Persona, Channels, Search).
- Claude (claude.ai, the desktop app or Claude Code) with Setor connected: add a custom connector with the address
  `https://mcp.setor.ai/mcp` and sign in with your Setor account.

## Install

**claude.ai or the desktop app chat:** download
[setor-reels-claude.zip](https://github.com/alexgodlewski/ai-skills/releases/latest/download/setor-reels-claude.zip), then
Settings → Capabilities → Skills → upload the zip.

**Claude Code (the Code tab of the desktop app):** download
[setor-reels-skill.md](https://github.com/alexgodlewski/ai-skills/releases/latest/download/setor-reels-skill.md), drag it
in and type **set this up**.

## Use it

> /setor-reels find me 3 reel ideas for this week

> Write me a reel from the best outlier in my niche, with two hooks

> Build the comment flow for my reel with the keyword PLAN and my free guide: https://...

> Why did my last reel flop? Here is the insights screenshot.

Claude talks to you in your language and writes the reels in the language of your Setor persona.

## What it never does without your yes

Publish or schedule a reel, create or publish a flow, add accounts to your Channels, change your persona, or cancel a
post. It shows you exactly what will happen first. It never edits flows you built, never puts links in DM text
(Instagram drops those DMs), never makes up a number, and never copies another creator's video or words.

## Files

| File | What it is |
|---|---|
| [`SKILL.md`](SKILL.md) | The loop and the hard rules |
| [`research.md`](research.md) | Channels, the size rule, outliers, picking the idea |
| [`hooks.md`](hooks.md) | The first 3 seconds: stakes, the visual hook, scoring variants |
| [`script.md`](script.md) | The body, the CTA, captions, the facts sheet |
| [`filming.md`](filming.md) | Shot list, framing, Instagram safe zones, the edit, sound |
| [`edit.md`](edit.md) | Making the edit with HyperFrames in Claude Code, A and B |
| [`flows.md`](flows.md) | The comment keyword to DM flow |
| [`publish.md`](publish.md) | Trial reels, A and B, the publish checklist |
| [`measure.md`](measure.md) | What to read, what a weak number means, the scoreboard |
| [`check_script.py`](check_script.py) | Scores a script and prints the caption lines |
| [`make_flow.py`](make_flow.py) | Builds the flow for Setor |
| [`reel_edit.py`](reel_edit.py) | The editor: phone take to finished reel (Node.js, ffmpeg, Python) |

## Po polsku

Claude robi z tobą rolki od researchu do wyników: znajduje w twojej niszy rolki, które zrobiły 2x i więcej niż zwykle
u ich twórcy (u kont twojej wielkości), pisze twoją wersję z hookiem, który zatrzymuje scroll, i z dwiema wersjami hooka
do testu, daje listę ujęć i notatki do montażu (a w Claude Code sam robi montaż w HyperFrames, wersje A i B), buduje flow "skomentuj słowo i dostań DM", planuje obie wersje jako
trial reels w twoich najlepszych godzinach i czyta wyniki, żeby wybrać następną rolkę. Potrzebujesz konta w Setorze z
podłączonym Instagramem i Claude z podłączonym Setorem (connector `https://mcp.setor.ai/mcp`). Pisz do niego po polsku,
a rolki napisze w języku twojej persony w Setorze. Niczego nie publikuje i niczego nie zmienia w Setorze bez twojego "tak".

Made by [Alex Godlewski](https://www.instagram.com/alexgodlewsky/), founder of [Setor](https://setor.ai). More skills:
[ai-skills](https://github.com/alexgodlewski/ai-skills).
