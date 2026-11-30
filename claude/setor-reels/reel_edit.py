#!/usr/bin/env python3
"""Edit a talking head reel with HyperFrames (HTML rendered to video): from a phone take to a finished 1080 x 1920 reel.

  python3 reel_edit.py prep    <take.mp4> <project>   [--lang en] [--max-pause 0.3] [--keep-pauses]
  python3 reel_edit.py build   <project> [--variant a|b]
  python3 reel_edit.py render  <project> [--variant a|b]
  python3 reel_edit.py compare <reel_a.mp4> <reel_b.mp4> [--speed 1.05]

prep    fills the vertical frame, cuts every pause longer than --max-pause (0.3 s), transcribes the words (local whisper,
        no account), finds the face, gets a font, and writes <project>/plan.json for you to fill in (hooks, cards, music).
build   writes <project>/<variant>/index.html: the camera moves (a new framing on the jump cuts and every few sentences,
        a fast pull out on frame 0), the hook (title + object) for the first seconds, the cards, and 4 to 5 word captions
        that sit under the chin and move down when the shot zooms in. It checks every text box against Instagram's zones.
render  renders the picture, mixes the voice with the music ducked under it, sets -14 LUFS, encodes for phone players,
        and makes a strip of the first 3 seconds. Variant b is 5% faster with its own framing, hook and music.
compare tells how alike two reels look to Meta's matcher (PDQ), so version B is not flagged as a re-upload.

Needs: Node.js 22+, ffmpeg, Python 3 with opencv-python and pillow (pip install opencv-python pillow; pdqhash for compare).
"""
import argparse, json, math, os, re, shutil, subprocess, sys, tempfile, urllib.request
from pathlib import Path

HF = ["npx", "--yes", "hyperframes@0.10.2"]
W, H, FPS = 1080, 1920, 30
FONT_URL = "https://github.com/google/fonts/raw/main/ofl/figtree/Figtree%5Bwght%5D.ttf"
# Instagram zones on a 1080 x 1920 reel, measured on an iPhone: nothing readable outside them
TOP, SIDE, ICON_X, ICON_Y, NAME_Y = 165, 48, 911, 1214, 1688
CAP_PX, CAP_MIN_PX, CAP_MAX_W = 60, 44, 740
FRAMING = {"a": {"order": ["W", "M", "W", "C"], "z": {"W": 1.0, "M": 1.18, "C": 1.32}},
           "b": {"order": ["M", "W", "C", "W"], "z": {"W": 1.04, "M": 1.22, "C": 1.36}}}
SPEED = {"a": 1.0, "b": 1.05}
GRADE = {"a": "", "b": ",eq=contrast=1.04:saturation=0.95:gamma=0.98"}
ENC = ["-c:v", "libx264", "-preset", "medium", "-crf", "18", "-profile:v", "high", "-level:v", "4.2", "-maxrate", "32M",
       "-bufsize", "32M", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
       "-map_metadata", "-1", "-map_chapters", "-1", "-movflags", "+faststart"]
STOP = set("a an the to of and your my in on for with is at or but that this our their if i w z na do o że ale to się "
           "od po dla jak czy".split())


def run(cmd, **kw):
    r = subprocess.run([str(c) for c in cmd], capture_output=True, text=True, **kw)
    if r.returncode:
        sys.exit(f"failed: {' '.join(map(str, cmd))[:200]}\n{(r.stderr or r.stdout)[-1500:]}")
    return r.stdout


def probe(f, entries="format=duration"):
    return run(["ffprobe", "-v", "error", "-show_entries", entries, "-of", "json", f])


def dur(f):
    return float(json.loads(probe(f))["format"]["duration"])


# ---------------------------------------------------------------- prep

def fetch(url, dst):
    """Download a file. Python on a Mac often lacks the web certificates, so fall back to certifi, then to curl."""
    dst = Path(dst)
    try:
        import ssl
        try:
            import certifi
            ctx = ssl.create_default_context(cafile=certifi.where())
        except ImportError:
            ctx = None
        with urllib.request.urlopen(url, timeout=60, context=ctx) as r:
            dst.write_bytes(r.read())
        return True
    except Exception:
        r = subprocess.run(["curl", "-fsSL", "-o", str(dst), url], capture_output=True)
        return r.returncode == 0 and dst.exists() and dst.stat().st_size > 1000


def get_font(dst):
    if fetch(FONT_URL, dst):
        return "Figtree"
    if True:
        for f in ("/System/Library/Fonts/Supplemental/Arial Bold.ttf", "C:/Windows/Fonts/arialbd.ttf",
                  "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", "/usr/share/fonts/TTF/DejaVuSans-Bold.ttf"):
            if Path(f).exists():
                shutil.copy(f, dst)
                return Path(f).stem
    sys.exit("No font found: put a bold .ttf font at " + str(dst))


def is_hdr(take):
    s = json.loads(probe(take, "stream=color_transfer,codec_type"))["streams"]
    return any(x.get("codec_type") == "video" and x.get("color_transfer") in ("arib-std-b67", "smpte2084") for x in s)


def segments(words, max_pause, end):
    """Speech segments: words closer than max_pause stay together; each keeps a little air around it."""
    segs = []
    for w in words:
        if segs and w["start"] - segs[-1][1] <= max_pause:
            segs[-1][1] = w["end"]
        else:
            segs.append([w["start"], w["end"]])
    out = []
    for k, (a, b) in enumerate(segs):
        a = max(0.0, a - (0.05 if k == 0 else 0.10))
        b = min(end, b + (0.30 if k == len(segs) - 1 else 0.10))
        out.append((round(a, 3), round(b, 3)))
    return out


