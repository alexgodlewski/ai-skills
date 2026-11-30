# Editing the reel with HyperFrames (Claude Code only)

When the owner works in Claude Code (the Code tab of the Claude desktop app, or the terminal), you can make the edit
yourself: from their phone take to a finished reel, versions A and B, ready for `publish.md`. In a normal chat you
cannot run it: give them `filming.md` as notes for their own editor instead.

`reel_edit.py` builds the reel as a web page and renders it with HyperFrames (free and open source, it turns HTML into
video). Everything runs on their computer and nothing is uploaded.

## What it needs (check first, tell the owner plainly what is missing)

- Node.js 22 or newer (`node -v`), ffmpeg (`ffmpeg -version`), Python 3.
- `python3 -m pip install --user opencv-python pillow` (and `pdqhash numpy` for the A/B check).
- The first run downloads HyperFrames, a speech model and a face model: a few minutes.
- About 3 minutes of rendering per version of a 40 second reel.

## The steps

**1. The take.** One continuous phone video of the whole script, vertical, filmed as in `filming.md`. Two framing tips
that change what the edit can do:
- For the hook object above the head, leave space: the top of the head at about a third of the frame. With a normal
  selfie framing there is no room, and the hook object fills the screen for the first 2 to 3 seconds instead (that works
  too, the take then starts with a fast pull out).
- On an iPhone, turn off Settings → Camera → Record Video → HDR Video. HDR takes come out washed out after editing
  (prep tries to convert them).

Several takes? Join them in order first (`ffmpeg -f concat`), or edit only the best full take.

**2. Prep.**
```
python3 reel_edit.py prep take.mov reels/2026-12-01_topic/edit            # --lang pl for Polish, any whisper language code
```
It fills the vertical frame, cuts every pause longer than 0.3 s (the speech stays, the dead air goes), writes every word
with its time to `words.json`, finds the face (`face.json`), gets a font, and writes `plan.json`. Read `words.json`
against the script: whisper gets names, brands and numbers wrong. Fix the words, keep the times.

**3. Collect the real things** into `edit/assets/`:
- **Hook items:** 3 or more pictures (or one short video) of the real thing the hook is about: the result screen, the
  app doing the job, real ads, real numbers. A new one shows every half second. Clean pictures: no busy text of their
  own, since the title sits on top.
- **Cards:** a screenshot or photo per beat, or 2 to 4 short lines of text (the first line is the headline).
- **Music:** a song the owner may use (their own, royalty free, or bought). Pick it by mood: motivational,
  storytelling, hopeful, happy or dramatic. Version B gets a different song of the same mood.

Real screenshots, real logos, real results. Example numbers say "example". Never another person's face unless they
are a public creator whose public post the reel talks about.

**4. Fill `plan.json`:**

| Field | What to put |
|---|---|
| `hook_a.title`, `hook_b.title` | the on-screen hook of version A and B, 8 words or fewer (`hooks.md`) |
| `hook_a.items`, `hook_b.items` | the hook pictures, e.g. `["assets/hook1.png", "assets/hook2.png", "assets/hook3.png"]`; B gets different ones |
| `until` | when the hook leaves, 2.5 to 3.5 s, after the first sentence |
| `place` | `auto` (above the head if there is room, else below the chin, else full screen), `above`, `below` or `full` |
| `cards[]` | one per beat: `at_word` / `until_word` (a word from `words.json`, the first one after the hook) or `at` / `until` in seconds, then `image` or `lines`, and `place` |
| `music_a`, `music_b` | `{"file": "assets/song.mp3", "start": 12.5}`: start where the beat lands right after the hook |
| `caption_px` | caption size, 60 by default |

**5. Build both versions.**
```
python3 reel_edit.py build reels/2026-12-01_topic/edit --variant a
python3 reel_edit.py build reels/2026-12-01_topic/edit --variant b
```
It prints the shots, the captions and every PROBLEM: a box in an Instagram zone, a card without room, a line too long,
a missing file, no hook object. Fix every problem in `plan.json` (fewer card lines, another place, a shorter title)
and build again until it says "zones and layout: OK" and lint has 0 errors.

**6. Look before rendering.** `npx --yes hyperframes@0.10.2 snapshot reels/2026-12-01_topic/edit/a --at 0,0.5,1,1.5,2,2.5,3`
plus a time inside every card. Look at each picture: the hook title and object readable on a phone, captions never
on the face, cards not on the face, nothing cut off. Fix and build again if not.

**7. Render.**
```
python3 reel_edit.py render reels/2026-12-01_topic/edit --variant a
python3 reel_edit.py render reels/2026-12-01_topic/edit --variant b
```
It writes `renders/reel_a.mp4` and `renders/reel_b.mp4`, and a strip of the first 3 seconds with how much of the
picture changes every half second. At least 3 of the 6 steps should change 10% or more; if not, the hook is too still
(more items, a bigger object). Over 95 MB is too big for Setor: shorten the reel or lower the quality.

**8. Check A against B.**
```
python3 reel_edit.py compare reels/2026-12-01_topic/edit/renders/reel_a.mp4 reels/2026-12-01_topic/edit/renders/reel_b.mp4
```
20% or fewer frames may look the same to Meta's matcher. More: give B other hook items, another song, or record its
first sentence again.

**9. Show the owner** both files (and the strips), with the frame 0 picture of each, and go to `publish.md`.

## What the script does, so you can explain it

- **Camera:** a new framing (wide, medium, close) on every pause cut, which hides the jump, and on a sentence end every
  3.5 to 6 seconds. Each new shot lands 5% tight and settles; long shots get a slow push in. Frame 0 is a fast pull out.
  While a card is on screen the shot is wide, so the card has room.
- **Captions:** 4 to 5 words, exactly the spoken words, never across a sentence end, never ending on "a", "the", "to",
  "of", "and". Each one sits just under the chin and moves down when the shot zooms in. Over a full screen picture
  they get a dark box.
- **Zones:** every text box is checked against Instagram's zones (nothing readable above y 165, 48 px at the sides,
  the button column on the right from y 1214, the name row from y 1688).
- **Sound:** the voice on top, the music ducked under it, -14 LUFS.
- **File:** H.264 that iPhones and Android phones play smoothly, no hidden metadata.
- **Version B:** its own hook and items, other framings in another order, 5% faster with the voice at the same pitch,
  a slightly different colour, its own music. Instagram sees a new video, not a re-upload.

## The look

Plain on purpose: a white title box, white cards, white captions with a soft shadow, the Figtree font. To change it for
one reel, edit the generated `index.html` (a new build overwrites it). For a lasting change (a brand colour, a font),
change the constants at the top of `reel_edit.py` and the CSS in its `build` step, then build again.
