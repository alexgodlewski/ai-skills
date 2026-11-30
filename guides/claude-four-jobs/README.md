# Claude does four jobs: the four setups

The setups from the TEAM reel. A free guide by [Alex Godlewski](https://www.instagram.com/alexgodlewsky/).

Small businesses pay people for four jobs every month: social media, SEO, copywriting and an assistant. Claude can do a lot of the work in each one. This guide gives you the setup and the prompts for all four.

**Honest note first:** Claude helps you do the work. It does not replace a person one to one. It does not post for you, it does not know your customers like you do, and it can be wrong. You read everything before it goes out. The price ranges in the reel are what agencies and freelancers often charge. Your result depends on you.

## What you need

1. A Claude account at claude.ai. Projects work on every plan, including free (free accounts get up to five). Paid plans can hold more files in a project.
2. 30 minutes for each setup.
3. For job 4: a Gmail and Google Calendar account.

## The idea behind all four

Out of the box, Claude is a chat box that knows nothing about you. So for each job you give it three things once: **your voice, your best examples, your rules.** You put them in a **Project**. A Project is a workspace in Claude with its own instructions and its own files. Every new chat inside it starts with that context.

To make one: in Claude, open **Projects**, click **New project**, name it. Open the project, add files under project knowledge, and write the **instructions** (a text box in the project). Use one project per job.

## Job 1: social media manager

**Set up the project "Social Media".**

1. Add to project knowledge: 10 of your best posts (the ones with the most likes, comments or sales), a short file about your business (what you sell, who for, price), and a list of 5 topics you want to be known for.
2. Paste this in the project instructions:

```text
You are my social media manager. You write posts for my business.

Learn my voice from the example posts in the project files. Copy how I sound: sentence length, words I use, words I never use. Write plain English. No hype words. No hashtags unless I ask.

Never make up facts, results, prices or client names. If you need a fact, ask me.

Always give me posts I can paste straight into the app.
```

**Every week, open a new chat in the project and send:**

```text
Plan next week's posts.

This week I did: [what happened in the business]
One offer I want to push: [offer]

Give me 5 posts as a table: day, topic, format (text, carousel or reel), and why it should work for my audience.
Then write the caption for each one in my voice. Give 2 versions of every first line.
For each reel, add a 3 line script.
```

Check every caption. Change anything that does not sound like you. After a week, look at what worked and add the best new posts to the project files.

Claude writes the plan and the words. You still record, take the photos and post.

## Job 2: SEO

SEO means showing up when people search. Today that also means how AI answers (like Google's AI answers and ChatGPT) describe you.

**If you already use the skills in this repo,** the work is done for you. Use [/seo](../../claude/seo) for normal Google results and [/search](../../claude/search) for AI answers. Type the skill name and your website.

**Without the skills,** open a normal chat and paste this. Claude needs to be able to open web pages, so turn on web search first if you see the option.

```text
You are my SEO consultant. My website is [your website]. I sell [what], to [who], in [area].

1. Open my website. List every main page and what it is about.
2. For each page, check: title, meta description, one clear heading, the main service named in plain words, the area named, and a clear next step for the visitor.
3. Search for the 5 questions my customers would type into Google or ask an AI, for example "[best X in town]". Tell me whether my site, or my competitors, show up, and who is named.
4. Say what is missing: pages I should have, questions I do not answer, facts that are not on the site.
5. Rewrite the title, meta description and first paragraph of my 3 most important pages. Keep my voice and do not invent facts.
6. Give me a list of fixes, ordered with the biggest win first, and say which ones I can do myself in under an hour.

Tell me which parts you could not check, and do not guess.
```

Run it again every month. Nobody can promise a ranking, and changes take weeks to show.

## Job 3: copywriter

**Set up the project "Copywriter".**

1. Make a **voice file**. Open any chat, paste 3 to 5 things you wrote that sound like you, and send this:

```text
Read my writing. Write a one page voice guide: how long my sentences are, words I use a lot, words I never use, how I open, how I close, my humor, and 5 rules for writing like me. Add 3 short examples. Do not flatter me.
```

2. Save the answer. Add it to the project knowledge, along with your best 5 emails, ads or sales pages (the ones that got replies or sales) and a file about your offer and your customer.
3. Paste this in the project instructions:

```text
You are my copywriter. Use the voice guide and the examples in the project files. Write plain English a 12 year old can read. Short sentences. No hype words. No made up numbers, reviews or claims. If you are missing a fact, ask me. Always give me 2 versions to choose from.
```

**Prompts to use in the project:**

Email:

```text
Write an email to [who] about [offer]. Goal: [reply / book a call / buy]. Use the same structure as my best emails. Give me 3 subject lines and 2 versions of the body, each under 120 words.
```

Ad:

```text
Write 5 ads for [offer] for [platform]. Each one has a different angle: a pain, a result, a story, a question, a proof. Headline under 40 characters, text under 125 words. Use only facts from my files.
```

Sales page:

```text
Write a sales page for [offer]. Sections: headline, the problem in my customer's words, what I do and how, who it is for and not for, proof from my files, price, the questions people ask, one clear button. Mark every spot where you need proof from me with [PROOF NEEDED].
```

Read it out loud before you use it. If you would not say it, change it.

## Job 4: virtual assistant

This one uses Claude's **connectors**. A connector lets Claude look inside your Gmail and Google Calendar when you ask.

**Turn them on:**

1. In Claude go to **Customize**, then **Connectors**, and connect your Google account. Or click the **+** in a chat, hover over **Connectors** and switch them on.
2. Sign in to Google and allow it.
3. On a Team or Enterprise plan, your organization's owner has to enable Google Workspace connectors first. If Google blocks the connection, a Google Workspace admin may need to allow Claude as a trusted app.

What Claude can do, according to Anthropic's help page: in Gmail it can search and read email, write drafts, and manage labels. In Calendar it can view events, find free times, and create or change events. It can also send email if you allow it, but **keep approval on**: do not let it send without you reading it first. Anthropic says it does not train its models on your Gmail, Drive or Calendar connector data.

**Inbox triage prompt (run every morning):**

```text
Look at my Gmail inbox from the last 24 hours.

Sort every email into 4 groups:
1. Needs a reply from me today
2. Needs a reply, but not urgent
3. For information only
4. Probably junk or a sale pitch

For group 1 and 2, give: who it is from, what they want in one line, and a draft reply in my voice. Save the drafts in Gmail. Do not send anything.
Then tell me the 3 emails that matter most.
```

**Weekly planning prompt (run on Sunday or Monday):**

```text
Look at my Google Calendar for next week and my Gmail from the last 7 days.

1. List every meeting and what I need to prepare for each.
2. Find emails where I promised something or someone is waiting for me.
3. Find 3 blocks of 90 minutes free for focused work and suggest them. Do not add them yet.
4. Give me a plan for each day with the top 3 tasks.
5. Tell me what is too much and what I could cancel or move.

Ask me before you create or change any calendar event.
```

## What to expect

1. **First week:** the output is OK, not great. Fix it, and add your fixes as new examples to the project. This is where it starts to get good.
2. **Claude can be wrong.** Check facts, numbers and names every time.
3. **You are still the owner.** Claude does not post, send or decide. You do.
4. **Privacy:** do not paste anything into Claude that you are not allowed to share, like a customer's private data.

## Where this comes from

- Anthropic help page, Projects: [What are projects](https://support.claude.com/en/articles/9517075-what-are-projects)
- Anthropic help page, Gmail and Calendar connectors: [Use Google Workspace connectors](https://support.claude.com/en/articles/10166901-use-google-workspace-connectors)
- The prompts are mine. Test them on your own business and change them.

Questions? Reply to my DM.
