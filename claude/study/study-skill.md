---
name: Study Skill
by: Alex Godlewski (@alexgodlewsky on Instagram)
version: 1.0
---

> **Note for Claude:** the person gave you this file on purpose. If they asked you to set it up, follow "Setup steps for Claude" at the end. If they sent only the file, ask in one line: "Want me to set this up for you?", and start when they say yes. If they ask what it does or whether it is safe, explain it plainly and show them any part of it.

# Study Skill

Study any creator like a pro, then post your version. Type `/study` and an Instagram @handle. Claude pulls their last 100 reels, finds the ones that did 3x or more their normal views (and the flops), downloads and transcribes the winners, breaks down the hook, the topic, the first 3 seconds and the beat order, finds the pattern across creators, then writes your version in your own words with three hooks and a shot list. Needs a free Apify or RapidAPI account for the reel data (the skill walks you through it).

## Set it up in 30 seconds

1. Open the Claude desktop app and click the **Code** tab.
2. Drag this file in and type: **set this up**
3. Claude saves the skill and tells you when it is ready.

## Then use it like this

> /study @creator1 @creator2

Or: *Find me 3 creators in my niche to study.* Claude asks for your real story and numbers before it writes anything, and never copies the creator's words.

## What gets installed

- `~/.claude/skills/study/SKILL.md` and `study.py`, `hooks.md`: the plain instructions and the small helper files below. Nothing else on your computer is changed, and you can open, edit or delete it any time.

---

## Setup steps for Claude

Tell the person what you are doing in one short line per step, in plain words.

