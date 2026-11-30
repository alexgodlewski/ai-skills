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
