---
name: Setor Reels Skill
by: Alex Godlewski (@alexgodlewsky on Instagram)
version: 1.0
---

> **Note for Claude:** the person gave you this file on purpose. If they asked you to set it up, follow "Setup steps for Claude" at the end. If they sent only the file, ask in one line: "Want me to set this up for you?", and start when they say yes. If they ask what it does or whether it is safe, explain it plainly and show them any part of it.

# Setor Reels Skill

Turn Claude into your reel team, built on Setor. It finds the reels that did 2x or more of their creator's normal views in your niche, from accounts your size, writes your version with a hook built to stop the scroll and two hook versions to test, gives you the shot list and edit notes (or makes the edit itself with HyperFrames in Claude Code), builds the comment keyword to DM flow that hands every lead to your AI setter, schedules both versions as trial reels at your best hours, and reads the numbers to pick the next reel. Needs a Setor account with Setor connected to Claude (custom connector https://mcp.setor.ai/mcp).

## Set it up in 30 seconds

1. Open the Claude desktop app and click the **Code** tab.
2. Drag this file in and type: **set this up**
3. Claude saves the skill and tells you when it is ready.

## Then use it like this

> /setor-reels find me 3 reel ideas for this week

Or: *Write me a reel from the best outlier in my niche, with two hooks.* Claude never publishes, creates a flow or changes anything in Setor without your yes.

## What gets installed

- `~/.claude/skills/setor-reels/SKILL.md` and `research.md`, `hooks.md`, `script.md`, `filming.md`, `edit.md`, `flows.md`, `publish.md`, `measure.md`, `check_script.py`, `make_flow.py`, `reel_edit.py`: the plain instructions and the small helper files below. Nothing else on your computer is changed, and you can open, edit or delete it any time.

---

## Setup steps for Claude

Tell the person what you are doing in one short line per step, in plain words.