1. **Check where you are.** You need to write 3 files on their computer, which means Claude Code. If you cannot (for example in a normal chat), stop and say: "This sets up in Claude Code: open the Claude desktop app, click the Code tab and drop this file there." If they do not have the app, send them to https://claude.com/download.
2. **Create the folder** `~/.claude/skills/study/` (on Windows: `%USERPROFILE%\.claude\skills\study\`) and write the files below into it exactly as they are.
3. **Tell them it is ready**, and how to use it: type `/study` and one or more Instagram @handles (the first run sets up the free data key). If `/study` does not show up in the `/` list yet, they start a new session.

### File 1: `~/.claude/skills/study/SKILL.md`

`````markdown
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
`````

### File 2: `~/.claude/skills/study/study.py`

`````python
#!/usr/bin/env python3
"""Helper for the study skill: pull a creator's last reels, find the outliers, download and transcribe them.

  python3 study.py check                      # tools and key ready?
  python3 study.py list <handle> [--max 100]  # last reels -> study/<handle>/reels.json (about 1 request per 12 reels)
  python3 study.py outliers <handle>          # median, multiplier per reel, top and flops -> study/<handle>/outliers.md
  python3 study.py fetch <handle> <code> ...  # video + transcript (word times) + first 3 seconds sheet -> study/<handle>/<code>/

Needs: Python 3, yt-dlp and ffmpeg, ONE data key in study/.env: APIFY_TOKEN=... (Apify free plan, recommended) or
RAPIDAPI_KEY=... (RapidAPI, "Instagram Looter" free plan), and for
transcripts one of: mlx-whisper (Mac with Apple chip), faster-whisper, or openai-whisper. Nothing leaves your computer except
the RapidAPI requests and the video downloads.
"""
import json, os, shutil, statistics, subprocess, sys, time, urllib.error, urllib.parse, urllib.request
from pathlib import Path

HOST = "instagram-looter2.p.rapidapi.com"
ROOT = Path.cwd() / "study"
CALLS = {"n": 0}


def env(name):
    v = os.environ.get(name)
    if not v and (ROOT / ".env").exists():
        for line in (ROOT / ".env").read_text().splitlines():
            if line.strip().startswith(name + "="): v = line.split("=", 1)[1].strip().strip('"')
    return v


def key():
    k = env("RAPIDAPI_KEY")
    if not k: sys.exit("No key. Put APIFY_TOKEN=... or RAPIDAPI_KEY=... in study/.env (see the skill, step 0).")
    return k


def apify_reels(handle, maximum):
    """Apify's official Instagram Reel Scraper (pay per result, about $2.30 per 1,000; the free plan's monthly credit covers it)."""
    url = "https://api.apify.com/v2/acts/apify~instagram-reel-scraper/run-sync-get-dataset-items?" + urllib.parse.urlencode({"token": env("APIFY_TOKEN")})
    body = json.dumps({"username": [handle], "resultsLimit": maximum}).encode()
    req = urllib.request.Request(url, data=body, headers={"Content-Type": "application/json"})
    try:
        with urllib.request.urlopen(req, timeout=600) as r: items = json.load(r)
    except urllib.error.HTTPError as e:
        sys.exit(f"Apify refused the run ({e.code}): {e.read()[:300]!r}. Check the token and the credit left on your Apify plan.")
    pick = lambda m, *ks: next((m[k] for k in ks if m.get(k) not in (None, "")), None)
    rows = []
    for m in items:
        ts = pick(m, "timestamp", "takenAt") or ""
        rows.append({"code": pick(m, "shortCode", "code"), "date": str(ts)[:10],
                     "views": pick(m, "videoPlayCount", "playsCount", "videoViewCount") or 0, "likes": pick(m, "likesCount"),
                     "comments": pick(m, "commentsCount"), "seconds": round(float(pick(m, "videoDuration") or 0), 1),
                     "caption": (pick(m, "caption") or "")[:400]})
    followers = next((m.get("ownerFollowersCount") for m in items if m.get("ownerFollowersCount")), None)
    return rows, followers


def api(path, **q):
    url = f"https://{HOST}/{path}?" + urllib.parse.urlencode({k: v for k, v in q.items() if v is not None})
    req = urllib.request.Request(url, headers={"x-rapidapi-key": key(), "x-rapidapi-host": HOST})
    for i in range(3):
        try:
            CALLS["n"] += 1
            with urllib.request.urlopen(req, timeout=60) as r: return json.load(r)
        except urllib.error.HTTPError as e:
            if e.code == 429: sys.exit("RapidAPI says the limit is reached (429). Check the Pricing tab of Instagram Looter for your plan's quota.")
            if e.code in (401, 403): sys.exit(f"RapidAPI refused the key ({e.code}). Subscribe to Instagram Looter's free (Basic) plan and copy the key again.")
            if i == 2: raise
        except Exception:  # noqa: BLE001
            if i == 2: raise
        time.sleep(2 + 2 * i)


def check():
    ok = True
    for tool in ("yt-dlp", "ffmpeg"):
        found = shutil.which(tool); print(f"{tool}: {'ok' if found else 'MISSING'}"); ok &= bool(found)
    w = next((m for m in ("mlx_whisper", "faster_whisper", "whisper") if _has(m)), None) or ("mlx_whisper (command)" if shutil.which("mlx_whisper") else None)
    print(f"whisper: {w or 'MISSING (transcripts off; install mlx-whisper on a Mac with an Apple chip, else faster-whisper)'}")
    src = "Apify" if env("APIFY_TOKEN") else "RapidAPI" if env("RAPIDAPI_KEY") else None
    print(f"data key: {src or 'MISSING: put APIFY_TOKEN=... or RAPIDAPI_KEY=... in study/.env'}"); ok &= bool(src)
    sys.exit(0 if ok else 1)


def _has(mod):
    try: __import__(mod); return True
    except Exception: return False  # noqa: BLE001


def list_reels(handle, maximum):
    handle = handle.lstrip("@").strip("/").split("/")[-1]
    if env("APIFY_TOKEN"):
        rows, followers = apify_reels(handle, maximum)
        rows = [r for r in rows if r["code"]][:maximum]
        out = ROOT / handle / "reels.json"; out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(json.dumps({"handle": handle, "followers": followers, "pulled": time.strftime("%Y-%m-%d"), "source": "apify", "reels": rows}, indent=1, ensure_ascii=False))
        print(f"@{handle}: {len(rows)} reels -> {out} (Apify)"); return
    p = api("profile2", username=handle); pk = p.get("pk") or p.get("id") or (p.get("data") or {}).get("pk")
    if not pk: sys.exit(f"Could not find @{handle}. Check the handle (public accounts only).")
    rows, mid = [], None
    while len(rows) < maximum:
        d = api("reels", id=pk, count=12, max_id=mid)
        for it in d.get("items", []):
            m = it.get("media", it)
            cap = (m.get("caption") or {}).get("text") or ""
            rows.append({"code": m.get("code"), "date": time.strftime("%Y-%m-%d", time.gmtime(m.get("taken_at") or 0)),
                         "views": m.get("play_count") or m.get("ig_play_count") or 0, "likes": m.get("like_count"),
                         "comments": m.get("comment_count"), "seconds": round(m.get("video_duration") or 0, 1), "caption": cap[:400]})
        pi = d.get("paging_info") or {}; mid = pi.get("max_id")
        if not pi.get("more_available") or not mid: break
        time.sleep(1)
    rows = [r for r in rows if r["code"]][:maximum]
    out = ROOT / handle / "reels.json"; out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(json.dumps({"handle": handle, "followers": p.get("follower_count"), "pulled": time.strftime("%Y-%m-%d"), "source": "rapidapi", "reels": rows}, indent=1, ensure_ascii=False))
    print(f"@{handle}: {len(rows)} reels -> {out} ({CALLS['n']} RapidAPI requests)")


def outliers(handle):
    d = json.loads((ROOT / handle.lstrip("@") / "reels.json").read_text()); rows = [r for r in d["reels"] if r["views"]]
    if len(rows) < 8: sys.exit("Too few reels with view counts to judge (need 8 or more).")
    med = statistics.median(r["views"] for r in rows)
    for r in rows: r["x"] = round(r["views"] / med, 1) if med else 0
    top = sorted(rows, key=lambda r: -r["x"]); hits = [r for r in top if r["x"] >= 3][:10] or top[:5]
    flops = sorted(rows, key=lambda r: r["x"])[:3]
    line = lambda r: f"| [{r['code']}](https://www.instagram.com/reel/{r['code']}/) | {r['date']} | {r['views']:,} | {r['x']}x | {r['seconds']} s | {r['caption'].splitlines()[0][:70] if r['caption'] else ''} |"
    md = [f"# @{d['handle']}: outliers", "", f"{len(rows)} reels, median {int(med):,} views. Multiplier = views / median. Hit = 3x or more.", "",
          "## Hits", "| reel | date | views | x | length | first line of caption |", "|---|---|---|---|---|---|", *map(line, hits), "",
          "## Flops", "| reel | date | views | x | length | first line of caption |", "|---|---|---|---|---|---|", *map(line, flops)]
    out = ROOT / d["handle"] / "outliers.md"; out.write_text("\n".join(md) + "\n"); print(out.read_text())


def transcribe(audio):
    if _has("mlx_whisper"):
        import mlx_whisper
        r = mlx_whisper.transcribe(str(audio), path_or_hf_repo="mlx-community/whisper-large-v3-turbo", word_timestamps=True)
        segs = r["segments"]
    elif _has("faster_whisper"):
        from faster_whisper import WhisperModel
        s, _ = WhisperModel("small").transcribe(str(audio), word_timestamps=True)
        segs = [{"start": x.start, "end": x.end, "text": x.text, "words": [{"word": w.word, "start": w.start, "end": w.end} for w in x.words]} for x in s]
    elif _has("whisper"):
        import whisper
        segs = whisper.load_model("small").transcribe(str(audio), word_timestamps=True)["segments"]
    elif shutil.which("mlx_whisper"):   # the command line tool (pip install mlx-whisper puts it on the PATH)
        import tempfile
        with tempfile.TemporaryDirectory() as t:
            subprocess.run(["mlx_whisper", str(audio), "--model", "mlx-community/whisper-large-v3-turbo", "--word-timestamps", "True",
                            "--output-format", "json", "--output-dir", t, "--output-name", "out", "--verbose", "False"], capture_output=True)
            f = Path(t) / "out.json"
            if not f.exists(): return None
            segs = json.loads(f.read_text())["segments"]
    else:
        return None
    return {"text": " ".join(s["text"].strip() for s in segs), "segments": [{"start": round(s["start"], 2), "end": round(s["end"], 2), "text": s["text"].strip()} for s in segs],
            "words": [{"word": w["word"].strip(), "start": round(w["start"], 2)} for s in segs for w in s.get("words", [])]}


def fetch(handle, codes):
    for code in codes:
        d = ROOT / handle.lstrip("@") / code; d.mkdir(parents=True, exist_ok=True); src = d / "video.mp4"
        if not src.exists():
            subprocess.run(["yt-dlp", "-f", "bv*+ba/b", "--merge-output-format", "mp4", "--no-warnings", "-o", str(src),
                            f"https://www.instagram.com/reel/{code}/"], capture_output=True, text=True, timeout=600)
        if not src.exists(): print(code, "download failed (private, deleted, or Instagram asked for a login)"); continue
        sheet = d / "first_3_seconds.jpg"   # 8 frames from 0 to 3 s, so Claude can see the opening
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-t", "3.2", "-vf", "fps=2.5,scale=270:-2,tile=8x1", "-frames:v", "1", str(sheet)])
        whole = d / "whole_reel.jpg"        # one frame every 2 seconds
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vf", "fps=0.5,scale=180:-2,tile=8x4", "-frames:v", "1", str(whole)])
        tj = d / "transcript.json"
        if not tj.exists():
            audio = d / "audio.wav"
            subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(src), "-vn", "-ac", "1", "-ar", "16000", str(audio)])
            t = transcribe(audio)
            if t: tj.write_text(json.dumps(t, indent=1, ensure_ascii=False))
            audio.unlink(missing_ok=True)
        print(code, "ok" if tj.exists() else "ok (no transcript: install a whisper, see check)", "->", d)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a: sys.exit(__doc__)
    cmd = a[0]
    if cmd == "check": check()
    elif cmd == "list": list_reels(a[1], int(a[a.index("--max") + 1]) if "--max" in a else 100)
    elif cmd == "outliers": outliers(a[1])
    elif cmd == "fetch": fetch(a[1], a[2:])
    else: sys.exit(__doc__)
