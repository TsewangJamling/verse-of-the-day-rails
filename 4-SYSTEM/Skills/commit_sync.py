#!/usr/bin/env python3
"""Runs after every git commit (called by the post-commit hook). Usage: python3 -I commit_sync.py [vault]

Acts on the marks Tenzin typed before committing:
  Theravada   runs build_board.py (holds, rejects, used verses, week refill).
  Mahayana, Vajrayana   in Candidates.md:
      > On hold   moves the verse to <Tradition>/On Hold/Held.md with a 'Held on YYYY-MM-DD' line
      > Rejected  moves the verse to <Tradition>/Rejected/Rejected.md
      > Release   (typed under a verse in On Hold/Held.md) puts it back into Candidates.md
      verses already dated in a Week note are removed from Candidates.md.
      A verse marked > On hold or > Rejected inside a Week note is moved the same way; its day stays in the card as an OPEN placeholder
      for Claude to refill (translations needed).
Translations and week building for new approvals are not done here: they need Claude.
"""
import os, re, sys, glob, datetime, subprocess

HERE = os.path.dirname(os.path.abspath(__file__))
V = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(HERE))
TODAY = datetime.date.today().isoformat()
HOLDM = re.compile(r"^>[ \t]*(on hold|hold|⏸)\b.*\n?", re.I | re.M)
RELM = re.compile(r"^>[ \t]*(release|put back)\b.*\n?", re.I | re.M)
REJM = re.compile(r"^>[ \t]*(rejected|✘)\b.*\n?", re.I | re.M)
def read(p): return open(p, encoding="utf-8").read()
def write(p, t):
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8", newline="\n").write(t)

def theravada():
    script = os.path.join(V, "4-SYSTEM", "Skills", "theravada-verse-board", "build_board.py")
    units = os.path.join(V, "3-TRANSFORMATIONS", "Theravada", "Units")
    if not (os.path.exists(script) and os.path.isdir(units)): return
    r = subprocess.run([sys.executable, "-I", script, units], capture_output=True, text=True, encoding="utf-8")
    print("Theravada:", (r.stdout.strip().splitlines() or [r.stderr.strip()])[0])

def title_of(heading):
    return re.sub(r"^## (?:Candidate|Approved) · ", "", heading).strip()

def release(name):
    T = os.path.join(V, "3-TRANSFORMATIONS", name)
    held, cand = os.path.join(T, "On Hold", "Held.md"), os.path.join(T, "Candidates.md")
    if not (os.path.exists(held) and os.path.exists(cand)): return 0
    parts = re.split(r"(?m)^(?=## )", read(held))
    keep, back = [parts[0]], []
    for p in parts[1:]:
        if RELM.search(p):
            b = RELM.sub("", p)
            b = re.sub(r"^Held on [^\n]*\n", "", b, count=1, flags=re.M)
            b = re.sub(r"\n-{3,}\s*$", "", b.rstrip())
            back.append(re.sub(r"^## ", "## Candidate · ", b, count=1))
        else: keep.append(p)
    if not back: return 0
    ct = read(cand).replace("None. Ask Claude for more candidates.\n", "")
    for b in back:
        if b.split("\n", 1)[0] not in ct: ct = ct.rstrip("\n") + "\n\n" + b.rstrip() + "\n"
    write(cand, ct); write(held, "".join(keep))
    print(f"{name}: {len(back)} released back to Candidates")
    return len(back)

def tradition(name, held_text, rej_text):
    T = os.path.join(V, "3-TRANSFORMATIONS", name)
    cand = os.path.join(T, "Candidates.md")
    if not os.path.exists(cand): return
    dated, week_held, week_rej = set(), [], []
    for w in glob.glob(os.path.join(T, "Week *.md")):
        for h in re.findall(r"^## Day \d+ · (.+)$", read(w), re.M):
            dated.add(re.sub(r"^\w+ \d+ \w+ · ", "", h).strip())      # Mahayana and Vajrayana weeks carry a date label
            dated.add(h.strip())
    freed = []
    for w in sorted(glob.glob(os.path.join(T, "Week *.md"))):
        wt = read(w)
        wparts = re.split(r"(?m)^(?=## Day \d+ · )", wt)
        wout, changed = [wparts[0]], False
        for p in wparts[1:]:
            h = p.split("\n", 1)[0]
            mh = re.match(r"## (Day \d+ · (?:\w+ \d+ \w+ · )?)(.+)$", h)
            is_hold, is_rej = bool(HOLDM.search(p)), bool(REJM.search(p))
            if mh and (is_hold or is_rej) and "OPEN" not in h:
                (week_held if is_hold else week_rej).append((mh.group(2).strip(), p))
                wout.append(mh.group(0).split(mh.group(2))[0] + "OPEN\nThe verse here was " + ("held" if is_hold else "rejected") + ". Ask Claude to refill this day from Approved.\n\n")
                freed.append(os.path.basename(w) + " · " + mh.group(1).strip(" ·"))
                changed = True
            else: wout.append(p)
        if changed: write(w, "".join(wout))
    text = read(cand)
    parts = re.split(r"(?m)^(?=## )", text)
    out, held, rej, used = [parts[0]], list(week_held), list(week_rej), 0
    for part in parts[1:]:
        m = re.search(r"(?m)^# (?!#)", part)               # a section heading (# To decide) trailing the last block
        body, tail = (part[:m.start()], part[m.start():]) if m else (part, "")
        heading = body.split("\n", 1)[0]
        title = title_of(heading)
        if HOLDM.search(body): held.append((title, body))
        elif REJM.search(body): rej.append((title, body))
        elif title in dated: used += 1
        else: out.append(body)
        out.append(tail)
    if not (held or rej or used or freed): return
    def block(title, body, extra=""):
        body = HOLDM.sub("", REJM.sub("", body))
        body = re.sub(r"^## [^\n]*\n", "## " + title + "\n" + extra, body, count=1)
        return "\n" + re.sub(r"\n{3,}", "\n\n", body).rstrip() + "\n\n---\n"
    for path, items, head, extra in ((os.path.join(T, "On Hold", "Held.md"), held, held_text, "Held on " + TODAY + "\n"),
                                     (os.path.join(T, "Rejected", "Rejected.md"), rej, rej_text, "")):
        if not items: continue
        old = read(path) if os.path.exists(path) else head
        for title, body in items:
            if "## " + title + "\n" not in old: old += block(title, body, extra)
        write(path, old)
    write(cand, "".join(out))
    print(f"{name}: {len(held)} held, {len(rej)} rejected, {used} used removed from Candidates" + (f"; freed days: {', '.join(freed)}" if freed else ""))

REJ_HEAD = "---\ntitle: {t} rejected verses\n---\n\n# Rejected verses (decided not to use)\n\nVerses Tenzin rejected, with their text. They are never proposed again.\n"
HELD_HEAD = ("---\ntitle: {t}, verses on hold\n---\n\n# On hold\n\nVerses you held wait here with their text and the date they were held. "
             "After 60 days a held verse goes back to the main pool and can be proposed again. To bring one back sooner, type `> Release` under its heading and ask Claude to update.\n")

if __name__ == "__main__":
    theravada()
    for t in ("Mahayana", "Vajrayana"):
        release(t)
        tradition(t, HELD_HEAD.format(t=t), REJ_HEAD.format(t=t))