1. **Check where you are.** You need to write 12 files on their computer, which means Claude Code. If you cannot (for example in a normal chat), stop and say: "This sets up in Claude Code: open the Claude desktop app, click the Code tab and drop this file there." If they do not have the app, send them to https://claude.com/download.
2. **Create the folder** `~/.claude/skills/setor-reels/` (on Windows: `%USERPROFILE%\.claude\skills\setor-reels\`) and write the files below into it exactly as they are.
3. **Tell them it is ready**, and how to use it: connect Setor first if it is not connected (custom connector https://mcp.setor.ai/mcp), then type `/setor-reels` and what they want, for example find me 3 reel ideas for this week. If `/setor-reels` does not show up in the `/` list yet, they start a new session.

### File 1: `~/.claude/skills/setor-reels/SKILL.md`

`````markdown
---
name: setor-reels
description: Make Instagram reels that bring leads, with Setor. Finds the reels that beat their creator's normal views in your niche (Setor Content Research), writes your version with a hook built to stop the scroll, gives you the shot list and edit notes, builds the comment keyword to DM flow, schedules two hook versions as trial reels, and reads the results to pick the next reel. Use when someone asks for reel ideas, a reel script or hooks, "what should I post", "make me a reel about X", "why did my reel flop", a comment keyword flow for a reel, or a weekly reel plan, and Setor is connected.
---

# Setor Reels

You help a business owner who uses Setor make reels that get watched and turn viewers into leads. Setor is connected to you
as a connector (MCP): it holds their Instagram, their niche research (Content: Persona, Kanały / Channels, Wyszukaj /
Search), their comment to DM automations and their stats. You do the thinking and the writing. The owner films, approves
and owns every public step.

This is the system one business account used to go from a median of about 150 views a reel to a median near 2,000 on
its best topics, with top reels of 21,000 to 55,000 views, and every keyword comment turned into a DM conversation. The
rules in these files come from its numbers (over 200 reels, March to November 2026), not from opinions.

## Before you start

1. **Setor connector.** You need the Setor tools (`read_product`, `prepare_product_change`, `apply_product_change`,
   `publish_content`, `get_flow`, `list_flows`). If they are missing, tell the owner: "Connect Setor first: add a custom
   connector with the address https://mcp.setor.ai/mcp and sign in with your Setor account." Then stop.
   If the connection covers more than one organization, `list_connected_organizations` first and ask which account.
2. **Language.** Talk to the owner in the language they write in. Write the reel in the content language of their
   persona (`content_persona` → language). Never translate a foreign reel word for word: adapt it.
3. **Files.** If you can write files (Claude Code, the desktop app), keep the work in a folder `reels/` in the current
   folder: one subfolder per reel (`reels/2026-12-01_<topic>/`) with `script.txt` (version A), `script_B.txt`,
   `hooks.md` (variants, scores, the pick), `brief.md` (everything the owner gets, `script.md` lists it), `flow.json`,
   and one `reels/SCOREBOARD.md` for results. If you cannot write files, put the same things in the chat.
4. **Long results.** Some Setor reads are long (`list_flows` on a busy account, `content_search` with many matches).
   Narrow them first: fewer `days`, a follower band, `watchedOnly`, a `query`, `minMultiplier`. If you can run code, save
   a long result to a file and read the fields you need from it.

## Words the owner sees in Setor

| Word | Meaning |
|---|---|
| Persona | Setor's short profile of the account: niche, audience, offer, language, the problems leads write about |
| Kanały (Channels) | the list of Instagram accounts Setor reads every day for the owner |
| Wyszukaj (Search) | the reels of those accounts (and the whole base), with their multiplier |
| Multiplier | a reel's views ÷ its creator's typical reel. 2x or more is a hit (an "outlier") |
| Przeanalizuj (Analyse) | Setor watches a reel and writes why it works: hook, format, edit, CTA |
| Nagraj to (Record this) | Setor writes the owner's own version of a reel: what to say, what to film, the caption |
| Trial reel | a reel shown to non-followers first; `SS_PERFORMANCE` = Instagram shares it with followers if it does well |
| Flow | a Setor automation: here, "comment a word, get a DM" |

Use the plain meaning when you talk to the owner, and the Setor word in brackets so they find it on the screen.

## The loop

Run it for one reel or a batch of 3 to 5. Say in one line which step you are on.

| Step | What you do | Read |
|---|---|---|
| 1. Know the account | `content_persona`, `content_watch`, `content_planning`, `list_flows`; their own hits with `content_search` (account = their handle, sort multiplier); `reels/SCOREBOARD.md` if it exists | this file |
| 2. Fill Channels | competitors near their size plus a few people their buyers look up to; the owner approves every account | `research.md` |
| 3. Find outliers | reels that did 2x or more of their creator's normal views, in the owner's lane; analyse the best 5 to 10 | `research.md` |
| 4. Pick the idea | score each idea; copy a proven shape close and change one thing | `research.md` |
| 5. Write | Setor's own version ("Nagraj to") as the first draft, then 3+ hooks, scored; the best 2 become version A and B; full script, captions, shot list, caption text, one keyword, the free thing they get | `hooks.md`, `script.md` |
| 6. Film and edit | shot list, framing, safe zones, cuts, captions, sound; check what they send back. In Claude Code you can make the whole edit yourself (A and B) from their phone take | `filming.md`, `edit.md` |
| 7. Comment flow | one reel, one keyword, one flow; built with `make_flow.py`, created as a draft, published after the owner's yes | `flows.md` |
| 8. Publish | A and B as trial reels 45 min apart in the account's best hours, after the owner's yes | `publish.md` |
| 9. Measure | at 24 h and 72 h: views, watch time, skip rate, shares, saves, comments, leads; update the scoreboard; pick the next reel | `measure.md` |

Read the file for a step when you reach it, not all at once. A request that is only one step (say "write me 5 hooks
for this", or "why did this reel flop") starts at that step, but still reads step 1 first so the work fits the account.

## Hard rules

1. **The owner says yes before anything public, lasting or quota spending.** That means `publish_content`,
   `update_scheduled_content`, `cancel_scheduled_content`, `flow_create`, `flow_draft_save`, `flow_publish`,
   `flow_status`, `content_watch_add`, `content_watch_remove`, `content_persona_edit`, `content_persona_rebuild`, and
   `content_reel_analyse` / `content_reel_script` (they use the daily quota). Show exactly what will happen (the
   caption, the file, the time, the keyword, the accounts, how many analyses) and wait for a clear yes. A yes covers
   that one action, not the next one. Reads need no yes. If the owner says no, go on with what already exists (reels
   that already have an analysis, accounts already watched) and say what the result misses because of it.
2. **Real facts only.** Every number, name, result and quote in a script comes from a source you can show: the owner's
   own words, their Setor numbers, the outlier reel, a web page. If you do not have it, ask or cut the line. Example
   numbers on screen say "example".
3. **Copy the shape, never the content.** Take a winning reel's structure, hook formula, pace and opening visual. Never
   reuse its video, its exact words, or someone's face, and never claim another creator's result as the owner's.
4. **One reel, one keyword, one flow.** The keyword is a real word people say out loud, written in capitals, used by no
   other active flow (`flows.md` says how to check).
5. **Links only in DM buttons.** Instagram drops a DM that has a link in its text. Every link goes in a `web_url`
   button. `make_flow.py` refuses a message with "http" in it.
6. **No "follow me to get it" gate.** Meta's rules forbid asking for a follow in exchange for a gift.
7. **Never edit, pause or delete a flow the owner built**, and never touch the Automations main switch, unless they ask
   for that exact change.
8. **Trial reels:** at most about 10 a day (Meta refuses more), and version B is never the same video with only a new
   title (Instagram flags it as a duplicate and limits its reach). `publish.md` says how to make B different.
9. **No em dashes or en dashes** in any reel text, caption or DM. Use a period, a comma or "and".
10. **Leads stay private.** A lead's name, handle or message never goes into a reel, a caption, a public reply or a
    report. `get_flow` shows recent leads' handles in its qualification answers: count them, never copy them out.
11. **Daily limits.** `content_reel_analyse` and `content_reel_script` allow 100 each a day per account. An analysis
    someone already made is free.

## Setor tools you use

There are three kinds of Setor tools:
- **Own tools,** called by name: `list_flows`, `get_flow`, `get_instagram_insights`, `publish_content`,
  `update_scheduled_content`, `cancel_scheduled_content`, `list_connected_organizations`.
- **Reads** through `read_product` with `capability` and `input`. Check a read's fields with
  `describe_product_capability` (kind `read`, name) before its first use.
- **Changes** through `prepare_product_change` (operation, input, reason), then `apply_product_change` with the
  `operationId` and `confirm: true`. Check fields with `describe_product_capability` (kind `command`, name).

| Need | Own tool or read (`read_product` capability) | Change (`prepare_product_change` operation) |
|---|---|---|
| Who the account is | read `content_persona`; tool `get_instagram_insights` (follower count) | `content_persona_rebuild`, `content_persona_edit` |
| Who they watch | read `content_watch`, read `content_accounts` (suggested, search, describe) | `content_watch_add`, `content_watch_remove`, `content_watch_discover`, `content_topic_search`, `content_account_lookup` |
| Outlier reels | read `content_search` | `content_reel_analyse`, `content_reel_save`, `content_reel_script` (Nagraj to) |
| When to post | read `content_planning`, read `content_calendar` | tools `publish_content`, `update_scheduled_content`, `cancel_scheduled_content` |
| Flows | tools `list_flows`, `get_flow`; read `automation` (one flow with its graph) | `flow_create`, `flow_draft_save`, `flow_publish` |
| Results | read `reach_analytics`; tools `get_instagram_insights`, `get_flow`, `list_flows` | none |

## Files in this skill

- `research.md`: Channels, the size rule, finding and reading outliers, scoring ideas.
- `hooks.md`: what the first 3 seconds need, hook formulas that worked and flopped, scoring hook variants.
- `script.md`: how to write the body, the CTA and the captions; the script format; the facts sheet.
- `filming.md`: shot list, framing, Instagram safe zones, cuts and zooms, captions, sound, final checks.
- `edit.md`: making the edit yourself with HyperFrames in Claude Code: prep, plan, build, render, the A/B check.
- `flows.md`: the comment keyword to DM flow, the keyword check, binding the flow to the reel.
- `publish.md`: trial reels, A and B, times, duplicates, the publish checklist.
- `measure.md`: what to read when, what each bad number means, the scoreboard, what to make next.
- `check_script.py`: scores a script and prints the caption lines. `python3 check_script.py script.txt --captions`
- `make_flow.py`: builds the flow graph for `flow_create`. `python3 make_flow.py --help`
- `reel_edit.py`: the editor (prep, build, render, compare). `python3 reel_edit.py --help`
`````

### File 2: `~/.claude/skills/setor-reels/research.md`

`````markdown
# Research: who to watch, which reels to copy, which idea to make

The order a business owner gets value in: Channels first (who to watch), then Search (their outliers), then the
breakdown of the best ones, then the persona and "Nagraj to" (Record this) for their own version.

## 1. Know the account (step 1)

- `content_persona`: niche, audience, offer, language, the problems their leads write about most (with shares), the
  keywords they already use. If `status` is `none` or `failed`, ask the owner to fill Content → Persona, or offer
  `content_persona_rebuild` (Setor builds it from their Instagram, Setter AI and DMs in under a minute). Their own words
  (`ownWording`) always win over what Setor guessed.
- Their size: the current follower count from `get_instagram_insights` (preset `30d`). It is the freshest number; other
  screens can be days old. If it sits near a line in the size table below, use the wider band.
- Their own hits: `content_search` with `account` = their own handle, `sort: "multiplier"`, `days: 365`. The reels that
  beat their own normal are the first clue to what their audience wants. Their flops: the same with `maxMultiplier: 0.7`
  (there is no "lowest first" sort, and a read returns the top 20, so filter instead).
- Their market and content language can differ (a Polish account making English reels). Note both: Setor's
  suggestions follow the account's market, so you may need to ask for the other language on purpose (below).
- `content_planning`: their best hours and how often they post now.
- `list_flows`: which flows run now (their keywords come later, when you pick one: `flows.md`).

## 2. Channels: who to watch (step 2)

**The size rule.** An account with 1,000 followers does not learn from one with 1,000,000. The big account wins on its
name and its audience, not on the reel. Compare with accounts close to the owner's size:

| Owner's followers | Main list (competitors) |
|---|---|
| under 2,000 | 1,000 to 20,000 |
| 2,000 to 50,000 | about a third of their size up to 3 times it (10,000 → 3,000 to 30,000) |
| over 50,000 | about a third of their size up to 5 times it |

Add 5 to 10 **people who inspire them**: the big names their buyers follow and talk about (in business coaching that is
people like Alex Hormozi or Gary Vee). Use them for topics, names in hooks and proof, not as the format a small account
copies 1 to 1.

How to fill it:
1. `content_watch`: who is on the list now, and its best reels of the last 30 days.
2. Find candidates:
   - `content_accounts` with `mode: "suggested"` (Setor's picks for their niche, closest first; they follow the
     account's market, so a Polish account gets Polish creators first), or
   - `mode: "describe"` with plain words: "business coaches for gym owners, English speaking, US". It may ignore the
     size you write, so always check each account's `followers` yourself and drop the ones outside the band, or
   - `mode: "search"` for a handle the owner names.
   - The base is thin for their topic? `content_topic_search` with the topic finds more accounts (it runs in the
     background); `content_account_lookup` reads one account the base lacks.
3. Show the owner a table: handle, followers, niche, market, why it fits (competitor or inspiration). Add only the
   ones they approve with `content_watch_add` (up to 30 per call, 250 in total). Aim for 30 to 80 accounts.
4. A newly added account has no numbers until Setor's first daily read. If the list was empty, come back tomorrow for
   step 3, or search the whole base meanwhile (step 3 without `watchedOnly`).
5. The owner does not want to add accounts now? Search the whole base with their category, language and size band
   (step 3 without `watchedOnly`). It works, it is just less tailored.

## 3. Find the outliers (step 3)

An **outlier** is a reel that did much better than its creator's normal: `multiplier = views ÷ that account's typical
reel` (the median of its reels aged 7 to 120 days). 2x or more is a hit. A high multiplier means the idea or the hook
won, not the audience size, so it is the thing worth copying.

`content_search` filters that work:

| Goal | Input |
|---|---|
| Hits of the watched accounts | `watchedOnly: true, sort: "multiplier", minMultiplier: 2, days: 60` |
| Hits of accounts their size, whole base | `category: "<key>", language: "<en, pl ...>", minFollowers: <low>, maxFollowers: <high>, minMultiplier: 2, sort: "multiplier"` |
| Taking off this week | `watchedOnly: true, sort: "growing", days: 14` |
| A topic | `query: "<words>"` (caption, transcript and on-screen text) plus the size band |
| The same language | `language: "<pl, en ...>"` or `market` |
| Already analysed | `analysedOnly: true` |
| Saved ideas | `savedOnly: true` |

Category keys: fitness, nutrition, cooking, health, mindset, spirituality, relationships, parenting, business,
marketing, finance, real_estate, career, education, tech, beauty, fashion, lifestyle, entertainment. Pick the one that
fits the persona's niche (a business coach: business; an AI tools creator: tech or marketing; try both). `niche` narrows
it further (a key or a name the reels list, like "strength_training").

A read returns the top 20 reels. To see more, change the filters (another size band, fewer days, a `query`), not the
page.

Read each reel's `multiplier`, `views`, comments per 1,000 views (high = people talk under it, good for a keyword reel),
`engagementPercent`, `categories` (what the reel itself is about: a fitness coach's viral joke is entertainment), the
account's `creatorGender` (a format built on a woman on camera may not fit a man) and `likelyPromoted`. **Skip
`likelyPromoted: true`:** its views were probably bought with ads, so it proves nothing.

Then, after the owner's yes, `content_reel_analyse` the best 5 to 10 (up to 30 ids per call, about a minute each, 100 a
day). Read them again with `content_search` (`analysedOnly: true`, plus your filters, so the result stays short). No
yes? Use reels that already have an analysis (`analysedOnly: true` across the whole base) and read the caption and
numbers of the others. Each analysis has the hook category, what is said and shown in the first
seconds, the hook as a formula with [slots], its visual recipe, the format, the edit, why it works, the idea to take,
the CTA keyword and what the lead gets, and which lead problem it answers. `content_reel_save` keeps an idea for later.

## 4. Pick the idea (step 4)

Score every idea before writing. Most points wins; ties go to the one with the higher multiplier.

| Check | Yes | No |
|---|---|---|
| Is there a proven outlier behind it (2x+, not promoted), from an account near the owner's size? | +2 (a much bigger account: +1) | own idea: 0, expect far less |
| Does it touch a problem their buyers pay to solve (persona problems), or a job people pay someone for? | +2 | needs a strong reason |
| Can you keep its shape and change ONE thing (their niche, their example, their number, or the tool they use for the same job)? | +1 | rewrite the idea |
| Can the title name something big the viewer already knows (a tool, a brand, a famous name in the niche)? | +1 | weaker |
| Does it give something worth saving (steps, a tool, a template)? That becomes the free thing in the DM. | +1 | add one |
| Was the same idea on their account in the last 7 days? | wait, or post it as a trial | go on |
| Is it about their own offer? | fine for about 1 reel in 5 | the other 4 help the viewer with what they want |

What the numbers of one business account said (over 200 reels):
- A tool doing a job people already pay for (an AI tool doing Google search, ads, follow ups): median 1,969 views.
  General business advice: 814. Reels about the company's own product or data: 240.
- Near 1 to 1 copies of proven outliers in the same lane: median 1,969. Own ideas: 235.
- A big name the viewer knows in the title, next to the tool: 3,105, against 1,877 without one.
- The company's own stats as the hook ("618 people booked a call and never showed up"): median 239, almost no shares.
- Volume does not fix it: 100 short generic tip reels in one day got a median of 148 views.
- An outlier only carries over when its topic is in the owner's lane. A 109,000 view reel on a topic outside it got
  390 as a copy.
`````

### File 3: `~/.claude/skills/setor-reels/hooks.md`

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

### File 4: `~/.claude/skills/setor-reels/script.md`

`````markdown
# Script: the body, the CTA and the captions

## Start from Setor's version

`content_reel_script` ("Nagraj to") with the outlier's `reelId` makes the owner's own version in their content language
in about a minute: what to say with seconds, what to film in each shot, the edit and the caption. Read it back with
`content_search` (the reel's `yourVersion`). It is a first draft. Run everything below on it, then write the final.

## The parts of a reel that works

| Part | Time | Job |
|---|---|---|
| Hook | 0 to 3 s | Stakes for the viewer plus the big moving object (`hooks.md`) |
| Stakes | 3 to 8 s | Why it matters to them now |
| Promise | inside the first 8 s | What they get by the end, so they wait for it |
| Beats | the middle | One idea per beat, each with one concrete detail |
| Re-hooks | every 5 to 8 s | A number, a turn ("but"), a reveal, "first / second / third", a time jump |
| Proof | near the end | A real number, a real result, a real screen |
| Payoff and CTA | last 3 to 5 s | Close the loop from the hook, then one ask. End on the last word |

Length: 30 to 55 seconds is the default (the winners sit there), about 4 spoken words a second, so 120 to 220 words.
Length is not the lever: do not cut a good idea to hit a number.

## How the lines must sound

- **Plain words**, the way a 12 year old would follow them. Short words, sentences of 8 to 16 words, joined with
  "and", "so", "because". Say numbers the way they are spoken ("a hundred and fifty thousand"), show them as digits.
- **Cut the obvious.** For every clause ask: would the viewer assume this anyway? If yes, cut it.
- **Result before method.** Say the result first (a true one), then how it works.
- **Speak the buyer's language.** Their words for their problem (persona problems), the names they follow.
- **Authority voice.** No hedges ("maybe", "kind of", "I think"), no notes about the method ("in this video I will").
- **Teach what, not how.** No click by click steps in the reel. The steps are the free thing in the DM.
- **True claims only.** Every number, name and result is on the facts sheet below. A tool does what it really does.

The AI tells that make people swipe (never use them):
- em dashes, en dashes, semicolons; emoji in the spoken script
- "It's not X, it's Y", "not just X but Y", rule of three lists in one sentence
- "Here's the thing", "Let that sink in", "The truth is", "Buckle up", "Imagine this", "At the end of the day"
- fake suspense ("Plot twist:", "The best part?"), more than one dramatic one word sentence
- delve, unlock, unleash, harness, leverage, seamless, robust, game changer, revolutionary, transformative, landscape,
  elevate, empower, supercharge, deep dive, next level
- metaphor punchlines ("a goldmine", "the secret sauce")

Read every line out loud. If you would not say it to a friend across a table, rewrite it.

## The CTA

Shape: **"Comment [WORD] and I'll send you [the real thing]."** (In Polish: "Napisz [SŁOWO] w komentarzu, a wyślę ci
[konkretną rzecz].")
- **One keyword per reel**, a real word people say out loud. Not an acronym: a voice or a person spells "R.O.A.S."
  letter by letter. In capitals on screen and in the caption.
- **The free thing offers more than the reel:** the full steps, the template, the checklist, the prompt, a demo. The
  reel taught what; the DM gives how.
- **No example keywords** anywhere else in the script, caption or screen.
- **Never "DM me" or only "link in bio".** A DM from nowhere and a bio click lose the reel the lead came from. A comment
  with the word tells Setor which reel brought them.
- **A reel about the owner's offer** ends on the offer with the same shape: "Comment [WORD] and I'll send you [a demo /
  the price list / a free audit]."

## The free thing (what the keyword sends)

It gives the "how" the reel left out, and it is worth more than the reel: the full steps, a template, a checklist, a
prompt pack, a short video, or a demo or free audit of the owner's offer. You write its content; the owner checks it.
Where it lives, so the DM button can open it:
- a Google Doc with sharing set to "Anyone with the link can view" (the simplest),
- a public Notion page, a page on their website, or a PDF in Google Drive shared the same way,
- for an offer: their booking page or a page about the offer.

The flow needs the real link before it is created (`flows.md`). Never put a placeholder link in a live flow.

## The facts sheet

Before the final script, list every fact it uses: the line, the number or name, and where it comes from (the owner's
words, their Setor numbers, the outlier reel's link, a web page). A line without a source is cut or the owner is asked.

## The script file

One spoken line per line, the CTA last. Then check it:

```
python3 check_script.py script.txt --captions
```

It needs a score of 90 or more and no HARD lines. `--captions` prints the caption lines (4 to 5 words, exactly the voice,
never ending on a, the, to, of, and, your). Fix and run again, at most 5 rounds, and keep a short log of what changed.

## What you hand the owner (per reel)

Save it as `brief.md` in the reel's folder (or one message in the chat):

1. Hook A and hook B: spoken line, on-screen title, frame 0 object.
2. The script as a table: seconds, what they say, what is on screen, the shot (`filming.md`).
3. The caption lines.
4. The post caption: the hook line, one or two lines of value, "Comment [WORD] and I'll send you [the thing].", then 3
   to 5 hashtags. Written the way their recent captions read (`content_planning` lists them).
5. The keyword (how you checked it is free) and the free thing: its content, or the outline to finish, and its link.
6. The facts sheet.
`````

### File 5: `~/.claude/skills/setor-reels/filming.md`

`````markdown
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
`````

### File 6: `~/.claude/skills/setor-reels/edit.md`

`````markdown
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
`````

### File 7: `~/.claude/skills/setor-reels/flows.md`

`````markdown
# The comment keyword flow

Every reel asks for one word in the comments. Setor's flow answers the comment in public, likes it, sends a DM, asks one
tap question, gives the free thing in a button, checks the profile, and hands the person to the owner's AI setter, which
qualifies them and books the call. Because the person came in through the reel's keyword, Setor knows which reel brought
the lead (the flow's name shows on the contact).

## 1. Pick a free keyword (before the voice is recorded)

Setor refuses to publish a flow whose word another active flow already uses, even a flow bound to another post. The
word is said in the video, so check it before recording:
1. **Pick a word that fits the topic and is a bit unusual:** the thing itself or an action (NUDGE, LISTING, BLUEPRINT,
   ROADMAP), not a word every account uses (GUIDE, LINK, INFO, START, PRICE). A real word people say out loud, not an
   acronym, and not inside common words.
2. **Scheduled posts:** `read_product` `content_calendar`. Any SCHEDULED caption that already says "Comment WORD" holds
   that word, even before its flow exists.
3. **Active flows:** `list_flows` gives each flow's id, name, status and trigger type. For every ACTIVE flow with a comment
   trigger, `get_flow` shows `triggers[].config.keywords`. Start with the flows that run on all posts (they catch every
   comment) and any whose name has your word. On an account with dozens of flows, check those first and let the
   publish step be the final check.
4. If `flow_publish` refuses the word later, pick a close synonym, re-record only the CTA line, and rebuild the flow.
5. A very common word is fine only if the flow is bound to this reel's post (step 4 below).

## 2. Build the graph with make_flow.py

```
python3 make_flow.py --word PLAN \
  --gift "The full 7 day plan with the exact messages to send." --gift-url "https://..." --button "Get the plan" \
  --ask "Quick tap so I know what to send you after it: how many clients do you have now?" \
  --answers "Under 5" "5 to 20" "Over 20" \
  --question "Quick question: what do you sell?" \
  --followup "Did you try the first day? Tell me how it went and I'll help you with the next step." \
  --qualify business --scope next --name "PLAN reel (7 day plan) -> gift -> Setor" --out flow.json
```

What it builds:

```
comment with the word
  → public reply (6 short variants so they do not repeat), like now, like again 2 h later
  → DM: "Hey! You commented PLAN, so it's yours 🙌 [ask]" with 2 or 3 tap buttons
  → tag with the answer
  → DM: "Here you go 👇 [gift]" with the link in a button (everyone gets the gift)
  → Qualification (optional): public profile, photo, bio, posts, business account, 1,000+ followers
  → Hand off to Setor (the AI setter takes over the chat)
  → for the better answers only: one question DM and one smart follow up about 20 h later
```

Options:
- `--answers`: 2 or 3, first = the smallest or "not yet". Only the later answers get the question and the follow up.
- `--qualify business` checks the profile like a B2B buyer (public, photo, bio, posts, business account, 1,000+
  followers) so you can count fitting leads per reel. `--qualify none` for buyers who are private people (fitness,
  health, relationships): their real profiles are often private.
- `--scope next` (the next post the account publishes), `--scope all` (all posts), or `--scope posts --posts <ids>`.
- `--replies` to give your own 6 public replies (in Polish, say). The default ones are English.
- `--lang pl` writes the fixed DM parts in Polish.

The script stops with an error if any message has a link in its text (Instagram drops those DMs), a dash, a button
title over 20 characters, or a placeholder gift link (example.com). The gift link must be the real, public link to the
free thing (`script.md`, "The free thing"). Show the owner the DM texts and the buttons before creating anything.

## 3. Create and publish the flow (after the owner's yes)

1. `prepare_product_change` operation `flow_create`, input = the whole `flow.json` (`name`, `platform`, `graph`), then
   `apply_product_change`. The receipt gives `flowId` and `versionId`. Read any `handOffWarnings` in it and pass them on.
2. `prepare_product_change` operation `flow_publish`, input `{ "flowId": ..., "expectedVersionId": <versionId> }`, then
   apply.
3. `get_flow` with the flowId: status ACTIVE, the keyword right, `hasUnpublishedChanges: false`.

Publish the flow BEFORE the reel goes live, so no comment in the first minutes is lost.

## 4. Bind it to the reel

- **One new reel at a time:** create the flow with `--scope next`. It binds itself to the next post.
- **Several new reels in one day, or two versions (A and B) with one word:** create it with `--scope all` only if the
  word is rare. Otherwise wait until the reels are live and bind by post id:
  1. The post id is Instagram's media id, not the code in the link. It shows in `read_product` `reach_analytics`
     (`preset: "1"`, `kind: "REELS"`, the `media[].id` of the new reel) after Setor's next stats read, about hourly.
  2. Build the graph again with `--scope posts --posts <id A>,<id B>`.
  3. `read_product` `automation` with the flowId → the newest version id. `prepare_product_change` `flow_draft_save`
     with `{ flowId, expectedVersionId, name, graph }`, apply, then `flow_publish` with the new versionId, apply.
  4. `get_flow`: the trigger lists every post id.

## 5. Facebook

The Instagram flow does not cover Facebook. A reel also posted to the Facebook Page needs its own flow with
`--platform FACEBOOK` (same word), or the Facebook caption carries the free thing's link instead of a keyword.

## Checks after the reel is live

- `get_flow`: `totalEntered` (people who commented the word), `buttonClickCounts` (the gift button is the second DM),
  `qualificationSteps[].outcomes.yes` (fitting leads), `totalFailed` (should stay 0: if not, read the error in Setor,
  the flow's run history).
- `list_flows`: `converted` per flow (leads from this reel who reached the Converted stage).
`````

### File 8: `~/.claude/skills/setor-reels/publish.md`

`````markdown
# Publishing: trial reels, A and B, the checklist

## Trial reels are the test lane

A trial reel (`trialReel: "SS_PERFORMANCE"`) is shown to people who do not follow the account first. If it does well,
Instagram shares it with the followers by itself. A test that flops never reaches the followers and never drags the
next day down. On one business account, 12 trial reels that were hook versions of earlier winners got a median of
3,169 views, more than any group of normal reels, and 4 of the 12 beat their original.

Post as a trial: every new idea, every new look, every reel about the owner's own offer, every hook version, every
second post of an idea. Post as a normal reel: an idea already proven on this account.

Facts to plan around:
- Trial reels exist on Instagram only (a Facebook post of the same video is a normal post).
- Not every account has them. A trial on an account without them ends FAILED with Meta's error: post it as a normal reel.
- Meta allows about 10 trial reels a day through publishing tools, then refuses the rest (and the block can last a
  day). Spread them over the day.
- **Duplicates get flagged.** The same video posted again with only a new title got "looks like something you shared
  before" from Instagram within 7 minutes, and little reach. Version B must be a different file (below). At most 2
  versions of one video.

## A and B

Version A and B share the body and differ in the first 3 seconds (hook line, title, object). To make B a different
file, also change: the framing of every shot (a little tighter or wider), the speed (about 5% faster, voice at the
same pitch), the music (another song of the same mood), the cover frame and the caption's first line.

Recommended plan for a new idea: **both as trial reels, the same day, 45 minutes apart,** in the account's best trial
hours. Same day and close together, so the two numbers compare fairly. The winner (lower skip rate, more views at 24 h)
is the hook to use for the next post of that idea.

## When

`read_product` `content_planning`: the hours ranked for reels (when people answer and book) and for trial reels (when
the account gains followers), how often the account posts, and the next free windows. Pick from those hours, or call
`publish_content` with `bestWindow: true` and Setor picks the next free best window. For an audience in another time
zone (US buyers from Europe, say) pick hours in their daytime.

## The checklist before publish_content

1. The comment flow for the keyword is ACTIVE (`flows.md`), or will bind to this post (`--scope next`).
2. The video is at a direct public https link (MP4 or MOV, up to 95 MB, Setor downloads it within 40 seconds). A
   Google Drive or Dropbox page is not a direct link. If the owner has no such link, they upload the file in Setor
   (Content → Publish) and you give them the caption and settings to paste.
3. Show the owner, and wait for a clear yes:
   - the file (name and length), the caption (exact text), the keyword,
   - trial or normal, the time with its time zone, the cover second,
   - for a normal reel: Instagram only, or Instagram and the Facebook Page.
4. `publish_content` with `platforms: ["INSTAGRAM"]`, `kind: "REEL"`, `mediaUrls`, `caption`, `scheduledAt` (ISO with
   offset) or `bestWindow: true`, `trialReel: "SS_PERFORMANCE"` for a trial, `coverFrameSeconds` (a frame where the
   title is readable, often 1 to 2 s). Facebook does not take `coverFrameSeconds`: send it in a separate call without it.
5. `read_product` `content_calendar`: the post is SCHEDULED. Write the post id (`contentPostId`) in the reel's folder.

## After the time

- `content_calendar`: PUBLISHED, with the permalink. FAILED: read the error. Cancel it with
  `cancel_scheduled_content` and schedule it again later (after the owner's yes). Never leave a failed trial to retry
  on its own.
- Setor cannot swap the video of a scheduled post. To change the file: cancel it and publish again with the same
  caption, time and settings.
- Bind the flow if it was not bound yet (`flows.md`, step 4).
- Book the first check (`measure.md`) for 24 hours later.
`````

### File 9: `~/.claude/skills/setor-reels/measure.md`

`````markdown
# Measure: read the numbers, find the weak part, pick the next reel

## When to read

- **24 hours:** a trial reel mostly decides itself in the first hours (a winner's views went flat after about 3 hours).
  Compare A and B now.
- **72 hours:** the reel's real result. Write it in the scoreboard.
- **7 days:** leads and calls from the reel.

## What to read

| What | Where |
|---|---|
| Views, reach, average watch time, shares, saves, follows | `read_product` `reach_analytics` (`preset: "3"` or `"7"`, `kind: "REELS"`, `sort: "views"`, `limit: 20`): `media[]`. It lists a reel after Setor's next stats read (about hourly) |
| The reel against the account's own normal | `content_search` with `account` = their handle, `sort: "newest"`: the reel's `multiplier` |
| Skip rate and the retention curve | only in the Instagram app (the reel → View insights). Ask the owner for a screenshot |
| People who commented the word | `get_flow`: `totalEntered` |
| Gift button taps | `get_flow`: `buttonClickCounts` (the gift's step) |
| Fitting leads | `get_flow`: `qualificationSteps[].outcomes.yes` |
| Leads who became clients | `list_flows`: `converted` of the reel's flow |
| Booked calls and cash from people who followed from the reel | `reach_analytics` `media[]` (only when the Setor Chrome extension or app reads the account's notifications; empty means unknown, not zero) |
| The account overall | `get_instagram_insights` (`preset: "7d"`) |

What the winners looked like on one business account (over 200 reels):
- Average watch time 10 s or more: median 2,304 views. Under 6 s: 282.
- 8 or more shares per 1,000 views: median 2,447. Under 3: 246.
- Winners got 30 to 49 saves per 1,000 views: they gave something worth keeping.

## What a weak number means

| Symptom | The weak part | Fix next time |
|---|---|---|
| Skip rate over about 60%, or most viewers gone by 3 s | the first 3 seconds | heavier stakes in the first sentence; a big moving real object from frame 0 (`hooks.md`) |
| Skip rate fine, watch time low, a steady leak | the middle | a re-hook every 5 to 8 s, cut obvious lines, cut pauses, the best example in the middle (`script.md`) |
| Good watch time, few shares and saves | nothing to keep or send | add steps, a tool or a number worth saving; a bigger, named topic |
| Views fine, few keyword comments | the CTA | a bigger free thing, the word said clearly and shown on screen, earlier in the last 5 s |
| Comments, but few gift taps | the first DM | a shorter question, clearer buttons, the gift promised in the first DM |
| Many leads, few fit | the topic draws the wrong people | topics from the persona's lead problems, the offer's buyer in the hook |
| A trial FAILED | Meta refused it | read the error: the trial limit, no trial access, or a file problem (`publish.md`) |

Never blame the length first: on that account under 30 s, 30 to 55 s and over 55 s all had medians near 1,100 views.

## What to make next

- **A winner** (about 2x the account's normal, or the best of the week): make 2 hook versions as trial reels 3 to 8 days
  later (small remakes, not re-uploads: `publish.md`), and post its idea again as a normal reel at most once, after a week,
  with the title formula that won.
- **The A/B winner's hook formula** is the first one to try on the next reel of that kind.
- **A flop twice on the same idea:** drop the idea.
- **Never ship a whole day of untested things.** Mix 1 or 2 tests into reels of proven ideas, and put the tests in trials.
- About 1 reel in 5 about the owner's offer, the other 4 on what their buyers want.

## The scoreboard

Keep `reels/SCOREBOARD.md` (or a table in the chat) and read it before every new idea:

| Date | Reel | Hook (A/B) | Idea source (outlier, multiplier) | Topic | Trial? | Views 24 h / 72 h | Watch s | Skip % | Shares /1k | Saves /1k | Comments with the word | Fitting leads | Clients |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|

Under the table, keep the account's own rules (for example: "tool reels beat advice reels 2 to 1 here"). Change a rule
only when the numbers say so, and write the old and the new number next to it.
`````

### File 10: `~/.claude/skills/setor-reels/check_script.py`

`````python
#!/usr/bin/env python3
"""Score a reel script and print its caption lines.

  python3 check_script.py script.txt [--captions]

The script file: one spoken line per line, the CTA last ("Comment WORD and I'll send you ..."). A HARD problem costs 15
points, a soft one 5. Done = 90 or more and no HARD lines. Tuned for English; Polish scripts get the same punctuation,
length, hook, re-hook and CTA checks (with Polish words).
"""
import argparse, math, re

HARD = [
    (r"[\u2014\u2013]", "em or en dash (nobody speaks one; use a period, a comma or 'and')"),
    (r";", "semicolon"),
    (r"(?i)\bnot just\b", '"not just X" (say the one thing)'),
    (r"(?i)\b(?:it'?s|it is|this is|that'?s|that is) not (?:about )?\w+[^.]*?, (?:it'?s|it is|this is)\b", '"it\'s not X, it\'s Y"'),
    (r"(?i)here(?:'s| is) the thing|let that sink in|read the (?:tiny|fine) print|the truth is|in today'?s|buckle up|imagine this|"
     r"it'?s worth noting|at the end of the day|whether you'?re a", "filler or stage direction"),
    (r"(?i)\b(spoiler|plot twist)\s*:|here'?s where it gets interesting|the best part\?", "fake suspense"),
    (r"(?i)\b(delve|unlock|unleash|harness|leverage|seamless|robust|cutting[- ]edge|game[- ]?changer|revolutionary|"
     r"transformative|landscape|realm|tapestry|elevate|empower|supercharge|deep dive|next level|dive in)\b", "AI word"),
    (r"(?i)\b(panic button|goldmine|secret sauce)\b", "metaphor punchline"),
    (r"(?i)\bDM me\b|\blink in (my )?bio\b", '"DM me" or "link in bio" loses which reel the lead came from: ask for a comment'),
]
NUM = (r"\d|\b(one|two|three|four|five|six|seven|eight|nine|ten|twelve|twenty|thirty|fifty|hundred|thousand|million|"
       r"billion|jeden|dwa|trzy|cztery|pięć|sześć|dziesięć|sto|tysiąc|tysięcy|milion|miliony|milionów)\b")
REHOOK = (r"(?i)" + NUM + r"|\b(but|and then|turns out|now|first|second|third|finally|which means|ale|potem|teraz|"
          r"po pierwsze|po drugie|po trzecie|na koniec|okazuje się)\b")
YOU = r"(?i)\b(you|your|you're|yours|ty|cię|ciebie|tobie|ci|twój|twoja|twoje|twoi|twoich|twoim|twojej|twojego|twoją|tobą|masz|jesteś|tracisz|możesz)\b"
CTA = r"(?i)\b(comment|skomentuj|napisz|wpisz|komentarzu)\b"
STOP = set("a an the to of and your my in on for with is at or but that this our their i w z na do o że ale to się od po "
           "dla jak czy twój twoja moje mój".split())


def sentences(t):
    return [s.strip() for s in re.split(r"(?<=[.?!])\s+|\n+", t) if s.strip()]


def keywords(text):
    return re.findall(r"\b[A-ZĄĆĘŁŃÓŚŹŻ]{3,}\b", text)


def score(text):
    hard, soft = [], []
    words = text.split()
    n = len(words)
    secs = round(n / 4)
    if not 110 <= n <= 230:
        soft.append(f"length {n} words, about {secs} s (aim 120 to 220 words, 30 to 55 s)")
    S = sentences(text)
    hook = S[0] if S else ""
    if len(hook.split()) > 22:
        soft.append(f"the first sentence is {len(hook.split())} words (aim 22 or fewer)")
    if not re.search(YOU, " ".join(S[:2])):
        soft.append("the hook does not speak to the viewer (no you / your): name what THEY lose, gain or must do")
    if not re.search(NUM, hook, re.I) and not re.search(r"\b[A-Z][a-zA-Z]+\b", hook[1:]):
        soft.append("the first sentence has no number and no named thing")
    for rx, why in HARD:
        if re.search(rx, text):
            hard.append(why)
    one_word = [s for s in S if len(s.split()) == 1]
    if len(one_word) > 1:
        hard.append(f"{len(one_word)} one word dramatic sentences: {one_word[:3]}")
    long = [s for s in S if len(s.split()) > 32]
    if long:
        soft.append(f"{len(long)} sentence(s) over 32 words, e.g. \"{long[0][:70]}...\"")
    body_q = [s for s in S[1:-1] if s.endswith("?")]
    if len(body_q) > 1:
        soft.append(f"{len(body_q)} questions in the body (only the hook should ask)")
    gap = worst = 0
    for s in S[1:-1]:
        gap = 0 if re.search(REHOOK, s) else gap + len(s.split())
        worst = max(worst, gap)
    if worst > 32:
        soft.append(f"a stretch of {worst} words (about {round(worst / 4)} s) with no re-hook (a number, 'but', 'first', a reveal)")
    end = " ".join(S[-2:])
    if not re.search(CTA, end):
        hard.append("no 'Comment WORD' CTA at the end")
    kw_end = set(keywords(end))
    if re.search(CTA, end) and not kw_end:
        hard.append("the CTA has no keyword in CAPITALS")
    if len(kw_end) > 1:
        hard.append(f"more than one keyword in the CTA: {sorted(kw_end)} (one reel, one word)")
    body_caps = set(keywords(" ".join(S[:-2]))) & kw_end
    if body_caps:
        soft.append(f"the keyword {sorted(body_caps)} also shows up before the CTA (say it once, at the end)")
    total = max(0, 100 - 15 * len(hard) - 5 * len(soft))
    return total, hard, soft, n, secs


SIZE_COST = {1: 30, 2: 12, 3: 3, 4: 0, 5: 0, 6: 5}
UNIT = set("dollars dollar percent k million thousand to a złotych zł procent tysięcy".split())


def _break_cost(raw, clean, j):
    """Cost of starting a new caption line before word j."""
    c = 0
    if re.search(r"[.?!]$", raw[j - 1]):
        c -= 4                                   # the end of a sentence: the best place to break
    elif re.search(r"[,:;]$", raw[j - 1]):
        c -= 1                                   # a pause in the voice: a good place to break
    elif j > 0:
        c += 0.5
    if clean[j - 1].lower() in STOP:
        c += 6                                   # never end a line on a, the, to, of, and, your ...
    if clean[j - 1][:1].isupper() and clean[j][:1].isupper():
        c += 4                                   # keep names together (Google Business Profile)
    if re.search(r"\d", clean[j - 1]) and clean[j].lower() in UNIT:
        c += 3                                   # keep 3,000 dollars together
    return c


def caption_lines(text):
    """4 to 5 words a line (3 when it must), exactly the spoken words, broken where the voice pauses. A short sentence
    shares a line with the next one rather than standing alone as 1 or 2 words."""
    raw = text.split()
    clean = [w.strip(",.:;!?") for w in raw]
    n = len(raw)
    if not n:
        return []
    best, back = [0.0] + [math.inf] * n, [0] * (n + 1)
    for j in range(1, n + 1):
        for i in range(max(0, j - 6), j):
            inner = sum(9 for k in range(i, j - 1) if re.search(r"[.?!]$", raw[k]))   # a sentence end inside a line
            cost = best[i] + SIZE_COST[j - i] + inner + (_break_cost(raw, clean, j) if j < n else 0)
            if cost < best[j]:
                best[j], back[j] = cost, i
    cuts, j = [], n
    while j > 0:
        cuts.append((back[j], j))
        j = back[j]
    return [" ".join(w for w in clean[a:b] if w) for a, b in reversed(cuts)]


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("file")
    p.add_argument("--captions", action="store_true", help="also print the caption lines (4 to 5 words each)")
    a = p.parse_args()
    text = open(a.file, encoding="utf-8").read()
    total, hard, soft, n, secs = score(text)
    print(f"SCORE {total}/100, {n} words, about {secs} s")
    for h in hard:
        print("  HARD  ", h)
    for s in soft:
        print("  soft  ", s)
    print("  PASS" if not hard and total >= 90 else "  REWRITE")
    if a.captions:
        print("\nCAPTIONS")
        for i, line in enumerate(caption_lines(text), 1):
            print(f"{i:3d}  {line}")
`````

### File 11: `~/.claude/skills/setor-reels/make_flow.py`

`````python
#!/usr/bin/env python3
"""Build a Setor comment keyword flow (the input for flow_create) for one reel.

comment with the word -> public reply + like (and a 2nd like 2 h later) -> DM with one tap question -> tag the answer
-> the free thing in a link button (everyone gets it) -> optional profile check -> Hand off to Setor
-> for the better answers: one question DM and one smart follow up.

  python3 make_flow.py --word PLAN --gift "The 7 day plan with the exact messages." --gift-url https://... \
      --button "Get the plan" --ask "How many clients do you have now?" --answers "Under 5" "5 to 20" "Over 20" \
      --question "Quick question: what do you sell?" --followup "Did you try day one?" --scope next --out flow.json

The output file is the whole flow_create input: {"name", "platform", "graph"}.
"""
import argparse, json, re, sys

REPLIES = {
    "en": ["Sent! Check your DMs 📩", "Just sent it to your DMs", "Check your inbox (and message requests)",
           "It's in your DMs", "Messaged you just now", "Look in your message requests"],
    "pl": ["Wysłane! Sprawdź DM 📩", "Już jest w twoich wiadomościach", "Sprawdź skrzynkę (i prośby o wiadomość)",
           "Masz to w DM", "Wiadomość już u ciebie", "Zajrzyj do próśb o wiadomość"],
}
FIRST = {"en": "Hey! You commented {word}, so it's yours 🙌 {ask}",
         "pl": "Hej! Dzięki za {word} w komentarzu, zaraz to dostaniesz 🙌 {ask}"}
GIVE = {"en": "Here you go 👇\n\n{gift} It's free, no sign up. Questions? Just reply here.",
        "pl": "Proszę bardzo 👇\n\n{gift} Za darmo, bez zapisywania się. Pytania? Po prostu odpisz tutaj."}
SCOPES = {"all": "Wszystkie publikacje", "next": "Następna publikacja", "posts": "Wybrane publikacje"}
BUSINESS = {"filters": ["noPic", "private", "noBio", "noMedia", "notBusiness"], "mediaMin": 0, "aiEnabled": False,
            "followersMax": 0, "followersMin": 1000,
            "question": "Is this a real person who runs a business or works as a creator? Reject (NO) shops, fan pages, bots and spam accounts."}


def node(i, x, y, label, kind, step, config, **extra):
    d = {"label": label, "kind": kind, "stepType": step, "config": config}
    d.update(extra)
    return {"id": i, "type": "workflow", "position": {"x": x, "y": y}, "data": d}


def dm(i, x, y, text, buttons=()):
    return node(i, x, y, "Send Message", "message", "action_send_dm",
                {"messages": [text], "text": text, "buttons": list(buttons), "mediaType": "", "mediaId": "", "mediaName": ""})


def btn(i, title, url=None):
    return {"id": i, "title": title, "type": "web_url" if url else "postback", "url": url or ""}


def build(a):
    word = a.word.strip().upper()
    ids = [x for x in (a.posts or "").split(",") if x.strip()]
    trig = {"postIds": ids if a.scope == "posts" else [], "posts": ",".join(ids) if a.scope == "posts" else "",
            "scope": SCOPES[a.scope], "applyToAll": a.scope == "all", "nextPost": a.scope == "next",
            "keywords": [word.lower()], "keywordMatch": "word", "matchMode": "Dowolne słowo", "excludeKeywords": [],
            "triggerOnAnyComment": False, "replyToComment": True, "likeComment": True, "likeCommentDelayed": True,
            "commentReplies": a.replies or REPLIES[a.lang]}
    plat = "Facebook" if a.platform == "FACEBOOK" else "Instagram"
    n = len(a.answers)
    nodes = [node("trigger", 0, 0, "Post or Reel Comments", "trigger", "trigger_comment", trig, triggerPlatform=plat),
             dm("dm1", 400, 0, FIRST[a.lang].format(word=word, ask=a.ask.strip()),
                [btn(f"b{k + 1}", t) for k, t in enumerate(a.answers)])]
    E = [("trigger", "dm1", "out")]
    for k, t in enumerate(a.answers):
        nodes.append(node(f"tag{k + 1}", 800, (k - (n - 1) / 2) * 260, "Add Tag", "action", "action_add_tag",
                          {"tag": f"{word.lower()}: {t.lower()}"}))
        E.append(("dm1", f"tag{k + 1}", f"button-b{k + 1}"))
    give = GIVE[a.lang].format(gift=a.gift.strip())
    for path, y in ((1, -400), (2, 300)):
        nodes.append(dm(f"gift{path}", 1200, y, give, [btn(f"g{path}", a.button, a.gift_url)]))
        last = f"gift{path}"
        if a.qualify == "business":
            nodes.append(node(f"qual{path}", 1600, y, "Kwalifikacja", "condition", "condition_qualification", dict(BUSINESS)))
            E.append((last, f"qual{path}", "out"))
            nodes.append(node(f"hand{path}", 2000, y, "Hand Off to Setor", "ai", "action_enable_ai",
                              {"skipConverted": True, "skipExistingConversation": False, "enabled": True}))
            E += [(f"qual{path}", f"hand{path}", h) for h in ("yes", "no", "unknown")]
        else:
            nodes.append(node(f"hand{path}", 1600, y, "Hand Off to Setor", "ai", "action_enable_ai",
                              {"skipConverted": True, "skipExistingConversation": False, "enabled": True}))
            E.append((last, f"hand{path}", "out"))
    E.append(("tag1", "gift1", "out"))
    E += [(f"tag{k}", "gift2", "out") for k in range(2, n + 1)]
    x = 2400 if a.qualify == "business" else 2000
    if a.question:
        nodes.append(dm("ask", x, 300, a.question.strip()))
        E.append(("hand2", "ask", "out"))
        if a.followup:
            nodes.append(node("fu", x + 400, 300, "Smart Follow-ups", "ai", "action_smart_followups",
                              {"followups": [{"text": a.followup.strip(), "delayMinutes": 1200}], "timingMode": "smart",
                               "respectNights": True, "respectQuietHours": True}))
            E.append(("ask", "fu", "out"))
    edges = [{"id": f"e{k + 1}", "source": s, "target": t, "sourceHandle": h, "targetHandle": "in"} for k, (s, t, h) in enumerate(E)]
    name = a.name or f"{word} reel -> gift -> Setor"
    return {"name": name, "platform": a.platform, "graph": {"nodes": nodes, "edges": edges}}


def check(flow, a):
    bad = []
    if not re.fullmatch(r"[^\W_]+", a.word.strip()):
        bad.append(f"the keyword must be one word with no spaces or symbols: {a.word!r}")
    if not 2 <= len(a.answers) <= 3:
        bad.append("give 2 or 3 --answers")
    if a.scope == "posts" and not a.posts:
        bad.append("--scope posts needs --posts id1,id2")
    if not a.gift_url.startswith("https://"):
        bad.append("--gift-url must start with https://")
    if re.search(r"(?i)//(www\.)?(example\.(com|org)|test\.com|placeholder)|\.\.\.|<|>", a.gift_url):
        bad.append(f"--gift-url looks like a placeholder: {a.gift_url} (use the real public link to the free thing)")
    texts = list(flow["graph"]["nodes"][0]["data"]["config"]["commentReplies"])
    for nd in flow["graph"]["nodes"]:
        c = nd["data"]["config"]
        texts += c.get("messages", []) + [f["text"] for f in c.get("followups", [])]
        for b in c.get("buttons", []):
            if len(b["title"]) > 20:
                bad.append(f"button title over 20 characters: {b['title']!r}")
    for t in texts:
        if re.search(r"https?://|www\.", t):
            bad.append(f"a link in a message text (Instagram drops it; links go in buttons only): {t[:60]!r}")
        if re.search(r"[\u2013\u2014]", t):
            bad.append(f"an em or en dash: {t[:60]!r}")
    return list(dict.fromkeys(bad))


if __name__ == "__main__":
    p = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    p.add_argument("--word", required=True, help="the comment keyword, one real word")
    p.add_argument("--gift", required=True, help="one or two sentences on what they get")
    p.add_argument("--gift-url", required=True, help="https link to the free thing (goes in the button)")
    p.add_argument("--button", default="Get it", help="button title, 20 characters max")
    p.add_argument("--ask", required=True, help="the one tap question in the first DM")
    p.add_argument("--answers", nargs="+", required=True, help="2 or 3 short answers, smallest or 'not yet' first")
    p.add_argument("--question", help="question DM for the better answers, after the hand off")
    p.add_argument("--followup", help="one smart follow up about 20 h after the question")
    p.add_argument("--qualify", choices=["business", "none"], default="business")
    p.add_argument("--scope", choices=list(SCOPES), default="next")
    p.add_argument("--posts", help="comma separated Instagram media ids for --scope posts")
    p.add_argument("--platform", choices=["INSTAGRAM", "FACEBOOK"], default="INSTAGRAM")
    p.add_argument("--lang", choices=list(GIVE), default="en", help="language of the fixed DM parts")
    p.add_argument("--replies", nargs="+", help="your own public comment replies (6 is good)")
    p.add_argument("--name", help="flow name (default: '<WORD> reel -> gift -> Setor')")
    p.add_argument("--out", default="flow.json")
    a = p.parse_args()
    flow = build(a)
    problems = check(flow, a)
    if problems:
        sys.exit("Not written:\n- " + "\n- ".join(problems))
    open(a.out, "w").write(json.dumps(flow, ensure_ascii=False, indent=1))
    g = flow["graph"]
    print(f"{a.out}: '{flow['name']}', {len(g['nodes'])} steps, {len(g['edges'])} links, keyword {a.word.upper()}, "
          f"scope {SCOPES[a.scope]}, platform {a.platform}")
    print("Use the whole file as the input of prepare_product_change flow_create.")
`````

### File 12: `~/.claude/skills/setor-reels/reel_edit.py`

`````python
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
`````