YUNET = "https://github.com/opencv/opencv_zoo/raw/main/models/face_detection_yunet/face_detection_yunet_2023mar.onnx"


def find_face(video):
    """Head top, chin and centre of the speaker at scale 1, the median over 12 frames (OpenCV's YuNet face model)."""
    import cv2
    model = Path.home() / ".cache/reel_edit/yunet.onnx"
    if not model.exists():
        model.parent.mkdir(parents=True, exist_ok=True)
        if not fetch(YUNET, model):
            print("   could not download the face model (no internet?): captions use a default height")
    cap = cv2.VideoCapture(str(video))
    n = int(cap.get(cv2.CAP_PROP_FRAME_COUNT)) or 1
    det = cv2.FaceDetectorYN.create(str(model), "", (W, H), 0.7) if model.exists() and hasattr(cv2, "FaceDetectorYN") else None
    boxes = []
    for k in range(12):
        cap.set(cv2.CAP_PROP_POS_FRAMES, int(n * (k + 0.5) / 12))
        ok, img = cap.read()
        if not ok or det is None:
            continue
        det.setInputSize((img.shape[1], img.shape[0]))
        _, f = det.detect(img)
        if f is not None and len(f):
            x, y, w, h = max(f, key=lambda r: r[2] * r[3])[:4]
            boxes.append((x, y, w, h))
    cap.release()
    if not boxes:
        return {"found": False, "cx": 540, "top": 470, "chin": 1000}
    med = lambda i: sorted(b[i] for b in boxes)[len(boxes) // 2]
    x, y, w, h = med(0), med(1), med(2), med(3)
    # measured on a phone take: the top of the head is about 0.38 h above the box, the chin at 0.9 h
    return {"found": True, "cx": int(x + w / 2), "top": int(y - 0.38 * h), "chin": int(y + 0.9 * h), "n": len(boxes)}


def prep(a):
    take, P = Path(a.take).resolve(), Path(a.project).resolve()
    A = P / "assets"
    A.mkdir(parents=True, exist_ok=True)
    tmp = P / ".work"
    tmp.mkdir(exist_ok=True)
    vf = f"scale={W}:{H}:force_original_aspect_ratio=increase,crop={W}:{H},fps={FPS}"
    if is_hdr(take):
        print("This take is HDR (iPhone HDR video). Colours can look washed out after editing. Next time turn off "
              "Settings > Camera > Record Video > HDR Video. Converting it to normal colour now.")
        filters = run(["ffmpeg", "-hide_banner", "-filters"])
        if " zscale " in filters:
            vf = ("zscale=t=linear:npl=100,format=gbrpf32le,zscale=p=bt709,tonemap=hable:desat=0,"
                  "zscale=t=bt709:m=bt709:r=tv," + vf)
    print("1/5 filling the vertical frame")
    run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", take, "-vf", vf + ",format=yuv420p", "-an", "-c:v", "libx264",
         "-crf", "16", "-preset", "medium", tmp / "full.mp4"])
    run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", take, "-vn", "-ac", "2", "-ar", "48000", tmp / "full.wav"])
    run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", tmp / "full.wav", "-ac", "1", "-ar", "16000", tmp / "v16.wav"])
    print("2/5 writing down every word (local whisper, the first run downloads the model)")
    model = ["-m", "small.en"] if a.lang == "en" else ["-m", "small", "-l", a.lang]
    run(HF + ["transcribe", tmp / "v16.wav", "-d", tmp] + model)
    raw = json.loads((tmp / "transcript.json").read_text())
    words = [w for w in raw if w.get("text", "").strip()]
    if not words:
        sys.exit("No speech found in this take.")
    D0 = dur(tmp / "full.mp4")
    segs = [(0.0, D0)] if a.keep_pauses else segments(words, a.max_pause, D0)
    print(f"3/5 cutting pauses: {len(segs) - 1} cut(s)")
    fc, outs, cuts, t = [], [], [], 0.0
    for k, (s, e) in enumerate(segs):
        fc.append(f"[0:v]trim={s}:{e},setpts=PTS-STARTPTS[v{k}]")
        fc.append(f"[1:a]atrim={s}:{e},asetpts=PTS-STARTPTS,afade=t=in:d=0.01,afade=t=out:st={max(0, e - s - 0.012):.3f}:d=0.012[a{k}]")
        outs.append(f"[v{k}][a{k}]")
        if k:
            cuts.append(round(t, 3))
        t += e - s
    fc.append("".join(outs) + f"concat=n={len(segs)}:v=1:a=1[v][a]")
    run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", tmp / "full.mp4", "-i", tmp / "full.wav", "-filter_complex",
         ";".join(fc), "-map", "[v]", "-c:v", "libx264", "-crf", "16", "-preset", "medium", "-r", str(FPS), A / "take.mp4",
         "-map", "[a]", "-c:a", "pcm_s16le", A / "voice.wav"])
    out_words, off = [], 0.0
    for s, e in segs:
        for w in words:
            if s <= w["start"] < e:
                out_words.append({"w": w["text"].strip(), "t0": round(w["start"] - s + off, 3),
                                  "t1": round(min(w["end"], e) - s + off, 3)})
        off += e - s
    (P / "words.json").write_text(json.dumps(out_words, indent=1, ensure_ascii=False))
    (P / "cuts.json").write_text(json.dumps(cuts))
    print("4/5 finding the face")
    face = find_face(A / "take.mp4")
    (P / "face.json").write_text(json.dumps(face))
    if not face["found"]:
        print("   no face found: captions use a default height. Check the snapshots.")
    print("5/5 font")
    fam = get_font(A / "font.ttf")
    plan = P / "plan.json"
    if not plan.exists():
        plan.write_text(json.dumps({
            "_help": "Fill this in, then run build. Paths are relative to the project folder. at/until are seconds of the edited take "
                     "(words.json has every word's time), or use at_word / until_word with a word from the script.",
            "hook_a": {"title": "", "items": [], "until": 3.0, "place": "auto"},
            "hook_b": {"title": "", "items": [], "until": 3.0, "place": "auto"},
            "cards": [{"at_word": "", "until": 0, "image": "", "lines": [], "place": "auto"}],
            "music_a": {"file": "", "start": 0},
            "music_b": {"file": "", "start": 0},
            "caption_px": CAP_PX, "font": fam}, indent=1))
    De = dur(A / "take.mp4")
    print(f"\n{P}\n  take {D0:.1f} s -> {De:.1f} s after cutting pauses, {len(out_words)} words, face "
          f"{'found' if face['found'] else 'NOT found'}, font {fam}\n  words: {' '.join(w['w'] for w in out_words)[:300]}")
    print("  Fix any wrong word in words.json (keep the times), fill plan.json, then: reel_edit.py build", P)
    shutil.rmtree(tmp, ignore_errors=True)


