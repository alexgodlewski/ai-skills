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
