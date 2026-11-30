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
