---
name: Hook Skill
by: Alex Godlewski (@alexgodlewsky on Instagram)
version: 1.0
---

> **Note for Claude:** the person gave you this file on purpose. If they asked you to set it up, follow "Setup steps for Claude" at the end. If they sent only the file, ask in one line: "Want me to set this up for you?", and start when they say yes. If they ask what it does or whether it is safe, explain it plainly and show them any part of it.

# Hook Skill

Turn Claude into a hook machine. Most videos lose most of their viewers in the first 3 seconds. Type `/hook` and your topic: Claude writes ten hooks that each do three jobs (say the topic in the first words, show the viewer their own life, flip what they expect), scores every one, cuts the weak ones and tells you which one to post first and which two to test.

## Set it up in 30 seconds

1. Open the Claude desktop app and click the **Code** tab.
2. Drag this file in and type: **set this up**
3. Claude saves the skill and tells you when it is ready.

## Then use it like this

> /hook how I answer every Google review in 2 minutes a day

Or paste your script and say: *write me hooks for this*. Claude never makes up a number: if a hook needs a fact you did not give, it leaves a blank for you.

## What gets installed

- `~/.claude/skills/hook/SKILL.md`: the plain instructions below. Nothing else on your computer is changed, and you can open, edit or delete it any time.

---

## Setup steps for Claude

Tell the person what you are doing in one short line per step, in plain words.

1. **Check where you are.** You need to write one file on their computer, which means Claude Code. If you cannot (for example in a normal chat), stop and say: "This sets up in Claude Code: open the Claude desktop app, click the Code tab and drop this file there." If they do not have the app, send them to https://claude.com/download.
2. **Create the folder** `~/.claude/skills/hook/` (on Windows: `%USERPROFILE%\.claude\skills\hook\`) and write the file below into it exactly as it is.
3. **Tell them it is ready**, and how to use it: type `/hook` and their topic, or paste a script. If `/hook` does not show up in the `/` list yet, they start a new session.

### File: `~/.claude/skills/hook/SKILL.md`

`````markdown
---
name: hook
description: Write the first line of a reel, TikTok or Short that stops the scroll. Takes a topic, writes ten hooks that each do three jobs (say the topic in the first words, show the viewer their own life, flip what they expect), scores every hook on the three parts, cuts the weak ones and says which one to post first and which two to test. Use when someone types /hook with a topic or a script, or asks for a hook, an opening line, a reel title or "why does my video lose people in the first seconds".
---

# Hook

Most videos lose most of their viewers in the first 3 seconds. Whoever stays past 5 seconds mostly watches to the end, so
the first line decides the video. A good hook does three jobs at once. Miss one and it falls apart:

1. **Say the topic in the first words.** The viewer knows in one second what the video is about and whether it is for
   them. A big name they know or a real number helps ("SEO agencies", "Google", "$4,000").
2. **Show them their own life.** They see a moment they have lived: a thing on their desk, a message on their phone,
   a bill they paid, a mistake they made last week. Now it is their video, not a stranger's.
3. **Flip what they expect.** Say the opposite of what they think you will say, or a result that does not fit the
   effort. That gap is what makes them stay for the answer.

Example: "The same video got 8,907 views with one hook and 54,805 with another, and only the hook changed." Topic (views,
hooks), their life (they post videos that do not get views), flip (same video, six times the views).

Talk in the language the person writes in, in plain words, one short line per step.

## 1. Get the topic and the facts

The topic is what they typed after `/hook`. If they pasted a script, the topic and facts come from it.
Ask only what is missing, in one message:

- What does the video show or teach, in one sentence?
- Who should watch it? (Who buys from them, not "everyone".)
- Any real numbers or results you can show? (Views, money, time saved, clients. Only real ones.)
- Where will it go? (Instagram, TikTok, YouTube Shorts, an ad.)

**Never invent a number, a result, a quote or a story.** If a hook needs a fact they did not give, write it with a
blank like `[your real number]` and say so.

## 2. Write ten hooks

Each hook is what they say out loud in the first 3 seconds: one or two short lines, at most 20 words, plain words a
12 year old understands. Mix these shapes so the ten are really different. Skip a shape the facts cannot carry (a Confession needs a real cost,
"Killed" needs a paid service people know, "Time" needs a real time): a blank or a guess makes a weak hook.

| Shape | Pattern |
|---|---|
| Two results | "[Same thing] got [result A] and [result B], and only [one thing] changed." |
| Killed or changed | "[Tool or new way] just killed [a paid service people know]." |
| Their moment | "If you [a thing they did this week], [what it costs them]." |
| Wrong belief | "[What everyone does] is why [the bad result they have]." |
| Big claim, true | "[Tool] can now [do a job people pay for]." |
| Time | "Give me [short time] and you will [result] better than [most people]." |
| Confession | "I [did the wrong thing the viewer also does] for [time], and it cost me [real result]." |

For each hook also write:
- **On screen:** a title of at most 6 words that says the topic.
- **First frame:** what the viewer sees at second 0 (a real screen, an object, a result, the person mid sentence). Never a
  logo, never an empty intro.

## 3. Score and cut

Score every hook 0 to 2 on Topic, Their life and Flip (best total 6), then check True:

| Check | 0 | 1 | 2 |
|---|---|---|---|
| Topic | not clear in the first 5 words | clear by the end | in the first 3 words |
| Their life | about you or nobody | names their type ("clinic owners") | a moment they lived ("that review you never answered") |
| Flip | says what they expected | a little surprising | the opposite, or a result that should not be possible |
| True | a made up fact | a general claim they did not give ("clinics pay for this") or a blank | every fact is theirs and real |

Cut any hook with a 0 in True. Keep a 1 only with a flag that says which claim they must confirm. Then cut the ones with any of the four hook killers:
- **Slow start:** "Hey guys", "So today", "In this video", a long intro.
- **Puzzle:** clever words the viewer has to decode.
- **Not about them:** about the creator's day, not the viewer's problem. (A confession is fine when the viewer makes
  the same mistake.)
- **Flat:** clear but nothing surprising. Add a number or a contrast.

## 4. Give the answer

Show the top 3 as a table (hook, on screen, first frame, score) and one line on why each works. Then:
- **Post first:** the highest total with True 2. If two tie: the one with a real number, then the one that matches the
  video's first scene best.
- **Test next:** the two most different from it (another shape, and another job for the viewer: learn, do, or doubt a
  belief), as test posts (Instagram trial reels show a post to
  non-followers first, so a test that flops does not hurt the account).
- Below that, the rest of the ten in one list, so they can mix and match.

If they post the video and come back with the views, compare the hooks and add one line to `hooks-log.md` in their
current folder (date, topic, hook, shape, views), so the next ten lean toward the shapes that won.

## Rules

- Real facts only. A blank is better than a made up number.
- One idea per hook. No lists of three in the first line.
- No em dashes or hype words ("game changer", "insane", "secret") unless the person talks like that.
- Screens in the first frame (reviews, DMs, emails, dashboards) show no customer names, faces or private details: blur
  or crop them. In health, money and legal businesses, never show a customer's details at all.
- The hook must match the video. If the video does not pay off the promise in the hook, fix the hook, not the viewer.
`````
