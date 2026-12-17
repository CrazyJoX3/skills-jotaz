---
name: "ig-comunidad"
description: "Instagram engagement pack: write comments on other people's posts, triage and reply to the comments under the user's own posts, and write DMs (keyword delivery, warm first message, collab pitch, two follow-ups). Use for 'comment on this', 'what do I say here', 'reply to these comments', 'someone said X on my reel', 'DM this person', 'outreach message', 'how do I follow up', 'pitch this brand', 'comenta esto', 'responde a estos comentarios', 'qué le escribo por DM', 'mensaje de seguimiento'."
---

# ig-comunidad

Three modes in one skill, adapted from Jake Schincariol's instagram-agent-skill (MIT, https://github.com/Jakeschincariol/instagram-agent-skill): ig-comment, ig-reply and ig-dm. Pick the mode from what the user asked for.

**Hard rules for every mode:** this skill writes; the user posts and sends every word by hand. Never auto-post, never automate comments or outreach, never use a browser tool to publish or send on the user's behalf, never log into Instagram for them or ask for a password. Automated engagement violates Instagram's Terms of Use and gets accounts action-blocked. The only automation that is fine is keyword auto-replies through Instagram's own tools or an approved partner, which fire only after someone comments first.

**Language and voice:** write in the user's language. If a Project is attached, read `instagram/voice.md` first. Before showing anything, humanize it: strip em dashes, stock phrases ("Great post", "Love this", "Gran post", "Me encanta", "Totalmente de acuerdo") and anything that sounds written. If the ig-escribir skill is installed, use its HUMANIZAR mode, including its Spanish-safe setting.

---

## MODE: COMENTAR (was ig-comment)

A comment near the top of a reel with 40,000 views is seen by more people than most accounts' own posts. A generic comment is worse than none.

**Input:** the user pastes the post text or a screenshot with the account name. If a URL cannot be opened, ask them to paste it. Do not scrape the feed.

**Pick one of nine types by what the post is; never default to type 1:**

| # | type | when | shape |
| --- | --- | --- | --- |
| 1 | Add a datum | a claim you can support with a number | "Same for us: 40% of..." |
| 2 | Add the missing case | right but incomplete | "This holds until {condition}." |
| 3 | Respectful disagree | you genuinely think it is wrong | agreement first, then the fork |
| 4 | Extend one line | one line is the good one | quote it, build on it |
| 5 | Ask the real question | the post skipped the hard part | one specific question |
| 6 | The receipt | you have done the thing | what happened, two sentences |
| 7 | The correction | a factual error | right, brief, kind, sure |
| 8 | The reframe | right facts, wrong frame | "Another way to read this:" |
| 9 | The one-liner | presence only | under 10 words, funny or true |

**Rules:** one to three sentences; never open with praise filler or the creator's name plus an exclamation mark; no emoji-only comments and no emoji first; never restate the reel; one idea; say the specific thing; never pitch, link or say "check out my page"; early (first hour) matters most.

**Output:** two options of different types, labelled, plus one line on which to post and why. Never invent having done or seen something.

**Batch mode:** for an engagement round, take 5 to 10 pasted posts and return one comment each. If a Project is attached, keep a running note in `instagram/log.md` of who has been commented on this week, so the same three accounts are not hit every day.

---

## MODE: RESPONDER (was ig-reply)

Replies in the first hour drive reach, and a reply can be a Reel. Sort before writing.

**Input:** pasted comments, ideally with handles, or screenshots. Do not scrape the thread.

**Triage into six buckets and say the counts:**

| bucket | what | gets |
| --- | --- | --- |
| KEYWORD | the word the post asked for | the promised thing |
| LEAD | describes the problem the user solves | a real public answer, then a door |
| SUBSTANCE | data, disagreement, extension | the longest reply |
| QUESTION | a question many people have | a Reel, not just a reply |
| SUPPORT | "🔥", "great post", a tag | a like and 3 to 8 words at most |
| NOISE | spam, bait, bad faith | nothing, or one line and out |

Write in that order and stop when the value stops.

**Reply with a Reel:** when a question has real demand (many likes, recurring), flag it for a video reply, which Instagram attaches to the new Reel as a sticker. Hand it to ig-reel as formula #16.

**How to reply:** answer the actual question in the reply; use their name once, no exclamation mark; match their length. To a critic: concede the true part in their words, then hold the line; never delete, never get defensive, never reply twice on one thread. To a hater: nothing (hide if abusive). To a lead: answer fully in public, then one sentence offering help, not a pitch.

**Keyword comments** are the point of the post: reply to each and send what was promised, by hand or through approved automation. Never bulk-DM people who did not comment.

**Output:** one block grouped by bucket, each reply copy-ready and humanized. Nothing is posted until the user says yes; they paste the replies.

---

## MODE: DM (was ig-dm)

DMs are where money changes hands and where goodwill gets burned. The difference is who moved first.

**Only three kinds are worth writing:**
1. **Reply to a raised hand:** they commented the keyword, answered a poll, replied to a story. About 90% of DMs worth sending.
2. **Warm approach:** someone whose posts the user has genuinely commented on for weeks.
3. **Collab or brand pitch:** a specific proposal to a specific account, with a reason it is them.

If the user wants cold DMs to strangers, say plainly that it is the lowest-yield use of the hour and offer the alternative (comment on those accounts for two weeks first). Write it if they still want it.

**Before writing, ask in one batched question:** who (handle, what they do, what started this), the trigger (the actual reason to message today; if there is none, say there is no message), and what the user really wants.

**Keyword delivery:**
```
{nombre}, aquí lo tienes: {la cosa o el enlace}.

{una línea sobre cómo usarlo}

{una pregunta que se responda en cuatro palabras}
```
Send the thing first, with no gate. Asking qualifying questions before delivering is a bait and switch.

**First message to someone warm:** two to four sentences; reference the specific thing in their words; give before asking; one small ask; no link or calendar in message one; no voice note to a stranger.

**Collab pitch:** four lines in order: what you have watched them do, the specific idea, what they get, what you need from them. Be concrete about who does what.

**Follow-ups, two and only two:** +4 days with something new (never "just bumping this"); +10 days closing the loop, saying the user will stop, and meaning it. Then stop.

**Never:** automate outreach; fabricate having watched something, a mutual or a shared anything; open with "Hey! Quick question" and not ask one; put the pitch in the same message as the compliment.

**Output:** the message, its character count, and the two follow-ups with the day each goes out, all humanized. The user sends every one by hand.