---
name: ig-reel
description: Write a full Instagram Reel script from a topic, link or idea: 5 hooks scored with the 26 formulas, the best one picked, beat-by-beat script with the comment CTA at about 65%, on-screen text and caption. Use for 'write me a reel', 'script this', 'reel about X', 'turn this into a reel'.
---
# /ig-reel: write a reel script

## Inputs
- The topic, link, screenshot or rough idea.
- `voice.md` in the user's project folder if it exists (how they talk, words they use, words they never use). If it doesn't exist, ask 3 quick questions (who they help, how they talk, one phrase they say a lot) and offer to save the answers as `voice.md` from `voice-template.md`.
- Today's swipe file if `/ig-viral` made one (`swipe/YYYY-MM-DD.md`).

## Steps
1. Read `hooks.json` (26 formulas). Write **5 hooks**, each from a different formula, filled only with the user's real topic, numbers and words. Never copy another creator's line.
2. Score every hook: `python3 hookscore.py "<hook>"` (prints a 0-100 score and what to fix). Rewrite anything under 70 and score it again.
3. Pick the winner and say why in one line.
4. Write the script in this order:
   - **Hook** (0-3 s): the winning line + on-screen text (max 12 words, cut off mid-sentence if it helps curiosity).
   - **Setup** (one line on why this matters to the viewer).
   - **Steps / reveal**: short spoken lines, one idea per line, each with what's on screen.
   - **CTA at ~65% of the runtime**: "Comment KEYWORD and I'll send you <the exact thing>." Pick a one-word KEYWORD that names the thing.
   - **Bonus**: one more step or "here's the trick" (5-10 s of extra value).
   - **Close**: one-line repeat of the CTA.
5. Target 30-45 seconds spoken (about 2.5 words a second). Print the word count and estimated length.
6. Write the caption: line 1 = the comment CTA, then the steps as a short numbered list, then 3-5 hashtags.

## Output
Hooks table (hook / formula / score), the script with timings, on-screen text per line, the caption, and the KEYWORD.

## Rules
- No "hey guys", "so today", intros or backstory openers.
- No "It's not X, it's Y" flip lines (they read as AI).
- No made-up numbers or results. If a number isn't the user's, leave it out.