# ---------------------------------------------------------------- build helpers

def expo_out(p):
    return 1.0 if p >= 1 else 1 - 2 ** (-10 * p)


def camera(words, cuts, D, variant, t_open=0.0, holds=()):
    """Tweens of the A-roll scale: [t, dur, from, to, ease]. New framing on every jump cut (it hides the jump) and on a
    sentence end every 3.5 to 6 s; each new shot lands 5% tight and settles; long shots get a slow push. While a card is
    on screen (holds) the shot is wide, so the card has room under the chin."""
    F = FRAMING[variant]
    ends = [w2["t0"] for w1, w2 in zip(words, words[1:]) if re.search(r"[.?!]$", w1["w"])]
    hold_in = [round(h0, 3) for h0, h1 in holds]
    hold_out = [round(h1, 3) for h0, h1 in holds]
    starts, wide, forced_at, last = [0.0], set(), set(), 0.0
    for t in sorted(set([round(c, 3) for c in cuts] + [round(e, 3) for e in ends] + hold_in + hold_out)):
        if t > D - 1.0:
            break
        if t < t_open + 1.2:
            continue
        inside = any(h0 - 0.01 <= t < h1 - 0.01 for h0, h1 in holds)
        forced = t in hold_in or t in hold_out or any(abs(t - c) < 0.01 for c in cuts)
        if forced and 0 < t - last < 0.8 and last not in forced_at and len(starts) > 1:
            starts.pop()   # a jump cut right after a planned switch: switch on the jump itself, so the jump is hidden
            last = starts[-1]
        if (forced and t - last >= 0.8) or t - last >= 3.5:
            if inside and t not in hold_in:
                continue   # no new framing in the middle of a card
            starts.append(t)
            last = t
            if forced:
                forced_at.add(t)
            if t in hold_in:
                wide.add(t)
    tw, order, n = [], F["order"], 0
    for k, t in enumerate(starts):
        nxt = starts[k + 1] if k + 1 < len(starts) else D
        if t in wide:
            z = F["z"]["W"]
        else:
            z = F["z"][order[n % len(order)]]
            n += 1
        if k == 0:   # the hook: a fast pull out on frame 0 (or the moment a full screen hook object leaves)
            d = min(0.7, max(0.1, nxt - t_open))
            if t_open > 0:
                tw.append([0.0, 0.01, z * 1.3, z * 1.3, "none"])
            tw.append([t_open, d, z * 1.3, z, "expo.out"])
            t = t_open
        else:
            d = min(1.4, nxt - t)
            tw.append([t, d, z * 1.05, z, "expo.out"])
        cur, t2 = z, t + d
        while nxt - t2 > 0.1:
            if nxt - t2 > 6.5 and t not in wide:   # a long shot: push in 8% over 1.2 s, then drift back
                tw.append([t2 + 2.0, 1.2, cur, cur * 1.08, "expo.out"])
                tw.append([t2 + 3.2, min(nxt, t2 + 6.0) - (t2 + 3.2), cur * 1.08, cur * 1.05, "none"])
                cur, t2 = cur * 1.05, min(nxt, t2 + 6.0)
            else:
                b = cur * (1 + 0.006 * (nxt - t2))
                tw.append([t2, nxt - t2, cur, b, "none"])
                cur, t2 = b, nxt
    return tw, starts


def scale_at(tw, t):
    z = tw[0][2]
    for t0, d, a, b, e in tw:
        if t < t0:
            break
        p = 1.0 if d <= 0 else min(1.0, (t - t0) / d)
        z = a + (b - a) * (expo_out(p) if e == "expo.out" else p)
    return z


