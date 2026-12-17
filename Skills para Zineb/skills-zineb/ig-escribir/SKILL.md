---
name: "ig-escribir"
description: "Instagram writing pack: humanize any draft (strip em dashes, stock phrases, invisible characters, then score it), write and lint captions, build carousels, plan the day's Stories with stickers, and repurpose a long video, podcast or text into a week of posts. Use for 'humanize this', 'does this sound like AI', 'write the caption', 'hashtags', 'carousel', 'slides', 'stories', 'poll idea', 'repurpose this', 'turn this into reels', 'humaniza esto', 'escribe el copy', 'caption para este reel', 'haz un carrusel', 'stories de hoy', 'reutiliza este vídeo'."
---

# ig-escribir

Five modes in one skill, adapted from Jake Schincariol's instagram-agent-skill (MIT, https://github.com/Jakeschincariol/instagram-agent-skill): ig-human, ig-caption, ig-carousel, ig-story and ig-repurpose. Pick the mode from what the user asked for. Reels have their own skill, ig-reel.

Nothing in this skill posts to Instagram. It writes; the user posts.

## Setup: the tools (only for HUMANIZAR and CAPTION)

The humanizer, the detector and the caption linter are real scripts. They are not stored with this skill, so fetch them at the start of a run that needs them, pinned to the reviewed version, into a new empty folder in the scratchpad (or /tmp if there is no scratchpad):

```bash
D=<scratchpad>/ig-tools && rm -rf "$D" && mkdir -p "$D"
git clone --quiet https://github.com/Jakeschincariol/instagram-agent-skill "$D/repo"
git -C "$D/repo" checkout --quiet d03c56bb598be770c60b201f94237e5d1a4268a6
K="$D/repo/skills"
```

If that exact commit is gone, stop and tell the user. Never fall back to a newer, unreviewed version. Run every script with `python3 -I`, from a separate working folder, passing paths as arguments. Never run anything else from the repo.

## Language: the tools were built for English

Tested on Spanish text:
- `humanize.py` with its default lexicon replaces English stock words with English words and breaks Spanish text ("Es crucial" became "Es important"). **For any non-English text, build a typography-only lexicon and always pass it:**

```bash
python3 -I -c "import json,sys;d=json.load(open(sys.argv[1]));[d.__setitem__(k,[] if isinstance(d[k],list) else {}) for k in ('words','phrases','structures')];json.dump(d,open(sys.argv[2],'w'),ensure_ascii=False)" "$K/ig-human/slop.json" slop-es.json
python3 -I "$K/ig-human/humanize.py" draft.txt -o clean.txt --lexicon slop-es.json --report
```

  That still removes invisible characters, em dashes, curly quotes and ellipsis characters, and touches no words.
