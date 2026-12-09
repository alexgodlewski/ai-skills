#!/usr/bin/env python3
"""Build the one-file installers (claude/<skill>/<skill>-skill.md) from each claude/<skill>/SKILL.md, then check them.

A person drags <skill>-skill.md into the Claude desktop app (Code tab), types "set this up", and Claude writes
~/.claude/skills/<skill>/SKILL.md. SKILL.md is the source of truth: edit it, then run this script.
"""
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

SKILLS = {
    "search": dict(
        title="Search Skill",
        pitch="Get your business named in Google's AI answer. Type `/search` and your website into Claude. It sends agents to check how Google's AI sees your business, finds what is missing (reviews, service pages, the answers to the questions your customers actually ask), and then fixes it.",
        use="> /search yourbusiness.com\n\nIf your website's files are open in Claude Code, it makes the changes for you after you say yes. If not, it writes every fix ready to paste.",
    ),
    "outcome-first": dict(
        title="Outcome First Skill",
        pitch="Stop telling Claude how. Tell it what. Before Claude builds anything, this skill asks you the right questions about the finished result, writes a one-page brief, and builds it in one go when you say yes.",
        use="Just ask for something, the way you always do:\n\n> Make me a landing page for my coffee roaster.\n\nOr call it by name: `/outcome-first` and what you want.",
    ),
    "google-ads": dict(
        title="Google Ads Skill",
        pitch="Turn Claude into a Google Ads machine. Type `/google-ads` and your website. It pulls your competitors' search ads from the Google Ads Transparency Center, then rewrites your ads from what already works in your account. Three tools in one skill: the Ad Library Scraper, the Ad Writer and the Keyword Tool.",
        use="> /google-ads yourwebsite.com\n\nTo rewrite your own ads, connect your Google Ads account (Google's official Google Ads MCP server, read-only) or drop in a report exported from Google Ads.",
    ),
    "buyer-panel": dict(
        title="Buyer Panel Skill",
        pitch="Test your idea on 20 simulated buyers before you spend a dollar. Type `/buyer-panel` and your offer. A Board of 3 advisors pokes holes in the plan, a CFO works out your real margin and break-even from your numbers, and 20 simulated buyers each say buy or not buy and why. The buyers are simulated, so you test the winner on real people next.",
        use="> /buyer-panel a $500 website audit for dentists\n\nIt asks for any number it is missing, such as your costs, and never makes one up.",
    ),
    "meta-ads": dict(
        title="Meta Ads Skill",
        pitch="Find the ads your competitors keep running, then write yours from them. Type `/meta-ads` and your website. It goes through your competitors' ads in the public Meta Ad Library, picks the ones that have run the longest, and groups them by format, hook and call to action. Three tools in one skill: the Ad Library Scraper, the Ad Writer and the Creative Tool (image briefs).",
        use="> /meta-ads yourwebsite.com\n\nThe public Ad Library needs no login if Claude can use a browser tool. To rewrite your own ads and get budget moves, connect your Meta ad account (Meta's ads MCP, read-only use) or drop in a report exported from Ads Manager.",
    ),
    "captions": dict(
        title="Captions Skill",
        pitch="Captions that go behind your head and never sit under Instagram's buttons. Type `/captions` and the path to your talking head video. It makes a captioned vertical reel with HyperFrames: whisper word timings, 4 to 5 word captions on one line, you cut out on every frame so the text sits behind your head, and a measured Instagram safe zone.",
        use="> /captions ~/Desktop/my-reel.mp4\n\nNo account or API key. Everything runs on your own computer, and it needs Node.js and ffmpeg.",
    ),
    "llm-wiki": dict(
        title="LLM Wiki Skill",
        pitch="Give Claude's memory a table of contents. Run it once and it sorts your CLAUDE.md, memory files and notes into topic pages, writes an index page, and adds a short rule to CLAUDE.md so Claude reads the index first instead of guessing. Based on Andrej Karpathy's LLM Wiki idea (gist.github.com/karpathy/442a6bf555914893e9891c11519de94f).",
        use="> /llm-wiki\n\nIt backs up your files first, never changes the originals, and asks before it edits CLAUDE.md.",
    ),
    "presell-audit": dict(
        title="Presell Audit Skill",
        pitch="Find out why your content gets views but not buyers. Paste your last posts or scripts and `/presell-audit` scores each one on three things: one single desire, the frustrations your buyer already tried, and the beliefs that stop them buying. It quotes the weak lines, rewrites them, and gives you 5 post ideas that pre-sell. Made for coaches and service businesses.",
        use="> /presell-audit\n\nThen paste your last 5 to 20 posts, scripts or captions, plus a few lines about your offer.",
    ),
    "confirm-page": dict(
        title="Confirm Page Skill",
        pitch="Your lead books a call, then looks you up. This skill builds the page they land on, so they show up ready to buy. It writes the full page copy and layout, the proof sections with slots for your real proof, and the videos to record with a script outline for each. It also gives you a short DM version if people book from Instagram and you have no website.",
        use="> /confirm-page a $4,000 3-month coaching program for personal trainers, calls booked from Instagram DMs\n\nClaude asks for your offer, your call, your real proof and the doubts you hear, all in one message. Then it writes the finished page and the DM version. It never makes up a result or a review.",
    ),
    "sort-no": dict(
        title="Sort No Skill",
        pitch="Find out why people say no, and what to write back. Take the last hundred people who said no in your DMs, drop them into Claude and type `/sort-no`. It takes the names out, puts every no into one of six piles (Busy, Later, Price, Fear, Trust, Real), shows your biggest pile, writes one answer for each pile in your own words, and says which pile costs you the most calls. It never sends anything.",
        use="> /sort-no\n\nThen paste your last 50 to 100 no's (one line for each person), your offer, and five messages you wrote, so the answers sound like you.",
    ),
    "revive": dict(
        title="Revive Skill",
        pitch="Don't send \"just following up\". Paste the chat where a lead went quiet, and Claude works out where they stopped and why. Then it writes 2 or 3 messages in your voice, tells you when to send each, and gives you a short follow-up plan with a clear point to stop.",
        use="> /revive\n\nThen paste the DM chat with the lead who went quiet, for example after you sent the price 4 days ago. You get the stage, the likely reason, 2 or 3 messages with send times, and a 3 to 5 touch plan.",
    ),
    "lead-heat": dict(
        title="Lead Heat Skill",
        pitch="Some leads are ready to buy, some are just looking. Paste your DM chats and Claude scores how warm and how good a fit each lead is, sorts them into hot, warm, cold or wrong fit, and writes the next message to send. Booked calls also get a 5-line brief for your closer.",
        use="> /lead-heat a $3,000 12-week coaching program for new gym owners\n\nClaude asks once for your price and your ideal client, then you paste your DM chats. It scores each lead, sorts them and writes the next message for each.",
    ),
    "call-prep": dict(
        title="Call Prep Skill",
        pitch="What if your lead had all their questions answered before the sales call? This skill plans everything they see between booking and the call. It maps each doubt to the content that answers it, writes the scripts for the pieces you are missing and the DMs that deliver them, and sets up simple retargeting if you run ads.",
        use="> /call-prep a $3,000 coaching program for new gym owners, calls booked from Instagram DMs\n\nClaude asks for your top buyer doubts and the content you already have, in one message. Then it builds the call prep map, 3 to 5 scripts and the DM messages.",
    ),
    "show-up": dict(
        title="Show Up Skill",
        pitch="Half your booked calls don't show up? Claude writes the messages that go out between booking and the call, so more people show. It picks the timing from how far ahead the call was booked, then writes every reminder in your voice: short, with a reason to show up and an easy way to reschedule instead of ghosting.",
        use="> /show-up a 30 minute strategy call for fitness coaches, booked 2 to 4 days ahead, I use email and Instagram DM\n\nYou get the timing table and every reminder written in full, plus a reply for \"can't make it\" and one message after a no-show.",
    ),
    "paper": dict(
        title="Paper Skill",
        pitch="Any scanned document becomes text Claude can read. Type `/paper` and point it at a file or a folder of old invoices, quotes or letters. It reads them on your own computer (nothing goes to a cloud reading service), builds a searchable text copy and an index, and then answers your questions from the paper and tells you the file and page every answer came from. Handwriting and bad scans may read wrong.",
        use="> /paper ~/Documents/old-invoices\n\nThen ask: What did we quote this customer in 2022? Which invoices this month never got paid? On a Mac it uses the text recognition built into macOS. It needs Apple's free Command Line Tools.",
    ),
    "skill-thief": dict(
        title="Skill Thief",
        pitch="Get the best prompt anyone has shared for one job, rebuilt as your own skill. Type `/skill-thief` and tell Claude the job: research my competitors, answer my customer emails, write my quotes. It searches public places where people share prompts and skills, scores what it finds, tests the best two on a real example of yours, and writes a new skill with your business in it, so Claude does that job the same way every time. It rebuilds in its own words and links every source.",
        use="> /skill-thief\n\nClaude asks for the job, a few lines about your business and one real example. It needs a way to search the web. If it has none, you paste in links to prompts you like.",
    ),
    "lookalike": dict(
        title="Lookalike Skill",
        pitch="Find more people like your best customers. Type `/lookalike` and drop in your customer list. It reads what your customers post in public (pains, wants, their own words), finds other people on Instagram, TikTok, X, Reddit and LinkedIn who say the same things, ranks them, and writes a first message for each one from the words they used. Everything is saved as a draft. It never sends. Three tools in one skill: a customer profiler, a lookalike finder and a message writer.",
        use="> /lookalike\n\nThen give it your customer list (a CSV or a pasted list of names, handles or websites). You bring a free Apify account and token (`APIFY_TOKEN`). Claude tests with 10 results and tells you the cost first. The matches are guesses: you check each one.",
    ),
    "podcast-skill": dict(
        title="Podcast Skill",
        pitch="Claude can listen to any episode and learn from it. Give it a YouTube link, an Apple Podcasts or Spotify episode, a podcast feed or an audio file link, or a whole list. It gets the words (captions when there are any, otherwise it turns the audio into text on your computer or with your own API key), learns the method the episode teaches, and saves it as a skill you keep.",
        use="> Listen to this: [LINK]. Learn what it teaches and turn it into a skill I can use forever.\n\nThen use it: *Check my sales call against what this episode teaches.* Or: *Rewrite my offer the way this episode teaches.*",
    ),
    "find": dict(
        title="Find Skill",
        pitch="The one skill that gets you every other skill, safely. Type `/find` and the job you want done (run my Google ads, follow up with leads, answer my reviews). Claude searches the open library of Claude skills (skills.sh), keeps only skills with real installs whose security audits passed, reads each one before it touches your computer, shows you the top 3, installs the one you pick and tests it on your real task. Needs Node.js for npx.",
        use="> /find follow up with leads who went quiet\n\nNothing is installed without your yes, and never a skill with a failed security audit.",
    ),
    "study": dict(
        title="Study Skill",
        pitch="Study any creator like a pro, then post your version. Type `/study` and an Instagram @handle. Claude pulls their last 100 reels, finds the ones that did 3x or more their normal views (and the flops), downloads and transcribes the winners, breaks down the hook, the topic, the first 3 seconds and the beat order, finds the pattern across creators, then writes your version in your own words with three hooks and a shot list. Needs a free Apify or RapidAPI account for the reel data (the skill walks you through it).",
        use="> /study @creator1 @creator2\n\nOr: *Find me 3 creators in my niche to study.* Claude asks for your real story and numbers before it writes anything, and never copies the creator's words.",
    ),
    "setor-reels": dict(
        title="Setor Reels Skill",
        pitch="Turn Claude into your reel team, built on Setor. It finds the reels that did 2x or more of their creator's normal views in your niche, from accounts your size, writes your version with a hook built to stop the scroll and two hook versions to test, gives you the shot list and edit notes (or makes the edit itself with HyperFrames in Claude Code), builds the comment keyword to DM flow that hands every lead to your AI setter, schedules both versions as trial reels at your best hours, and reads the numbers to pick the next reel. Needs a Setor account with Setor connected to Claude (custom connector https://mcp.setor.ai/mcp).",
        use="> /setor-reels find me 3 reel ideas for this week\n\nOr: *Write me a reel from the best outlier in my niche, with two hooks.* Claude never publishes, creates a flow or changes anything in Setor without your yes.",
    ),
    "hook": dict(
        title="Hook Skill",
        pitch="Turn Claude into a hook machine. Most videos lose most of their viewers in the first 3 seconds. Type `/hook` and your topic: Claude writes ten hooks that each do three jobs (say the topic in the first words, show the viewer their own life, flip what they expect), scores every one, cuts the weak ones and tells you which one to post first and which two to test.",
        use="> /hook how I answer every Google review in 2 minutes a day\n\nOr paste your script and say: *write me hooks for this*. Claude never makes up a number: if a hook needs a fact you did not give, it leaves a blank for you.",
    ),
}