def caption_lines(words):
    """4 to 5 words a line (3 when it must), never across a sentence end, never ending on a, the, to, of, and ..."""
    cost = {1: 30, 2: 12, 3: 3, 4: 0, 5: 0, 6: 5}
    n = len(words)
    best, back = [0.0] + [math.inf] * n, [0] * (n + 1)
    for j in range(1, n + 1):
        for i in range(max(0, j - 6), j):
            inner = sum(9 for k in range(i, j - 1) if re.search(r"[.?!]$", words[k]["w"]))
            c = best[i] + cost[j - i] + inner
            if j < n:
                prev, nxt = words[j - 1]["w"], words[j]["w"]
                c += -4 if re.search(r"[.?!]$", prev) else (-1 if re.search(r"[,:;]$", prev) else 0.5)
                c += 6 if prev.strip(",.:;!?").lower() in STOP else 0
                c += 4 if prev[:1].isupper() and nxt[:1].isupper() and not re.search(r"[.?!]$", prev) else 0
                c += 8 if words[j]["t0"] - words[j - 1]["t1"] > 0.6 else 0
            if c < best[j]:
                best[j], back[j] = c, i
    spans, j = [], n
    while j > 0:
        spans.append((back[j], j))
        j = back[j]
    lines = []
    for i, j in reversed(spans):
        text = " ".join(w["w"] for w in words[i:j])
        text = re.sub(r"[.,;:]+$", "", text).replace(" ,", ",")
        lines.append({"text": text, "t0": words[i]["t0"], "t1": words[j - 1]["t1"], "i": i, "j": j})
    for k, l in enumerate(lines):   # each line stays until the next one starts, but goes away in a long pause
        nxt = lines[k + 1]["t0"] if k + 1 < len(lines) else l["t1"] + 0.5
        l["t1"] = nxt if nxt - l["t1"] < 0.6 else l["t1"] + 0.3
    return lines


def text_w(font, px, text):
    from PIL import ImageFont
    f = ImageFont.truetype(str(font), px)
    try:
        f.set_variation_by_axes([700])
    except Exception:
        pass
    return f.getlength(text)


def aspect(path):
    """width / height of a picture or a video."""
    try:
        if re.search(r"\.(mp4|mov|webm)$", str(path), re.I):
            st = json.loads(probe(path, "stream=width,height"))["streams"][0]
            return st["width"] / st["height"]
        from PIL import Image
        with Image.open(path) as im:
            return im.width / im.height
    except Exception:
        return 1.0


def word_time(words, key, after=0.0):
    k = key.strip().lower().strip(",.:;!?")
    for w in words:
        if w["t0"] >= after - 0.01 and w["w"].lower().strip(",.:;!?") == k:
            return w["t0"]
    sys.exit(f"plan.json: the word {key!r} is not in words.json")


def esc(s):
    return (s or "").replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;").replace('"', "&quot;")


def media_tag(src, cls, start, length, track, style=""):
    if re.search(r"\.(mp4|mov|webm)$", src, re.I):
        return (f'<video class="clip {cls}" src="{esc(src)}" muted playsinline data-start="{start:.3f}" '
                f'data-duration="{length:.3f}" data-track-index="{track}" style="{style}"></video>')
    return f'<img class="{cls}" src="{esc(src)}" style="{style}">'


# ---------------------------------------------------------------- build

