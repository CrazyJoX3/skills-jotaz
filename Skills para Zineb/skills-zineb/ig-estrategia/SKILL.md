---
name: "ig-estrategia"
description: "Instagram strategy pack: research what is working in a niche (outlier ranking and swipe file), score and rewrite a profile out of 100, plan the posting week with an engagement list, and audit past posts to find what to stop and do more of. Use for 'find viral videos', 'what's working in my niche', 'swipe file', 'optimize my profile', 'fix my bio', 'plan my week', 'content calendar', 'what should I post', 'audit my content', 'read my analytics', 'qué funciona en mi nicho', 'mejora mi perfil', 'planifica mi semana de contenido', 'analiza mis publicaciones'."
---

# ig-estrategia

Four modes in one skill, adapted from Jake Schincariol's instagram-agent-skill (MIT, https://github.com/Jakeschincariol/instagram-agent-skill): ig-viral, ig-profile, ig-plan and ig-audit. Pick the mode from what the user asked for.

Nothing here posts, follows, likes, schedules or messages anything. It reads and plans; the user acts. Never log into Instagram for the user or ask for a password.

## Setup: the tools (only for VIRAL and PERFIL)

Fetch the reviewed version into a new empty folder in the scratchpad (or /tmp if there is no scratchpad):

```bash
D=<scratchpad>/ig-tools && rm -rf "$D" && mkdir -p "$D"
git clone --quiet https://github.com/Jakeschincariol/instagram-agent-skill "$D/repo"
git -C "$D/repo" checkout --quiet d03c56bb598be770c60b201f94237e5d1a4268a6
K="$D/repo/skills"   # ig-viral/swipe.py, ig-reel/hooks.json, ig-profile/rubric.json
```

If that exact commit is gone, stop and tell the user; never use a newer, unreviewed version. Run scripts with `python3 -I`, from a separate working folder, with paths as arguments.

**Language:** `swipe.py` names hook formulas and scores hooks with English word lists, so Spanish hooks come out unclassified or under-scored. For non-English hooks, add an English translation to the TSV for scoring and say so. Write all output in the user's language.

## Saved files

If a Project is attached, these live as Project docs: `instagram/voice.md`, `instagram/swipe.md`, `instagram/plan.md`, `instagram/log.md`. Read what exists before planning; write the swipe file and the plan there. Without a Project, show the content and offer to save it.

---

## MODE: VIRAL (was ig-viral)

The research mode. Run it monthly, not daily.

**Raw views are not evidence.** Rank on the outlier multiple: views divided by that account's own recent median. Above 3x is a signal; below 1.5x is a normal day. Collect accounts within about 10x of the user's own size.

**Step 1, pick accounts (6 to 12):** 4 direct (same niche, slightly ahead), 4 adjacent (different niche, same audience), 2 to 4 outsized (format only). Also ask the user to open their own Saved collection.

**Step 2, look.** Use whatever browser this session has, with the user present and already logged in. Ten accounts, a dozen reels each, at human speed. Reading, not scraping: no crawler, no scraping service, nothing looped in the background. Copy the formula, never the video, and attribute every row. Capture per reel: account, followers, median (middle of the last 12 reels), views, the hook verbatim, the first on-screen text, length, the CTA. If Instagram will not show enough, YouTube Shorts are a legitimate public second corpus; `yt_dlp` may not be reachable from this workspace, in which case ask the user to paste.

**Step 3, rank.** Fill a TSV with header `account followers median views hook` (tab-separated) and run:
```bash
python3 -I "$K/ig-viral/swipe.py" captured.tsv --hooks "$K/ig-reel/hooks.json" --out swipe.md
```

**Step 4, report three things:** which formulas over-index in the top third (with counts; two appearances is not a finding); what the top third share structurally (hook length, visual payoff, moving first frame, where the ask is); and the unclassified rows, read by hand. State the sample size and confidence plainly.

**Step 5:** for the top three formulas, write the user's own version, a hook they could say tomorrow, and hand it to ig-reel. Save the swipe file.

---

## MODE: PERFIL (was ig-profile)

The profile is a decision screen reached from one reel, with about three seconds to answer: is there more of that here, and is it for me.

**Input:** name field, handle, bio, link destination, highlight names, what is pinned, first nine grid covers. A screenshot of the top of the profile plus two grid rows is enough.

**Score it** against `$K/ig-profile/rubric.json` (twelve items, 100 points, each with what full marks looks like and how it fails). Show the table and total. Be honest: most profiles land in the 30s and 40s.

**Rewrite in order of points lost:**
1. Name field (30 characters, the one search matches): `{Nombre} | {lo que hace, en palabras que se buscan}`. Three options.
2. Bio line one: who it is for and what changes. Then one proof or one plain offer.
3. Pinned three: best proof, clearest offer explanation, best introduction. The highest-leverage fix.
4. Highlights: four to six, named for buyer questions (Precios, Resultados, Cómo funciona, Sobre mí).
5. Link: one destination that matches the bio's promise.
6. Grid covers: chosen, with about four words of text, readable at thumbnail.

**Output:** score table, rewrites as copy-ready blocks in fix-first order, humanized, then an honest re-score and what the rest needs.

---

## MODE: PLAN (was ig-plan)

Run once a week, on the same day. Read the voice, swipe file and log if they exist. Otherwise ask for: what the user sells and to whom; three or four themes; what actually happened this week (a client, a number, a mistake, something built); ten accounts worth being visible to.

**What to post:** four to five posts a week, at least three Reels, never two of the same type back to back.

| type | share | job |
| --- | --- | --- |
| Proof | 1/week | something that happened, with a number. Reel. |
| Teach | 1-2/week | one thing to do today. Reel or carousel. |
| Opinion | 1/week | a position that could lose followers. Reel. |
| Story | 1/fortnight | a scene with a cost. Reel. |
| Offer | 1/fortnight | what is sold, said plainly. Carousel or stories. |

For each slot give the theme, a specific angle from this week, the format, and the hook formula number from ig-reel. An angle, not a topic.

**When:** when the audience is awake and not at work. Say plainly that the hour matters far less than the first two seconds.

**Engagement round, 20 minutes a day before posting:** 10 accounts: 5 reach, 3 peers, 2 buyers (comment for weeks before any DM, never pitch in a comment). Hand the list to ig-comunidad.

**Output:** the week as a table plus stories and the engagement list; save it as the plan. "Say 'escribe el martes' and I will draft it." Nothing is scheduled anywhere.

If the user also keeps a task system (for example Notion), offer once to add the week's posts there as tasks.

---

## MODE: AUDITORÍA (was ig-audit)

The user's own last 30 posts are the only honest evidence.

**Input:** per-post insights (views, reach, interactions, watch time, saves, shares, follows, non-follower share), or retention graphs of best and worst reels, or just posts with view counts. Screenshots are fine. Read `instagram/log.md` if it exists.

**Measure, showing the working:** outlier multiple (views / own median); non-follower reach %; hold at 3s (the hook's grade); average watch time; sends per reach (the strongest signal); follows per reach. Rank by outlier multiple and sends per reach, not views.

**Find the pattern** between top five and bottom five, in this order: hold at 3s, hook formula, format, length band, theme, whether the user replied in the first hour, and day/time last. State each finding with its evidence and confidence; with 6 posts, say there is no pattern yet.

**The distinction that saves months:** views and no follows is a profile problem (go to PERFIL); no views is a hook problem.

**Output:** top 5 and bottom 5 with the metrics, what the data says, then one STOP and one DO MORE. Feed the conclusions into PLAN and VIRAL.