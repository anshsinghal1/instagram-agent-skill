---
name: ig-profile
description: Score an Instagram profile out of 100 and rewrite it so more visitors follow: name field, bio, link, highlights, pinned posts, grid. Use for 'audit my profile', 'rewrite my bio', 'why don't people follow me'.
---
# /ig-profile: profile score + rewrite

## Score (out of 100)
| Part | Points | Full marks when |
|---|---|---|
| Name field | 10 | holds a searchable keyword ("Ansh · AI for business"), not only a name |
| Bio line 1 | 20 | says who you help and the result, in plain words |
| Bio line 2-3 | 15 | proof (real number or credential) + what to do next |
| Link | 15 | one link that goes to the free thing you promise; works on a phone |
| Profile photo | 10 | face, close, bright, readable at thumbnail size |
| Highlights | 10 | 3-5 named ones: start here, results, free stuff |
| Pinned posts | 10 | 3 pinned: best performer, who-you-are, offer/freebie |
| Grid | 10 | last 9 covers have readable titles and one clear topic |

## Steps
1. With Claude in Chrome, open the user's profile (or ask for a screenshot). Score each row and show the table with the total.
2. Write 3 bio options (max 150 characters each, count shown) and a new name field.
3. List the 3 changes that move the score most.
4. Only if the user says yes: open Edit profile in their browser and paste the chosen bio. Show it before pressing Submit. Never change the username.

## Instagram safety (read before any action on a live account)
- Draft first. Nothing gets posted, sent or saved on Instagram until the user says yes to that exact text.
- Stay well under Instagram's action limits: at most 12 DMs, 20 comments and 30 likes an hour, with a random 1-4 minute gap between actions. Instagram blocks accounts that move faster ("Try again later" / "too many actions").
- If Instagram shows any block, warning or "Try again later", stop at once, tell the user, and do nothing on that account for 24 hours.
- Never ask for, type or store the user's password or 2FA codes. Use the browser session they are already signed in to (Claude in Chrome).