def build(a):
    P = Path(a.project).resolve()
    v = a.variant
    words = json.loads((P / "words.json").read_text())
    cuts = json.loads((P / "cuts.json").read_text())
    face = json.loads((P / "face.json").read_text())
    plan = json.loads((P / "plan.json").read_text())
    D = round(dur(P / "assets/take.mp4"), 3)
    font = P / "assets/font.ttf"
    oy = face["top"] + 0.45 * (face["chin"] - face["top"])          # zoom around the eyes, so the face stays put
    ox = face["cx"]
    hook = plan.get(f"hook_{v}") or plan.get("hook_a") or {}
    hu = float(hook.get("until") or 3.0)
    cards, after = [], hu
    for c in [c for c in plan.get("cards", []) if c.get("image") or c.get("lines")]:
        t0 = float(c["at"]) if c.get("at") not in (None, "") else word_time(words, c["at_word"], after)
        t1 = (float(c["until"]) if c.get("until") else word_time(words, c["until_word"], t0) if c.get("until_word") else t0 + 3.0)
        cards.append((c, t0, min(t1 + 0.3, D)))
        after = t0
    holds = [(t0, t1) for c, t0, t1 in cards if c.get("place") != "full"]
    tw, shots = camera(words, cuts, D, v, 0.0, holds)
    chin = lambda t: oy + (face["chin"] - oy) * scale_at(tw, t)
    head = lambda t: oy + (face["top"] - oy) * scale_at(tw, t)
    boxes, problems, html, js = [], [], [], []

    def box(kind, text, x, y, w, h, t0, t1):
        boxes.append({"kind": kind, "text": text[:40], "x": round(x), "y": round(y), "w": round(w), "h": round(h),
                      "t0": round(t0, 2), "t1": round(t1, 2)})

    def place_for(t0, t1, want, need_h):
        ts = list(frange(t0, max(t0, t1 - 0.05)))
        lo_head = min(head(t) for t in ts)
        hi_chin = max(chin(t) for t in ts)
        above = (TOP + 25, lo_head - 30)
        below = (hi_chin + 34 + CAP_PX * 1.2 + 24, NAME_Y - 30)   # under the captions
        if want == "full":
            return "full", (0, H)
        if want == "above" or (want == "auto" and above[1] - above[0] >= need_h):
            return "above", above
        if want == "below" or (want == "auto" and below[1] - below[0] >= need_h):
            return "below", below
        return "full", (0, H)

    # ---- hook: where the title and the object go
    title = (hook.get("title") or "").strip()
    if title:
        if len(title.split()) > 8:
            problems.append(f"hook title over 8 words: {title!r}")
        tpx = 84
        while tpx > 56 and max(text_w(font, tpx, ln) for ln in wrap(title, font, tpx, 900)) > 900:
            tpx -= 4
        tlines = wrap(title, font, tpx, 900)
        th = len(tlines) * tpx * 1.12 + 56
        tw_ = max(text_w(font, tpx, ln) for ln in tlines) + 64
        top_after_title = TOP + 30 + th + 24
        box("hook title", title, (W - tw_) / 2, TOP + 30, tw_, th, 0, hu)
    else:
        problems.append("no hook title in plan.json: the first frame needs one (8 words or fewer)")
        top_after_title = TOP + 25
    items = [i for i in hook.get("items", []) if i]
    hmode = None
    if items:
        hmode, (hy0, hy1) = place_for(0, hu, hook.get("place", "auto"), 380 + top_after_title - (TOP + 25))
        if hmode == "above":
            hy0 = max(hy0, top_after_title)
        if hmode == "full":
            hy0, hy1 = 0, H
            tw[:], shots[:] = camera(words, cuts, D, v, hu, holds)   # the take starts with its pull out when the hook ends
            if hook.get("place") != "full":
                print("  note: no room above or below the head, so the hook object fills the screen for the first "
                      f"{hu:.1f} s (record with more space above the head to keep the face on screen)")
        if hmode == "below":
            problems.append("the hook object had no room above the head and went below the chin: check frame 0")
    else:
        problems.append("no hook object in plan.json: frame 0 to 3 s needs a big real moving thing (hooks.md)")

    # ---- cards: where each one goes
    placed = []
    for c, t0, t1 in cards:
        lines = [l for l in c.get("lines", []) if l][:4]
        need = 300 if c.get("image") else 64 + 50 * len(lines)
        mode, (y0, y1) = place_for(t0, t1, c.get("place", "auto"), need)
        if mode == "full" and not c.get("image"):   # a text card never covers the screen: it goes under the captions
            mode, (y0, y1) = "below", (y0, NAME_Y - 30)
        if c.get("image") and c.get("place", "auto") == "auto" and mode != "full":
            if min(960, (y1 - y0 - 10) * aspect(P / c["image"])) < 560:   # it would be too small to read on a phone
                mode, (y0, y1) = "full", (0, H)
        placed.append([c, t0, t1, mode, y0, y1, need, lines])
    full_windows = ([(0.0, hu)] if hmode == "full" else []) + [(t0, t1) for c, t0, t1, m, *_ in placed if m == "full"]

    # ---- captions: under the chin, a dark box behind them over a full screen picture
    px0 = int(plan.get("caption_px") or CAP_PX)
    caps = caption_lines(words)
    cap_html, cap_boxes = [], []
    for k, l in enumerate(caps):
        boxed = any(l["t0"] < b1 and l["t1"] > b0 for b0, b1 in full_windows)
        pad = 40 if boxed else 0
        px = px0
        while px > CAP_MIN_PX and text_w(font, px, l["text"]) + pad > CAP_MAX_W:
            px -= 2
        w_ = text_w(font, px, l["text"]) + pad
        if w_ > CAP_MAX_W:
            problems.append(f"caption too wide even at {px}px: {l['text']!r}")
        top = max(chin(t) for t in frange(l["t0"], l["t1"])) + 34
        top = min(max(top, 980), NAME_Y - 40 - px * 1.2)
        if boxed:   # over a full screen picture: low, where pictures carry less text, and still under the chin after it
            top = min(max(top, 1480), NAME_Y - 40 - px * 1.2)
        cap_html.append(f'<div id="c{k}" class="cap{" box" if boxed else ""}" style="top:{top:.0f}px;font-size:{px}px">'
                        f'<span>{esc(l["text"])}</span></div>')
        js.append(f'tl.set("#c{k}",{{opacity:1}},{max(0, l["t0"] - .03) if k else 0:.3f});tl.set("#c{k}",{{opacity:0}},{min(D, l["t1"] - .03):.3f});')
        box("caption", l["text"], (W - w_) / 2, top, w_, px * 1.2 + (16 if boxed else 0), l["t0"], l["t1"])
        cap_boxes.append((l["t0"], l["t1"], top + px * 1.2 + (16 if boxed else 0)))

    # ---- hook html: the object first, the title on top of it
    if items:
        bh = hy1 - hy0
        html.append(f'<div id="hobj" style="position:absolute;left:0;top:{hy0:.0f}px;width:{W}px;height:{bh:.0f}px;'
                    f'{"" if hmode == "full" else "display:flex;align-items:center;justify-content:center;"}">')
        videos = any(re.search(r"\.(mp4|mov|webm)$", i, re.I) for i in items)
        slots = max(1, int(math.ceil(hu / 0.5 - 1e-6)))
        if hmode == "full" and not videos and len(items) > 1:   # a fast montage: a new picture every 0.5 s
            for k, src in enumerate(items):
                st = f"position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;opacity:{1 if k == 0 else 0}"
                html.append(media_tag(src, f"hitem hi{k}", 0, hu, 10 + k, st))
            for i in range(slots):
                k, t = i % len(items), i * 0.5
                js.append(f'tl.set(".hitem",{{opacity:0}},{t:.2f});tl.set(".hi{k}",{{opacity:1}},{t:.2f});'
                          f'tl.fromTo(".hi{k}",{{scale:1.1}},{{scale:1,duration:.45,ease:"expo.out",immediateRender:{"true" if i == 0 else "false"}}},{t:.2f});')
        else:
            step = (hu / len(items)) if videos else min(0.5, hu / len(items))
            for k, src in enumerate(items[:slots]):
                if hmode == "full":
                    st = f"position:absolute;left:0;top:0;width:100%;height:100%;object-fit:cover;opacity:{1 if k == 0 else 0}"
                else:
                    rot = [0, -2.5, 2, -1.5, 2.5, -2][k % 6] if len(items) > 1 else 0
                    st = (f"position:absolute;max-width:{960 - 30 * k}px;max-height:{bh - 20 - 20 * k:.0f}px;border-radius:24px;"
                          f"box-shadow:0 16px 50px rgba(0,0,0,.45);object-fit:contain;transform:rotate({rot}deg);opacity:{1 if k == 0 else 0}")
                html.append(media_tag(src, f"hitem hi{k}", k * step, hu - k * step, 10 + k, st))
                js.append(f'tl.fromTo(".hi{k}",{{opacity:0,scale:1.15}},{{opacity:1,scale:1,duration:.35,ease:"expo.out",'
                          f'immediateRender:{"true" if k == 0 else "false"}}},{k * step:.2f});')
        html.append("</div>")
        js.append(f'tl.fromTo("#hobj",{{scale:1}},{{scale:1.06,duration:{hu:.2f},ease:"none",immediateRender:false}},0);'
                  f'tl.to("#hobj",{{autoAlpha:0,duration:.22,immediateRender:false}},{hu - .22:.2f});')
        if hmode != "full":
            box("hook object", "image", 60, hy0, 960, bh, 0, hu)
    if title:
        html.append(f'<div id="htitle" style="position:absolute;left:{(W - tw_) / 2:.0f}px;top:{TOP + 30}px;width:{tw_:.0f}px;'
                    f'padding:24px 32px 32px;box-sizing:border-box;background:#fff;color:#0B0B0B;border-radius:22px;'
                    f'font:800 {tpx}px/1.12 Reel;letter-spacing:-.02em;text-align:center;box-shadow:0 12px 40px rgba(0,0,0,.35)">'
                    + "<br>".join(esc(l) for l in tlines) + "</div>")
        js.append(f'tl.fromTo("#htitle",{{scale:1.08}},{{scale:1,duration:.3,ease:"expo.out",immediateRender:true}},0);'
                  f'tl.to("#htitle",{{autoAlpha:0,scale:.96,duration:.22,ease:"power2.in",immediateRender:false}},{hu - .22:.2f});')

    # ---- cards html: a card under the captions starts below the lowest caption of its time
    for n, (c, t0, t1, mode, y0, y1, need, lines) in enumerate(placed):
        cid = f"card{n}"
        if mode == "below":
            y0 = max([y0] + [b + 24 for c0, c1, b in cap_boxes if c0 < t1 and c1 > t0])
            if c.get("image") and y1 - y0 < need:
                problems.append(f"card at {t0:.1f} s has {y1 - y0:.0f} px under the captions and needs {need}: "
                                "a smaller picture, or place it above / full")
        if c.get("image"):
            st = ("position:absolute;left:0;top:0;width:1080px;height:1920px;object-fit:cover" if mode == "full" else
                  f"max-width:960px;max-height:{max(120, y1 - y0 - 10):.0f}px;border-radius:24px;box-shadow:0 16px 50px rgba(0,0,0,.45);object-fit:contain")
            inner = media_tag(c["image"], cid + "m", t0, t1 - t0, 30 + n, st)
            if mode != "full":
                box("card image", c["image"], 60, y0, 960, y1 - y0, t0, t1)
        else:
            room = (y1 - y0) if mode != "full" else need
            for big, small in ((58, 46), (52, 42), (46, 38)):   # the biggest text that fits the room
                sizes = [big] + [small] * (len(lines) - 1)
                h_ = 52 + sum(sz * 1.2 for sz in sizes)
                if h_ <= room and max(text_w(font, sz, l) for sz, l in zip(sizes, lines)) <= 860:
                    break
            if h_ > room:
                problems.append(f"card at {t0:.1f} s has {room:.0f} px and needs {h_:.0f}: fewer or shorter lines, or place it above")
            need = h_
            cw = min(940, max(text_w(font, sz, l) for sz, l in zip(sizes, lines)) + 80)
            inner = (f'<div style="width:{cw:.0f}px;box-sizing:border-box;padding:24px 40px 28px;background:#fff;color:#111;'
                     f'border-radius:26px;box-shadow:0 14px 44px rgba(0,0,0,.35);text-align:center">'
                     + "".join(f'<div style="font:{800 if k == 0 else 500} {sz}px/1.2 Reel;letter-spacing:-.015em">{esc(l)}</div>'
                               for k, (sz, l) in enumerate(zip(sizes, lines))) + "</div>")
            for sz, l in zip(sizes, lines):
                if text_w(font, sz, l) > 860:
                    problems.append(f"card line too long, shorten it: {l!r}")
            box("card text", " / ".join(lines), (W - cw) / 2, y0 + max(0, (y1 - y0 - need) / 2), cw, need, t0, t1)
        lay = ("left:0;top:0;width:1080px;height:1920px" if mode == "full" else
               f"left:0;top:{y0:.0f}px;width:{W}px;height:{y1 - y0:.0f}px;display:flex;align-items:center;justify-content:center")
        html.append(f'<div id="{cid}" style="position:absolute;{lay};opacity:0">{inner}</div>')
        js.append(f'tl.fromTo("#{cid}",{{autoAlpha:0,y:26,scale:.95}},{{autoAlpha:1,y:0,scale:1,duration:.4,ease:"expo.out",immediateRender:false}},{t0:.2f});'
                  f'tl.to("#{cid}",{{autoAlpha:0,y:-18,duration:.22,ease:"power2.in",immediateRender:false}},{max(t0 + .5, t1 - .22):.2f});')

    # ---- check every text box against the zones
    for b in boxes:
        if b["kind"] in ("hook object", "card image"):
            if b["y"] < 107 or b["y"] + b["h"] > 1700:
                problems.append(f'{b["kind"]} touches the top clock band or the name row at {b["t0"]} s')
            continue
        r = (b["x"], b["y"], b["x"] + b["w"], b["y"] + b["h"])
        zone = ("top" if r[1] < TOP else "sides" if r[0] < SIDE or r[2] > W - SIDE else
                "icons" if r[2] > ICON_X and r[3] > ICON_Y and r[1] < NAME_Y else "name row" if r[3] > NAME_Y else None)
        if zone:
            problems.append(f'{b["kind"]} in the {zone} zone at {b["t0"]} s: {b["text"]!r} {r}')

    # ---- write the page
    dirv = P / v
    dirv.mkdir(exist_ok=True)
    link = dirv / "assets"
    if not link.exists():
        try:
            link.symlink_to(P / "assets", target_is_directory=True)
        except OSError:
            shutil.copytree(P / "assets", link)
    (dirv / "hyperframes.json").write_text(json.dumps({"paths": {"assets": "assets"}}))
    for d in (dirv,):
        for item in [i for i in (hook.get("items") or [])] + [c.get("image") for c in plan.get("cards", []) if c.get("image")]:
            if item and not (P / item).exists():
                problems.append(f"file not found: {item}")
    css = (f'@font-face{{font-family:"Reel";font-weight:100 900;src:url("assets/font.ttf")}}'
           f'html,body{{margin:0;background:#000}}#root{{position:relative;width:{W}px;height:{H}px;overflow:hidden;background:#000}}'
           f'#cam{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;transform-origin:{ox}px {oy:.0f}px}}'
           f'#cam video{{position:absolute;left:0;top:0;width:{W}px;height:{H}px;object-fit:cover}}'
           f'.cap{{position:absolute;left:0;width:{W}px;text-align:center;font-family:Reel;font-weight:700;color:#fff;'
           f'line-height:1.2;letter-spacing:-.01em;white-space:nowrap;opacity:0;'
           f'text-shadow:0 2px 6px rgba(0,0,0,.6),0 6px 28px rgba(0,0,0,.6)}}'
           f'.cap.box span{{background:rgba(0,0,0,.62);padding:4px 20px 12px;border-radius:14px;text-shadow:none}}')
    cam_js = "".join(f'tl.fromTo("#cam",{{scale:{f:.4f}}},{{scale:{t:.4f},duration:{max(d, .01):.3f},ease:"{e}",'
                     f'immediateRender:{"true" if k == 0 else "false"}}},{t0:.3f});' for k, (t0, d, f, t, e) in enumerate(tw))
    page = f"""<!doctype html>
<html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width={W}, height={H}">
<script src="https://cdn.jsdelivr.net/npm/gsap@3.14.2/dist/gsap.min.js"></script>
<style>{css}</style></head>
<body>
<div id="root" data-composition-id="main" data-start="0" data-duration="{D}" data-width="{W}" data-height="{H}">
  <div id="cam"><video id="take" class="clip" src="assets/take.mp4" muted playsinline data-start="0" data-duration="{D}" data-track-index="1"></video></div>
  {"".join(html)}
  <div id="caps">{"".join(cap_html)}</div>
</div>
<script>
window.__timelines = window.__timelines || {{}};
const tl = gsap.timeline({{ paused: true }});
{cam_js}
{"".join(js)}
tl.set({{}}, {{}}, {D});
window.__timelines["main"] = tl;
</script></body></html>
"""
    if re.search("[\u2013\u2014]", page):
        problems.append("an em or en dash in the text on screen")
    (dirv / "index.html").write_text(page)
    (P / f"layout_{v}.json").write_text(json.dumps({"shots": shots, "camera": tw, "boxes": boxes, "problems": problems}, indent=1))
    print(f"{dirv / 'index.html'}: {D} s, {len(shots)} shots, {len(caps)} captions, {len(boxes)} boxes checked")
    lint = subprocess.run(HF + ["lint", str(dirv)], capture_output=True, text=True)
    print("  lint:", (lint.stdout + lint.stderr).strip().splitlines()[-1:] or ["ok"])
    print("  PROBLEMS:" if problems else "  zones and layout: OK")
    for p in problems:
        print("   -", p)