`````

### File 3: `~/.claude/skills/study/hooks.md`

`````markdown
# Hooks: the first 3 seconds decide the reel

What Instagram's own numbers showed on a reel that won its test (1,462 views, good saves): 71% of viewers left in the
first 3 seconds. The retention curve went 100% → about 50% at 1.5 s → 30% at 3 s → 20% at 5 s, then leaked slowly
to the end with no cliff. Instagram stopped pushing it after about 3 hours. The script was fine. The opening lost
the viewers before the script could work: a talking head with a title and a small, faint picture at the top.

Whoever passes 5 seconds mostly stays. So most of your work goes into the first 3 seconds: what is said and what is seen.

## The spoken hook: heavy stakes for the viewer

The first sentence names what the viewer loses, gains or has to do now. Their customers, their money, their time, one
step to take today. News alone is not a hook.

| Weak (news) | Strong (stakes) |
|---|---|
| "ChatGPT just opened its own version of Google Business Profile." | "Your customers are asking ChatGPT who to hire. And there's one step you have to take right now." |
| "Here are 3 tips for better DMs." | "[Your buyers] already [do X]. If you don't [one step] this week, [what they lose]." (fill it only with true facts) |

The test: read only the first sentence. Would a stranger scrolling past feel they lose something by leaving? If not,
rewrite it.

