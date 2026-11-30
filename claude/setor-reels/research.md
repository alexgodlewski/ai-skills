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