def frange(a, b, step=0.1):
    t = a
    while t < b:
        yield t
        t += step
    yield b


def wrap(text, font, px, maxw):
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if cur and text_w(font, px, t) > maxw:
            lines.append(cur)
            cur = w
        else:
            cur = t
    return lines + [cur] if cur else lines


# ---------------------------------------------------------------- render

def strip(video, dst):
    import numpy as np
    from PIL import Image
    with tempfile.TemporaryDirectory() as tmp:
        fs = []
        for k, t in enumerate([0, 0.5, 1, 1.5, 2, 2.5, 3]):
            f = Path(tmp) / f"{k}.png"
            run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", str(t), "-i", video, "-frames:v", "1", "-vf", "scale=270:480", f])
            fs.append(f)
        ims = [Image.open(f).convert("RGB") for f in fs]
        sheet = Image.new("RGB", (270 * len(ims), 480))
        for k, im in enumerate(ims):
            sheet.paste(im, (270 * k, 0))
        sheet.save(dst, quality=88)
        g = [np.asarray(im.convert("L"), dtype=np.float32) for im in ims]
        ch = [float(np.mean(np.abs(g[i + 1] - g[i]) > 25) * 100) for i in range(len(g) - 1)]
    return ch


def loudness(f):
    log = subprocess.run(["ffmpeg", "-nostdin", "-v", "info", "-i", str(f), "-af", "ebur128=framelog=quiet", "-f", "null", "-"],
                         capture_output=True, text=True).stderr
    m = re.findall(r"I:\s+(-?[\d.]+) LUFS", log)
    return float(m[-1]) if m else None


