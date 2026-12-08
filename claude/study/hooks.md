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
