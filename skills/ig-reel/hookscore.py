#!/usr/bin/env python3
"""Score a reel hook 0-100 and say what to fix.  python3 hookscore.py "your hook line" """
import re, sys

BANNED = [r"\bhey guys\b", r"\bso today\b", r"\bin this video\b", r"\bit'?s not .{1,40}, it'?s\b", r"\bgame[- ]?changer\b",
          r"\bunlock\b", r"\bdelve\b", r"\belevate\b", r"\bwelcome back\b"]
LOOP = [r"\?$", r"\bhow\b", r"\bwhy\b", r"\bwhat happens\b", r"\bthis\b", r"\bsecret\b", r"\bnobody\b", r"\bcraziest\b",
        r"\bjust killed\b", r"\bone\b", r"\bnever\b", r"\bstop\b", r"\binstead\b", r"\bbefore you\b"]

def score(h):
    s, notes, t = 0, [], h.strip(); low = t.lower(); words = re.findall(r"[\w$%']+", t)
    n = len(words)
    if 4 <= n <= 12: s += 25
    elif n <= 16: s += 12; notes.append(f"{n} words: cut to 12 or fewer")
    else: notes.append(f"{n} words: far too long for the first 3 seconds")
    if re.search(r"\byou(r|'re)?\b", low): s += 15
    else: notes.append("talk to the viewer: add 'you' or 'your'")
    if re.search(r"\d|\$", t) or re.search(r"\b[A-Z][a-z]+[A-Z]?\w*\b", t[1:]): s += 15
    else: notes.append("be specific: a number, a name or a tool")
    if any(re.search(p, low) for p in LOOP): s += 20
    else: notes.append("open a loop: make them need the next line")
    if not any(re.search(p, low) for p in BANNED): s += 15
    else: notes.append("remove the banned opener / AI phrase")
    if not re.match(r"^(so|hi|hello|today|in this)\b", low): s += 10
    else: notes.append("start on the claim, not a warm-up word")
    return s, notes

if __name__ == "__main__":
    h = " ".join(sys.argv[1:]) or sys.stdin.read()
    s, notes = score(h)
    print(f"{s}/100  {'STRONG' if s >= 80 else 'OK' if s >= 70 else 'REWRITE'}  {h.strip()}")
    for x in notes: print("  - " + x)
