# study (for Claude)

**Study any creator like a pro, then post your version.**

Most people copy a viral reel and get nothing, because they copy the words. Type `/study` and an Instagram @handle into Claude. It pulls the creator's last 100 reels, finds the ones that did 3x or more their normal views (and the ones that flopped), downloads and transcribes the winners, and breaks down why they worked: the hook, the topic, what is on screen in the first 3 seconds, and the beat order. Then it writes your version, with your story and your numbers, three hooks to test and a shot list. Same pattern, your story.

**[Download study-skill.md](https://github.com/alexgodlewski/ai-skills/releases/latest/download/study-skill.md)**

## Install (30 seconds)

1. Open the Claude desktop app and click the **Code** tab.
2. Drag `study-skill.md` in and type **set this up**.
3. Type `/study @creator`.

The first run sets up what it needs and tells you each step:

- **The reel data**: a free account on [Apify](https://apify.com) (recommended; its official Instagram Reel Scraper costs about $2.30 per 1,000 reels, and the free plan comes with credit) or on [RapidAPI](https://rapidapi.com) (the "Instagram Looter" API, free Basic plan). You paste one key into a local file.
- **yt-dlp and ffmpeg** to download and cut the videos, and a free local transcriber (mlx-whisper on a Mac with an Apple chip, faster-whisper elsewhere). Nothing is sent anywhere except the data requests and the video downloads.

What you get, in a `study/` folder: a table of every reel with its multiplier, a breakdown of each hit and flop, the creator's pattern (hook templates, winning topics, what to steal and what not), and in `reels/`: your scripts, hooks and shot lists.

The source is right here: [`SKILL.md`](SKILL.md), [`study.py`](study.py), [`hooks.md`](hooks.md).

Made by [Alex Godlewski](https://www.instagram.com/alexgodlewsky/). More skills: [ai-skills](https://github.com/alexgodlewski/ai-skills).
