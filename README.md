# Instagram Agent Skill for Claude

13 free Claude skills that run your Instagram with you: scripts, hooks, captions, carousels, stories, your profile, your week, comments, replies, DMs, repurposing and a monthly audit. Made by [Ansh Singhal](https://www.instagram.com/anshsinghalll/).

## Install (30 seconds)

1. Open Claude and switch to **Code**.
2. Paste this and send it:

   ```
   github.com/anshsinghal1/instagram-agent-skill
   install this skill
   ```

Claude copies the 13 skills into `~/.claude/skills`. Start a new Code chat and type `/` to see them.

**Manual install:**

```bash
git clone https://github.com/anshsinghal1/instagram-agent-skill.git
mkdir -p ~/.claude/skills && cp -R instagram-agent-skill/skills/* ~/.claude/skills/
```

## The 13 skills

| Command | What it does |
|---|---|
| `/ig-reel` | Writes the full reel script, 5 hooks scored with 26 formulas |
| `/ig-viral` | Finds the reels blowing up in your niche and why |
| `/ig-caption` | Writes captions with the comment CTA on line 1 |
| `/ig-carousel` | Plans carousels slide by slide |
| `/ig-story` | Plans today's stories |
| `/ig-profile` | Scores your profile out of 100 and rewrites your bio |
| `/ig-plan` | Plans your week: what to post and when |
| `/ig-human` | Makes anything sound like you, not AI |
| `/ig-comment` | Comments on other people's posts in your niche |
| `/ig-reply` | Replies to your comments |
| `/ig-dm` | DMs and follow-ups |
| `/ig-repurpose` | Turns one video into a week of posts |
| `/ig-audit` | Looks back at what you posted and what worked |

## The trick: let Claude browse Instagram for you

In Claude, go to **Customize → Connectors** and connect **Claude in Chrome**. Then say:

> Find the reels blowing up in my niche right now, figure out exactly why they went viral, and turn them into brand new scripts in my voice.

## Make it sound like you

Copy `skills/ig-reel/voice-template.md` to `voice.md` in the folder you work from and fill it in. Every skill reads it.

## Safety

The skills draft first and only post, comment or DM when you say yes. They stay well under Instagram's action limits and stop if Instagram shows any warning. They never ask for your password.

MIT licence. Free to use and share.