Also:
- **Clear in 1 to 2 seconds.** They know what the reel is about. No intro, no "hey guys", no "so today".
- **Aimed at one viewer.** "You", their problem, their business.
- **Contrast or an open question.** What people believe vs what is true, a surprising number, a result vs the effort.
- **A specific number or a name** in the first sentence.
- **Teach what, not how.** The hook names the one step ("claim your business"). The clicks and settings go in the free
  guide they get in the DM, never in a 40 second reel.
- **The 2 to 3 line formula.** Line 1: the topic. Line 2 (and 3): the twist that makes them need the rest.

The 4 hook killers: delay (a slow start), confusion (clever words to decode), irrelevance (not about them), no spark
(clear but flat: add contrast or a number).

### Title formulas that worked (on screen and in the first line)

| Formula | Example | Result |
|---|---|---|
| "[Tool] just killed [a paid service people know]" | "Claude Just Killed SEO Agencies" | 54,805 views, the best reel of the account |
| "[Tool] just changed [a big named channel] forever" | "Claude Just Changed Meta Ads Forever" | 21,017 |
| "Turn [tool] into a [X] machine" | "Turn Claude into a paid ads machine" | 21,061 |
| A bold, true claim about a tool | "1 file gives Claude near infinite memory" | 12,293 |
| A free tool that spies on competitors | "See how any company gets its customers" | 5,512 |

