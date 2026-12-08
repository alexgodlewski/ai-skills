---
name: study
description: Study any Instagram creator like a pro. Pulls their last 100 reels, finds the outliers (3x or more their normal views) and the flops, downloads and transcribes the winners, breaks down the hook, topic, first 3 seconds, structure and call to action, finds the pattern across creators, then writes your version in your own words with a shot list. Use when someone types /study with one or more @handles, or asks why a creator's reels go viral, what they should post, or how to recreate a reel.
---

# Study

Most people copy a viral reel and get nothing, because they copy the words. The words are not why it worked. This skill
finds the reels that did far better than the creator's normal, works out the pattern behind them (the hook shape, the
topic, what is on screen in the first 3 seconds, the beat order), and then writes the same pattern with the person's own
story, numbers and offer. Same pattern, their story.

Talk to the person in the language they write in. Use plain words. Keep them updated with one short line per step.

## 0. Set up (once)

Work in Claude Code, in a folder of the person's choice (it gets `study/` and `reels/` subfolders). The helper
`study.py` sits next to this file: `~/.claude/skills/study/study.py` (call it `$STUDY` below). Run `python3 $STUDY check`
and fix what it says is missing, asking before you install anything:

- **yt-dlp and ffmpeg.** Mac: `brew install yt-dlp ffmpeg` (Homebrew: https://brew.sh). Windows: `winget install yt-dlp.yt-dlp Gyan.FFmpeg`.
- **A transcriber** (optional but much better). Mac with an Apple chip: `pip3 install mlx-whisper`. Other computers: `pip3 install faster-whisper`.
- **One data key** in a file `study/.env` in the folder you work in. Pick one:
  - **Apify (recommended).** Make a free account at https://apify.com. Go to Settings, then API & Integrations, copy the
    Personal API token, and put `APIFY_TOKEN=the_token` in `study/.env`. It uses Apify's official Instagram Reel Scraper,
    which is paid per result (about $2.30 per 1,000 reels, so 100 reels of one creator is about $0.23). The free plan
    comes with platform credit; check https://apify.com/pricing for how much.
  - **RapidAPI.** Make a free account at https://rapidapi.com, open the API called **Instagram Looter**, click Subscribe on
    the free (Basic) plan, copy the `X-RapidAPI-Key`, and put `RAPIDAPI_KEY=the_key` in `study/.env`. One creator takes
    about 10 requests; the Pricing tab of the API shows your monthly limit.

Tell them: never paste the key in a public place, and never share the `study/.env` file.

## 1. Pick who to study

If they typed handles after `/study`, use those. If not, ask three short questions: what they sell, who buys it, and two
creators they like. Then suggest 3 to 5 creators to study and say why each fits:

- the same kind of audience (the buyers they want, not just the same topic);
- 10k to 500k followers (patterns from accounts closer to their size carry over better than a celebrity's);
- public, and posting reels every week.

## 2. Pull the reels and find the outliers

For each creator:

```
python3 $STUDY list @handle
python3 $STUDY outliers @handle
```

`list` saves their last 100 reels with views, likes, comments, length and caption. `outliers` works out the creator's
**median** views and each reel's **multiplier** (views divided by that median). A reel at 3x or more is a hit for that
creator, whatever the raw number. Show the person the table, then pick **5 hits and 2 flops** to study. Skip reels younger
than 3 days (their numbers are still moving) and say so if a hit looks like a collab, a repost or a paid ad.

## 3. Watch them

```
python3 $STUDY fetch @handle CODE1 CODE2 ...
```

For each reel this saves the video, `transcript.json` (every word with its time), `first_3_seconds.jpg` (8 frames from 0
to 3 s) and `whole_reel.jpg` (a frame every 2 seconds). **Open both pictures and read the transcript** before you write a
word about the reel. What is on screen at second 0 matters as much as what is said.

## 4. Break it down

Write `study/@handle/BREAKDOWN.md` with one block per reel:

| Part | What to write |
|---|---|
| Hook (0 to 3 s) | the exact words, and what is on screen at 0 s and at 1 s |
| Hook type | stakes for the viewer, contrast, a number, a named thing, a reaction, a question |
| Topic and promise | what it is about, and what the viewer is told they will get |
| Structure | the beats with times: hook, stakes, promise, steps or story, re-hooks, proof, payoff, call to action |
| Pace | length in seconds, words per minute (words in the transcript divided by minutes), cuts or scene changes |
| Format | talking head, skit, screen only, voice over, list, before and after; on-screen text style |
| Call to action | comment a word, follow, link; what they give for it |
| Demand | comments per 1,000 views (comments / views x 1000). High = people want the thing |
| Why it worked | one plain sentence |

For the flops, write what is missing compared with the hits (usually the hook or the first 3 seconds).

Then write `study/@handle/PATTERN.md`:

- **Hook templates** from the hits, with blanks, for example: "I [did X] for [time] and [surprising result]. Here's [the thing]."
- **Topics** that keep winning, and topics that flop.
- **The format and length** that win.
- **What to steal:** the hook shape, the beat order, the pace, the format.
- **What not to steal:** their words, their story, their numbers, their footage.

If they studied more than one creator, write `study/MARKET.md`: the patterns that show up in two or more creators are the
strongest ones. Put those first.

## 5. Write their version

Ask for the facts you need and never make any up: what they sell, who buys it, one real story, and real numbers with
where each comes from. If a line needs a fact you do not have, ask or cut the line.

Then take the 3 strongest patterns that fit them and for each write:

1. **The script.** 30 to 50 seconds (about 4 spoken words a second), one idea per sentence, plain words a 12 year old
   understands, the way they talk out loud. Keep the pattern, change everything else: their topic, their story, their
   proof. Never copy a sentence from the original.
2. **Three hooks**, checked with `hooks.md` (next to this file): stakes for the viewer, clear in 2 seconds, a number or a
   named thing, and something to see at second 0. Put the strongest first.
3. **A new reason to stay every 5 to 8 seconds:** a number, a twist, a "second..." or a question.
4. **One call to action** with one comment word that is a real word people say, and something worth more than the reel
   for it (a guide, a template, a checklist).
5. **A facts table:** every number in the script and where it comes from.

Save each to `reels/<date>_<idea>/script.md`.

## 6. Plan the shoot (recreate)

For each script, write `reels/<date>_<idea>/shotlist.md`:

| Time | What they say | What is on screen | Text on screen |
|---|---|---|---|
| 0.0 s | the hook | the idea is already visible at frame 0: a big moving thing, the result, or the hook in big text | the hook in 3 to 6 words |
| ... | each line | face, screen recording, proof, B-roll; change the picture every 2 to 3 sentences | captions of 4 to 5 words |
| end | the call to action | the thing they get | "Comment WORD" |

Add:
- **Filming:** eye level, light on the face from a window or a lamp in front, phone on a stand, say the hook with energy,
  three takes of the first 3 seconds.
- **Edit:** cut the pauses, captions in the safe area (not at the very top, not behind Instagram's buttons on the right
  and the bottom), music low under the voice.
- **Test:** post two versions with different hooks (Instagram trial reels if they have them). After 24 to 48 hours compare
  views against their own median, watch time, and shares, saves and comments per 1,000 views. Keep the winning hook shape
  and change one thing next time.

## Rules

- Study only public reels. Use the downloads to learn, not to repost: never put their footage, music or text into the
  person's reel.
- Real numbers only. Never claim the original creator's results as the person's own.
- If a reel or script uses AI video or an AI voice that looks real, tell them to turn on Instagram's AI label.
- Keep keys private. If a data call fails, say what the error means (wrong key, limit reached, private account) and what to do.