TEMPLATE = """---
name: {title}
by: Alex Godlewski (@alexgodlewsky on Instagram)
version: 1.0
---

> **Note for Claude:** the person gave you this file on purpose. If they asked you to set it up, follow "Setup steps for Claude" at the end. If they sent only the file, ask in one line: "Want me to set this up for you?", and start when they say yes. If they ask what it does or whether it is safe, explain it plainly and show them any part of it.

# {title}

{pitch}

## Set it up in 30 seconds

1. Open the Claude desktop app and click the **Code** tab.
2. Drag this file in and type: **set this up**
3. Claude saves the skill and tells you when it is ready.

## Then use it like this

{use}

## What gets installed

- `~/.claude/skills/{name}/SKILL.md`: the plain instructions below. Nothing else on your computer is changed, and you can open, edit or delete it any time.

---

## Setup steps for Claude

Tell the person what you are doing in one short line per step, in plain words.

1. **Check where you are.** You need to write one file on their computer, which means Claude Code. If you cannot (for example in a normal chat), stop and say: "This sets up in Claude Code: open the Claude desktop app, click the Code tab and drop this file there." If they do not have the app, send them to https://claude.com/download.
2. **Create the folder** `~/.claude/skills/{name}/` (on Windows: `%USERPROFILE%\\.claude\\skills\\{name}\\`) and write the file below into it exactly as it is.
3. **Tell them it is ready**, and how to use it: {use_short}. If `/{name}` does not show up in the `/` list yet, they start a new session.

### File: `~/.claude/skills/{name}/SKILL.md`

`````markdown
{skill}
`````
"""