- `detect.py` scores VOICE, SLOP and SPECIFICITY from English word lists, so on Spanish its score is not meaningful. Do not show it as a verdict on non-English text; do the structural review by hand instead.
- `caption.py` works on Spanish for length, the 125-character feed preview, links, emoji and hashtag count, but it misses Spanish calls to action ("Comenta CONTRATO" reads as no ask) and cuts hashtags at accented letters (#málaga shows as #m). Treat those two lines as unreliable and check them yourself.

Write everything in the user's language.

## Voice and saved files

If a Project is attached, read the Project doc `instagram/voice.md` (the user's voice profile) before writing, and `instagram/plan.md` or `instagram/log.md` when relevant. If there is no voice profile, write from what the conversation and memory show about how the user talks, and offer to build one from three of their own captions or reels.

---

## MODE: HUMANIZAR (was ig-human)

Strip the machine fingerprint out of a draft. Run it before showing any caption, script, comment, reply or DM.

```bash
python3 -I "$K/ig-human/humanize.py" draft.txt -o clean.txt --report      # English
python3 -I "$K/ig-human/humanize.py" draft.txt -o clean.txt --lexicon slop-es.json --report   # other languages
python3 -I "$K/ig-human/detect.py" draft.txt clean.txt                     # before/after, English only
```

**Fixed automatically:** invisible characters (zero-width spaces and joiners, soft hyphens, byte-order marks, tag characters, non-breaking spaces); typography (em dash to comma, en dash to hyphen, curly to straight quotes, ellipsis to three dots); and, in English only, a 154-term lexicon of stock words and phrases including the Instagram block ("stop scrolling", "in today's video", "follow for more", "tag someone who needs this").

**Flagged, not fixed, and rewritten by you by hand** (in any language): "It's not just X, it's Y" / "no es solo X, es Y"; rule-of-three triads; one-word rhetorical question lines ("¿El resultado?"); the video preamble ("in this video", "en el vídeo de hoy", "hoy te traigo"); emoji bullet lists; three shouted words in a row; hashtag walls; reflex bait ("follow for more", "sígueme para más", "etiqueta a alguien", "dale like si"); every sentence the same length; no concrete numbers or names.

**Order:** humanize, rewrite the flagged structures yourself, re-check, and show the cleaned text. Two rounds is normal; five means the draft needs rewriting, not more passes.

**Say it honestly:** these are local heuristics, not GPTZero, Originality or any detector API. Never tell the user a text is undetectable.

---

## MODE: CAPTION (was ig-caption)

```bash
python3 -I "$K/ig-caption/caption.py" caption.txt --keywords "término uno,término dos"
```

It prints the caption the way the feed does: the first 125 characters in a box, everything else behind the tap. Read that box first.

**Decide the job first and say which:**
- **Job A, the video already hooked them** (a Reel with a strong hook). The caption is not a second hook. Its job is the ask, the context for the ask, and the words people search.
- **Job B, the caption is the content** (photo, single image, carousel). Line one is the hook: concrete, short, cut off at a cliff rather than mid-clause.

**Shape:** line 1 in the 125 visible characters (Job A: the ask; Job B: the hook), never a greeting, hashtag or emoji first. Body of two to six short paragraphs with the search terms in them. One ask. Up to five hashtags on their own line at the bottom, or none. 2,200 is the limit and almost nothing needs it.

**Hashtags:** Instagram capped them at five per post on 18 December 2025, and has said they are labels, not a reach lever. Up to five, specific. Cut #viral, #fyp, #explorepage, #foryou.

**Search terms beat hashtags:** Instagram search reads caption text, so put the two or three phrases the user wants to be found for into normal sentences. Ask for them and pass them to the linter.

**Rules:** no link in the caption (not clickable; bio or DM); one ask; a keyword ask uses one sayable word with no spaces, said in the video too; emoji as punctuation, not decoration; write alt text for carousels and photos; if there is a link, write the first comment separately.

**Loop:** decide Job A or B, draft, humanize, lint with the user's search terms, fix every FAIL and decide each WARN out loud, then print the copy-ready block and:

```
CAPTION LISTO
job:        A - el reel lleva el gancho
visible:    118 de 125 caracteres antes del corte
ask:        una, comenta CONTRATO
hashtags:   3
búsqueda:   "conseguir clientes" en la línea 3
linter:     READY
```

---

## MODE: CARRUSEL (was ig-carousel)

Carousels are the highest-dwell format, and Instagram can show one again from a later slide, so slide two must stand on its own. Use a carousel when the idea has sequence and needs re-reading (steps, a framework, before/after, a list worth a screenshot). Use a Reel for motion, a face or a visible payoff. One single claim is neither: send it to ig-reel.

**Structure, 6 to 10 slides** (cap 20; under 5 the swipe never starts):
1. COVER: the hook in 6 words or fewer, legible at grid thumbnail, one line of promise under it.
2. THE STAKE: why it matters, one sentence; a second cover, so not setup.
3 to N. One idea per slide: a 3-7 word headline, at most 25 words under it.
N+1. RECAP: the whole thing as a list, the screenshot slide.
LAST. CTA: one action.

**Rules:** the cover is 80% of the result; build at 1080x1350 and keep cover text clear of the outer 120 px; number the slides (3/8); no paragraph slides; the recap must read with no context; the handle small on every slide; alt text on the cover at minimum.

**Files:** HTML, one section per slide at 1080x1350, one accent colour, type no smaller than 32px; use the user's brand or design system if there is one. Render only after the user approves the copy.

**Output:** slide-by-slide copy first as a numbered list, then the caption (Job B), both humanized. Nothing is uploaded.

---

## MODE: STORIES (was ig-story)

Stories reach followers, not strangers: the job is depth, not reach, and they are the only surface where a tap becomes a conversation.

**Daily shape, 3 to 7 frames:** 1 the open (something happening today, a face or a hand); 2-3 the content (process, result, mistake); 4 the ask (one sticker); 5 the close (answer, outcome or tomorrow's setup). Put the ask at frame 4, not 7.

**Stickers:** poll for cheap volume; question box to harvest the audience's exact words (feed answers to ig-reel as formula #16); quiz to correct a common misconception; slider for fun only; link for somewhere real to go; countdown for a launch or deadline; add-yours occasionally for reach.

**Rules:** face or hand in frame 1; one idea per frame; on 1080x1920 keep text between y=250 and y=1600; talk to one person; never repost a feed post with no comment; sell in stories (three frames of context, one of offer, one of proof).

**DM funnel, honestly:** a story names a problem, a poll or question box lets people say "that's me", and the user replies to each one. They act first, then the user replies. Keyword auto-replies through Instagram's own tools or approved partners are fine; bulk DMs to people who did not interact are not.

**Output:** frames in order with what is on screen, what is said, which sticker, and what to do with the answers.

---

## MODE: REUTILIZAR (was ig-repurpose)

One long asset (video, podcast, livestream, newsletter, article, client call) holds four to six posts. Read the whole thing first. If it is the user's own video, ask for the file too: their real footage beats a re-record.

**Extract, do not summarise.** List with counts: claims (sentences that start an argument), numbers, stories (a person, a scene, a cost), mechanisms ("the way this actually works is..."), mistakes, and quotable lines. Fewer than four items means the source is thin: say so.

**Format per extract:** claim, mistake, story to a Reel; mechanism or numbered list to a carousel; a quotable line to a story frame.

**Build the week:** each post stands completely alone (never "as I said in my last video"); give each a different hook formula from ig-reel's hooks.json; strongest claim first, story midweek, mechanism last; with the user's own footage, cut on the sentence.

**Output:** the source, what was found with counts, and the week as a table. Then draft one post at a time on request, through ig-reel and humanizing. Never dump four finished scripts at once.