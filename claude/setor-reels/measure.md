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
