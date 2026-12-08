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
