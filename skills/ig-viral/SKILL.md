---
name: ig-viral
description: Find the reels blowing up in a niche right now, explain exactly why each one went viral, and turn the best ones into new scripts in the user's voice. Uses Claude in Chrome on Instagram. Use for 'what's going viral', 'find trending reels in my niche', 'swipe file', 'what should I copy'.
---
# /ig-viral: what's blowing up in your niche

## Needs
Claude in Chrome connected (Customize → Connectors → Claude in Chrome) and the user signed in to Instagram in that browser.

## Steps
1. Ask for the niche and 3-5 accounts they look up to (or find them: search the niche on Instagram and take accounts posting reels weekly).
2. On each account's Reels tab, read the view counts on the last 30 reels. A reel is an **outlier** when its views are at least 3x that account's median.
3. For every outlier (aim for 10), open it and note: the first line spoken, the on-screen text, the format (talking head, green screen, screen recording, B-roll), length, the CTA and the comment count.
4. Say why it worked in plain words: which hook formula from `../ig-reel/hooks.json` it matches, what the open loop is, and what the payoff is.
5. Save `swipe/YYYY-MM-DD.md` in the user's folder: one block per outlier with link, views, multiple (e.g. 5.2x), hook, format, why it worked.
6. Offer to turn the top 3 into new scripts with `/ig-reel`: same structure and pace, the user's own topic, words and examples. Never copy lines word for word; credit the creator in the caption if the idea is clearly theirs.

## Rules
- Read only. Don't like, follow, comment or save anything while researching.
- Views and multiples come from what's on screen. Never estimate a number you didn't see.