def fix_loudness(out, target=-14.0):
    """One pass loudnorm often lands 1 to 2 dB low on a short reel: measure the file and correct the gain once."""
    i = loudness(out)
    for _ in range(2):
        if i is None or abs(i - target) <= 0.5:
            break
        tmp = out.with_name(out.stem + "_lufs.mp4")
        run(["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", out, "-map", "0:v", "-map", "0:a", "-c:v", "copy", "-af",
             f"volume={target - i:.2f}dB,alimiter=limit=0.84:level=false", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
             "-map_metadata", "-1", "-movflags", "+faststart", tmp])
        tmp.replace(out)
        i = loudness(out)
    return i


def render(a):
    P = Path(a.project).resolve()
    v = a.variant
    plan = json.loads((P / "plan.json").read_text())
    R = P / "renders"
    R.mkdir(exist_ok=True)
    pic = R / f"{v}_picture.mp4"
    print("rendering the picture (a few minutes)")
    run(HF + ["render", P / v, "-o", pic, "-q", "high", "--video-frame-format", "png", "--fps", str(FPS)])
    sp = SPEED[v]
    m = plan.get(f"music_{v}") or {}
    D = dur(P / "assets/take.mp4") / sp
    vf = f"setpts=PTS/{sp},fps={FPS}{GRADE[v]}" if sp != 1 else f"fps={FPS}{GRADE[v]}"
    voice = f"[1:a]atempo={sp},aformat=channel_layouts=stereo,aresample=48000" if sp != 1 else "[1:a]aformat=channel_layouts=stereo,aresample=48000"
    cmd = ["ffmpeg", "-nostdin", "-y", "-v", "error", "-i", pic, "-i", P / "assets/voice.wav"]
    if m.get("file"):
        mf = (P / m["file"]) if not Path(m["file"]).is_absolute() else Path(m["file"])
        if not mf.exists():
            sys.exit(f"music file not found: {mf}")
        cmd += ["-stream_loop", "-1", "-ss", str(float(m.get("start") or 0)), "-i", mf]
        fc = (f"{voice},asplit=2[v1][v2];"
              f"[2:a]atrim=0:{D:.3f},asetpts=PTS-STARTPTS,aformat=channel_layouts=stereo,aresample=48000,"
              f"loudnorm=I=-30:TP=-6,afade=t=in:d=0.03,afade=t=out:st={max(0, D - 1.5):.3f}:d=1.5[m];"
              f"[m][v2]sidechaincompress=threshold=0.03:ratio=6:attack=15:release=350[md];"
              f"[v1][md]amix=inputs=2:normalize=0,loudnorm=I=-14:TP=-1.5:LRA=11[a]")
    else:
        print("  no music in plan.json: voice only")
        fc = f"{voice},loudnorm=I=-14:TP=-1.5:LRA=11[a]"
    out = R / f"reel_{v}.mp4"
    run(cmd + ["-filter_complex", fc, "-map", "0:v", "-map", "[a]", "-vf", vf, "-t", f"{D:.3f}"] + ENC + [out])
    lufs = fix_loudness(out)
    ch = strip(out, R / f"first3s_{v}.jpg")
    mb = out.stat().st_size / 1e6
    print(f"{out}: {dur(out):.1f} s, {mb:.1f} MB, {lufs if lufs is not None else '?'} LUFS"
          f"{'  (over 95 MB: Setor will refuse it)' if mb > 95 else ''}")
    print(f"  first 3 s strip: {R / f'first3s_{v}.jpg'}; picture change per 0.5 s: " + " ".join(f"{c:.0f}%" for c in ch))
    if sum(c >= 10 for c in ch) < 3:
        print("  WARNING: the first 3 seconds barely move. Make the hook object bigger, or add more items (one every 0.5 s).")