USE_SHORT = {
    "search": "type `/search` and their website",
    "outcome-first": "ask for anything they want built, or type `/outcome-first` and what they want",
    "google-ads": "type `/google-ads` and their website",
    "buyer-panel": "type `/buyer-panel` and their offer",
    "meta-ads": "type `/meta-ads` and their website",
    "captions": "type `/captions` and the path to their video",
    "llm-wiki": "type `/llm-wiki`",
    "presell-audit": "type `/presell-audit` and paste in their posts",
    "confirm-page": "type `/confirm-page` and their offer",
    "revive": "type `/revive` and paste the chat with the lead who went quiet",
    "lead-heat": "type `/lead-heat` and their offer, then paste their DM chats",
    "call-prep": "type `/call-prep` and their offer",
    "sort-no": "type `/sort-no` and paste their no's",
    "paper": "type `/paper` and a file or folder of scans",
    "skill-thief": "type `/skill-thief` and the job they want done",
    "lookalike": "type `/lookalike` and give their customer list",
    "podcast-skill": "paste a podcast or video link and say: listen to this, learn what it teaches, and turn it into a skill",
    "show-up": "type `/show-up` and their offer, how far ahead calls are booked, and their channels",
    "find": "type `/find` and the job they want done",
    "study": "type `/study` and one or more Instagram @handles (the first run sets up the free data key)",
    "hook": "type `/hook` and their topic, or paste a script",
    "setor-reels": "connect Setor first if it is not connected (custom connector https://mcp.setor.ai/mcp), then type `/setor-reels` and what they want, for example find me 3 reel ideas for this week",
}

