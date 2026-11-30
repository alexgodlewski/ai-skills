# Filming and editing

The owner films and edits (or their editor does). You give them a shot list they can follow on a phone, edit notes in
plain words, and you check what they send back. All sizes below are for a 1080 x 1920 vertical video.

## Recording

- **Phone, vertical, main camera**, 4K or 1080p at 30 fps, at eye level, about an arm and a half away. Look into the lens.
- **Sound matters more than the picture:** a small clip-on mic, or the phone close, in a quiet room with soft things in
  it (no echo).
- **Light:** a window in front of them and a bit to the side, or one soft lamp. No strong light behind them.
- **The room:** their real office or living room, tidy, with some depth behind them. Real looks better than perfect.
- **Framing:** head and shoulders, the top of the head about 15% down from the top of the frame, and space above the
  head or beside it for the hook object.
- **Say each sentence twice**, with a short pause in between, so the editor can keep the better take.
- **Hook A and B:** record both opening lines in the same session, with the same framing.
- Using an AI twin of themselves (an avatar tool)? The same rules apply. Make the whole edit first, then make the
  avatar video only for the shots where they are on camera, so no credits go to scenes that get cut.

## The shot list you write

For every line of the script: the seconds, the spoken words, the shot (them talking, a screen recording, a real photo,
a product, a result), what is on screen (title, number, logo, caption), and the move (cut, zoom in, zoom out). Frame 0
to 3 s gets its own row per half second, because something new must happen every half second (`hooks.md`).

## Instagram safe zones (measured on a real iPhone)

| Zone | Keep out |
|---|---|
| top | nothing readable above y 165 (the top 9%) |
| sides | 48 px on each side |
| right column | from y 1214 down, nothing right of x 911 (like, comment, share buttons) |
| bottom | nothing from y 1688 down (name, caption, music line) |

A caption line that sits below y 1214 must end left of x 911, so keep caption lines under about 740 px wide.

## The edit

- **Something changes every 2 to 3 seconds:** a cut, a new picture, a number landing, a screen scrolling.
- **Cut every pause.** About 0.2 s of silence between sentences, never more than 0.3 s. No breath left in a gap, no
  dead air at the end: the reel ends on the last word.
- **Every talking shot moves.** Cut on the end of a sentence every 3 to 5 seconds and change the framing (100% to about
  115% and back). After a cut, a slow pull out (115% to 100% over about 1.5 s) or a slow push in (100% to about 108%).
  The hook opens with a fast pull out from about 130%. Never a jump in size without a cut, never bouncy or shaking zooms.
- **Show the real thing.** Real screenshots, real app screens, real logos in their own colours, real results, real
  photos. Example numbers say "example". No AI made props pretending to be real, no dark rounded "template" boxes full
  of text. One thing to look at per moment. Never put words on top of a busy picture that has its own text.
- **Cards and labels:** at most 4 lines, text centred in its shape, nothing overlapping by accident, readable on a phone.
- **Captions:** 4 to 5 words on one line, exactly what is said, white, a clean bold sans serif, a soft shadow, no box.
  Under the chin, and moved lower when the shot zooms in, so a caption never touches the face. Use the lines from
  `python3 check_script.py script.txt --captions`.

## Sound

- **The voice on top,** at least 6 dB louder than the music and effects at every moment. Duck the music under the voice.
- **Music by mood:** motivational, storytelling, hopeful, happy or dramatic, matching the reel. Start the song where its
  beat lands right after the hook. A popular song added inside the Instagram app is safer than a song baked into the
  file and posted through Setor, which Instagram can mute.
- **Effects:** only light, literal ones (a pop when a card lands, a click, typing). No booms, whooshes, rain or drama.
- Loudness about -14 LUFS.

## Export

1080 x 1920, H.264, 30 fps, AAC sound, under 95 MB (Setor's limit for publishing).

## Check what they send back

If they share the video (a file you can read, or frames), check:
1. **First 3 s:** frames at 0, 0.5, 1, 1.5, 2, 2.5 and 3 s. Is the hook object big and readable on a phone in every one?
   Does the picture change in most of them? Is the title there on frame 0?
2. **Mute test:** with no sound, does it still make sense?
3. **Eyes closed test:** with only the sound, does it still hold you?
4. **Safe zones:** nothing readable in the zones above.
5. **Captions** never touch the face and match the voice word for word.
6. **The keyword** is said once, clearly, and shown on screen in capitals, the same word as in the caption and the flow.