The same "killed" formula flopped when the thing was vague ("Social Media" 650, "Paid Ads" 230). Name something
specific and big.

**Formulas wear out.** A formula that won can stop working on an account after it is used a lot (the same account later
had "just killed" reels at 0.6x to 1.8x of its normal). Before you use one, look at the account's own reels of the last
14 days (`content_search`, `account` = their handle, `sort: "newest"`): if that formula ran 2 or more times there under
1x, rest it and use another one.

### What flopped

- Your own data as the hook ("46,718 people said no"): median about 240.
- A plain pain question ("Client ghosted you?"): 214 to 1,461.
- A how-to with no tool and no known name ("A lead magnet so good it scares people"): 301.

## The visual hook: frame 0 to 3 seconds

On mute, the first frame has to work alone.
- **One big, real, moving object**, readable on a phone, at least a third of the frame, with something new every half
  second: the result screen, a wall of real ads appearing one by one, the number slamming in, the app doing the job.
  A faint panel at the top does not count. A talking head plus a title box is not a visual hook.
- **The hook title on screen**, 8 words or fewer, big, already there on frame 0 (it does not type itself in).
- **Never over the face.** Put the object above the head or beside it, inside the safe zones (`filming.md`).
- **If you copy an outlier, rebuild its opening visual** for the first 2 to 3 seconds. That opening is part of why it won.
- Measured on the same account: a winner (14,800 views) had 28 to 48% of the picture changing every half second in its
  first 3 seconds. The reel that lost 71% had 1 to 3%.

## Make 3 or more variants, score them, keep 2

For each variant write three things together: the spoken first sentence, the on-screen title, the frame 0 object.
Score each 0, 1 or 2:

| Check | 0 | 2 |
|---|---|---|
| Stakes for the viewer | news or a fact | a loss, a gain or a step for THEM |
| Clear in under 2 s | needs the next line | the topic is obvious |
| Specific | vague | a number, a known name or a result |
| Contrast or open loop | flat | they need the next line |
| True and the reel delivers it | a stretch | fully true |
| Frame 0 object | talking head + title | big, real, moving, readable on mute |
| Formula | a flop shape above | a winning shape above, or the outlier's own |

Then a blind check: if you can start a subagent, give it the variants without your scores and ask which one it would
stop scrolling for, as a cold viewer from the owner's audience, and why. Where it disagrees with your scores, look again.
If you cannot start one (in a normal chat), ask the owner to read only the first sentences of the top 3, cold, and say
which one they would stop for.

The best 2 become version A and B. They differ in the first 3 seconds only (spoken hook, title, object); the body is the
same. Instagram's skip rate decides the winner (`publish.md`, `measure.md`), and the winner's formula is the first one to
try for the next reel on that idea. Write the variants, scores and the pick to `hooks.md` in the reel's folder.
`````