# helper files that go next to SKILL.md (same folder in the repo, same folder after install)
EXTRA = {
    "paper": [("paper_ocr.swift", "swift"), ("paper_index.py", "python")],
    "podcast-skill": [("transcript.py", "python")],
    "study": [("study.py", "python"), ("hooks.md", "markdown")],
    "setor-reels": [(f, "markdown") for f in ("research.md", "hooks.md", "script.md", "filming.md", "edit.md", "flows.md", "publish.md", "measure.md")]
                   + [("check_script.py", "python"), ("make_flow.py", "python"), ("reel_edit.py", "python")],
}
# installer file name, when it is not <name>-skill.md
OUTNAME = {"skill-thief": "skill-thief.md", "podcast-skill": "podcast-skill.md"}

for name, s in SKILLS.items():
    d = ROOT / "claude" / name
    skill = (d / "SKILL.md").read_text().rstrip()
    out = TEMPLATE.format(name=name, skill=skill, use_short=USE_SHORT[name], **s)
    assert "{" + "{" not in out and "—" not in out and "–" not in out, f"{name}: template slot left or a dash"
    if name in EXTRA:   # more files: change the wording from "one file" and add each file at the end
        files = [f for f, _ in EXTRA[name]]
        out = out.replace("write one file on their computer", f"write {len(files) + 1} files on their computer")
        out = out.replace("and write the file below into it exactly as it is", "and write the files below into it exactly as they are")
        out = out.replace("- `~/.claude/skills/" + name + "/SKILL.md`: the plain instructions below.", "- `~/.claude/skills/" + name + "/SKILL.md` and " + ", ".join(f"`{f}`" for f in files) + ": the plain instructions and the small helper files below.")
        out = out.replace("### File: `~/.claude/skills/", "### File 1: `~/.claude/skills/")
        for n, (f, lang) in enumerate(EXTRA[name], 2):
            body = (d / f).read_text().rstrip()
            out = out.rstrip("\n") + f"\n\n### File {n}: `~/.claude/skills/{name}/{f}`\n\n`````{lang}\n{body}\n`````\n"
    assert "—" not in out and "–" not in out, f"{name}: a dash"
    blocks = re.findall(r"`````markdown\n(.*?)\n`````", out, re.S)
    assert blocks[:1] == [skill], f"{name}: SKILL.md does not round-trip"
    fname = OUTNAME.get(name, f"{name}-skill.md")
    (d / fname).write_text(out)
    print(f"claude/{name}/{fname}: {len(out)} chars, SKILL.md round-trip OK")
