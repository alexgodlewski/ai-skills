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