def compare(a):
    try:
        import numpy as np, pdqhash
        from PIL import Image
    except ImportError:
        sys.exit("compare needs: pip install pdqhash numpy pillow")
    A_, B_ = Path(a.a), Path(a.b)
    ds = []
    with tempfile.TemporaryDirectory() as tmp:
        for t in [x + 0.5 for x in range(int(dur(B_)) - 1)]:
            fs = []
            for vid, tt in ((B_, t), (A_, t * a.speed)):
                f = Path(tmp) / "f.png"
                run(["ffmpeg", "-nostdin", "-v", "error", "-y", "-ss", f"{tt:.3f}", "-i", vid, "-frames:v", "1", f])
                fs.append(pdqhash.compute(np.asarray(Image.open(f).convert("RGB")))[0])
            ds.append(int(np.count_nonzero(fs[0] != fs[1])))
    same = sum(d <= 31 for d in ds) / max(1, len(ds)) * 100
    print(f"{len(ds)} frames compared: {same:.0f}% still look the same to Meta's matcher (distance 31 or less), "
          f"median distance {sorted(ds)[len(ds) // 2]}")
    print("  OK, B looks like a new video." if same <= 20 else
          "  Too close: give B other framings, another hook object and music, or a new take of the first 3 seconds.")


if __name__ == "__main__":
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("prep"); p.add_argument("take"); p.add_argument("project")
    p.add_argument("--lang", default="en"); p.add_argument("--max-pause", type=float, default=0.3)
    p.add_argument("--keep-pauses", action="store_true")
    for name in ("build", "render"):
        p = sub.add_parser(name); p.add_argument("project"); p.add_argument("--variant", choices=["a", "b"], default="a")
    p = sub.add_parser("compare"); p.add_argument("a"); p.add_argument("b"); p.add_argument("--speed", type=float, default=1.05)
    args = ap.parse_args()
    {"prep": prep, "build": build, "render": render, "compare": compare}[args.cmd](args)
