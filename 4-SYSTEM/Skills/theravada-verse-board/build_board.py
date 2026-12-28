#!/usr/bin/env python3
"""Verse-of-the-day board for the Theravada tradition (all Pali texts), version 4: Candidates.md holds the approved verses; a week is built from them.

Usage:
  python3 -I build_board.py <VOD/Text folder>                      update (moves, Candidates.md, next Week note, Board.md)
  python3 -I build_board.py <VOD/Text folder> --propose            update, then add candidates to decide
  python3 -I build_board.py <VOD/Text folder> --fill FILE.json     update, then write the nine translations
                                                                   (json: {"dhp86": {"zh","hi","ne","ru","th","my","vi","mr"}})
  options: --partial (build the week even with too few approved verses)  --seed N  --today YYYY-MM-DD  --start YYYY-MM-DD

Flow. VOD/Candidates.md has two sections: "Approved" (ready for a week) and "To decide". The user types under a heading:
    > Approved   the verse moves to the Approved section and is translated into the nine other languages
    > On hold    cut and kept, with its text and date, in VOD/On Hold/Held.md; after 60 days it is back in the main pool and can be proposed again (type > Release there to bring it back sooner)
    > Rejected   cut and kept for good in VOD/Rejected/Rejected.md
When enough approved and translated verses are waiting, the script builds the next calendar week (Wednesday to Tuesday;
Day 1 = 04/12/2026, Week 1 = Day 1-5): it picks the verses and gives each a date, no same theme within 4 days, different
themes in a week, near-identical wording 14 days apart, and writes VOD/Week N.md. Marking a dated verse in a Week note
> On hold or > Rejected takes it out, and the next update refills the free day from the Approved section.
A date typed by the user (Published on DD/MM/YYYY) in a Week note is kept.
Length rule: a translation is at most 350 characters.
"""
import re, os, sys, glob, random, collections, datetime, json, calendar

A = sys.argv
folder = A[1].rstrip("/\\")
vod = os.path.dirname(os.path.abspath(folder))
def opt(name, default=None):
    return A[A.index(name) + 1] if name in A else default
seed = int(opt("--seed", 1))
TODAY = datetime.date.fromisoformat(opt("--today")) if opt("--today") else datetime.date.today()
START = datetime.date.fromisoformat(opt("--start")) if opt("--start") else datetime.date(2026, 12, 4)
SEG, BOARD = (os.path.join(folder, f) for f in ("pool.json", "Board.md"))
REJ = os.path.join(vod, "Rejected", "Rejected.md")
USED = os.path.join(folder, "used.txt")
HOLD = os.path.join(vod, "On Hold", "Held.md")
HELD_DAYS = 60   # a held verse goes back to the main pool after this many days
CAND = os.path.join(vod, "Candidates.md")
LIMIT = 350
NAMES = {"dhp": "Dhammapada", "ud": "Udāna", "iti": "Itivuttaka", "snp": "Sutta Nipāta", "dn": "Dīgha Nikāya",
         "mn": "Majjhima Nikāya", "sn": "Saṁyutta Nikāya", "an": "Aṅguttara Nikāya"}
TT = {  # per text: zh, hi/ne/mr, ru, th, my, vi
 "dhp": ("法句經", "धम्मपद", "Дхаммапада", "ธรรมบท", "ဓမ္မပဒ", "Kinh Pháp Cú"),
 "ud": ("自說經", "उदान", "Удана", "อุทาน", "ဥဒါန်း", "Kinh Phật Tự Thuyết"),
 "iti": ("如是語經", "इतिवुत्तक", "Итивуттака", "อิติวุตตกะ", "ဣတိဝုတ္တက", "Kinh Như Thị Ngữ"),
 "snp": ("經集", "सुत्तनिपात", "Сутта-нипата", "สุตตนิบาต", "သုတ္တနိပါတ", "Kinh Tập"),
 "dn": ("長部", "दीघनिकाय", "Дигха-никая", "ทีฆนิกาย", "ဒီဃနိကာယ်", "Kinh Trường Bộ"),
 "mn": ("中部", "मज्झिमनिकाय", "Маджджхима-никая", "มัชฌิมนิกาย", "မဇ္ဈိမနိကာယ်", "Kinh Trung Bộ"),
 "sn": ("相應部", "संयुत्तनिकाय", "Самъютта-никая", "สังยุตตนิกาย", "သံယုတ္တနိကာယ်", "Kinh Tương Ưng Bộ"),
 "an": ("增支部", "अङ्गुत्तरनिकाय", "Ангуттара-никая", "อังคุตตรนิกาย", "အင်္ဂုတ္တရနိကာယ်", "Kinh Tăng Chi Bộ")}
TT2 = {  # per text: Sinhala, Bengali titles
 "dhp": ("ධම්මපදය", "ধম্মপদ"), "ud": ("උදානය", "উদান"), "iti": ("ඉතිවුත්තකය", "ইতিবুত্তক"),
 "snp": ("සුත්තනිපාතය", "সুত্তনিপাত"), "dn": ("දීඝ නිකාය", "দীঘনিকায়"), "mn": ("මජ්ඣිම නිකාය", "মজ্ঝিমনিকায়"),
 "sn": ("සංයුත්ත නිකාය", "সংযুত্তনিকায়"), "an": ("අංගුත්තර නිකාය", "অঙ্গুত্তরনিকায়")}
FIRST_LEN = ((1 - START.weekday()) % 7) + 1
APP = re.compile(r"^>\s*(approved?|✔)\b", re.I | re.M)
REJM = re.compile(r"^>\s*(rejected|✘)\b", re.I | re.M)
HOLDM = re.compile(r"^>\s*(on hold|hold|⏸)\b", re.I | re.M)
RELM = re.compile(r"^>\s*(release|put back)\b", re.I | re.M)
PUB = re.compile(r"(?:^|(?<=\s))published on (\d{1,2})/(\d{1,2})/(\d{4})[ \t]*$", re.I | re.M)
HEAD = re.compile(r"## (?:Day (\d+)|Candidate|Approved) · (.+)")
def read(p): return open(p, encoding="utf-8").read()
def write(p, t):
    os.makedirs(os.path.dirname(p), exist_ok=True); open(p, "w", encoding="utf-8").write(t)

def dindex(date): return (date - START).days + 1
def day_date(d): return START + datetime.timedelta(days=d - 1)
def week_of(d): return 1 if d <= FIRST_LEN else 2 + (d - FIRST_LEN - 1) // 7
def week_days(k):
    a = 1 if k == 1 else FIRST_LEN + 1 + 7 * (k - 2)
    return a, (FIRST_LEN if k == 1 else a + 6)
def dshort(d): x = day_date(d); return f"{x.day} {x.strftime('%b %Y')}"
# Week names: Week 49 (Dec 2026) for 4-8 Dec 2026, then 50, 51 ... The month and the year are those of the majority of the
# week's days; the number goes up by one each week and restarts at 1 when the majority year changes.
FIRST_WEEK_NO = 49
def _maj(k):
    a, b = week_days(k); ds = [day_date(d) for d in range(a, b + 1)]
    ym = collections.Counter((x.year, x.month) for x in ds); yr = collections.Counter(x.year for x in ds)
    y = max(yr, key=lambda t: (yr[t], t)); m = max((t for t in ym if t[0] == y), key=lambda t: (ym[t], t))[1]
    return y, m
def wlabel(k):
    n, py = FIRST_WEEK_NO, _maj(1)[0]
    for i in range(2, k + 1):
        y = _maj(i)[0]; n = 1 if y != py else n + 1; py = y
    y, m = _maj(k); return f"Week {y}-{n:02d} ({calendar.month_abbr[m]} {y})"
_WK = re.compile(r"Week \d{4}-\d{2} \([A-Z][a-z]{2} \d{4}\)\.md$")
def dlong(d): x = day_date(d); return f"{x.strftime('%a')} {x.day} {x.strftime('%b %Y')}"
def display(uid):
    m = re.match(r"([a-z]+)(.*)", uid); return f"{NAMES.get(m.group(1), m.group(1))} {m.group(2)}"
def uid_from_heading(rest):
    for pre, name in NAMES.items():
        if rest.startswith(name + " "): return pre + rest[len(name) + 1:].split(" ")[0]
    return rest.split(" ")[0]

# ---------- pool.json (every verse found in the Pali texts by scan_pali.py) ----------
THEMES = [("Loving-kindness", "loving-kindness|goodwill|kindness|friendly|compassion"), ("Anger & Forbearance", "anger|angry|hatred|hate|resent|patien|forbear|insult"),
 ("Heedfulness", "heedful|diligen|negligen|careless|vigilan|alert"), ("Impermanence & Death", "death|die|dying|impermanen|decay|old age|aging|ageing|mortal|perish|pass away"),
 ("Craving", "craving|desire|thirst|sensual|greed|lust|attach"), ("Wisdom", "wisdom|wise|insight|understand|ignoran|discern|knowledge|clarity"),
 ("Fools & Ignorance", "fool|foolish|ignorant|deluded|stupid"), ("Self-mastery", "tame|restrain|control|master|conquer|discipline|self-"),
 ("Happiness & Peace", "happiness|happy|peace|bliss|tranquil|calm|serene|quench|extinguish"), ("Friends & Company", "friend|company|companion|associat|good people|bad people"),
 ("Speech", "speech|speak|words|lie|lying|gossip|tongue|truth"), ("Generosity", "giving|gift|generos|donat|offering|alms|charity|sharing"),
 ("Effort", "effort|energy|persever|strive|exertion|resolute"), ("Virtue & Conduct", "virtue|ethic|conduct|moral|precept|harm|killing|conscience"),
 ("Karma", "kamma|karma|deed|action|fruit|reap|result of"), ("Purity", "pure|purity|clean|stain|taint|defile|corrupt"),
 ("Path to Freedom", "path|liberat|freedom|release|awaken|crossing|far shore|nibbana|extinguishment"), ("Meditation", "meditat|jhana|absorption|immersion|mindful|concentrat|samadhi"),
 ("Dhamma & Teachers", "teacher|teaching|dhamma|buddha|saṅgha|sangha|monk|mendicant"), ("Contentment & Letting go", "content|letting go|let go|relinquish|renounc|simple|unattach"),
 ("True Worth", "worth|noble|brahmin|true|honour|respect|worthy"), ("Faith & Refuge", "faith|refuge|devotion|confiden|trust"), ("The World", "world|people|society|beings")]
def auto_theme(t):
    t = t.lower(); best = None
    for name, pat in THEMES:
        n = len(re.findall(pat, t))
        if n and (best is None or n > best[0]): best = (n, name)
    return best[1] if best else "The World"
def make_uid(o):
    if o["text"] == "Dhp": return "dhp" + o["ref"].split(" ", 1)[1]
    m = re.match(r"([a-z]+)([\d\-]+)$", o["ref"]); parts = m.group(2).split("-")
    return m.group(1) + (".".join(parts[:-1]) + ":" + parts[-1] if len(parts) > 1 else parts[0])
units, order, rawseg = {}, [], {}
for o in json.load(open(SEG, encoding="utf-8")):
    if o["speaker"] == "no": continue
    uid = make_uid(o); en = " ".join(o["en"])
    units[uid] = {"id": uid, "theme": auto_theme(en), "text": o["text"], "words": set(re.findall(r"[a-zāīūṅñṭḍṇḷṃ’']+", en.lower()))}
    rawseg[uid] = o; order.append(uid)
USED_IDS = set(l.strip() for l in open(USED, encoding="utf-8") if l.strip() and not l.startswith("#")) if os.path.exists(USED) else set()
SKIP = os.path.join(folder, "skip.txt")   # verses checked by Claude and not worth proposing
if os.path.exists(SKIP): USED_IDS |= set(l.strip() for l in open(SKIP, encoding="utf-8") if l.strip() and not l.startswith("#"))
def similar(a, b):
    wa, wb = units[a]["words"], units[b]["words"]
    return bool(wa and wb and len(wa & wb) / len(wa | wb) >= 0.6)

# ---------- block builder (repo text + optional nine translations) ----------
def sect(blk, name):
    m = re.search(r"\*\*" + name + r"\*\*[^\n]*\n(.*?)(?=\n\*\*|\n---|\Z)", blk, re.S)
    return m.group(1).strip("\n").split("\n") if m else []
def dedupe(lines):
    lines = [l for l in lines if l.strip() and "dị bản" not in l]
    for k in range(len(lines) // 2, 0, -1):
        if lines[-k:] == lines[-2 * k:-k]:
            lines = lines[:-k]; break
    return lines
def cap(l):
    for i, ch in enumerate(l):
        if ch.isalpha(): return l[:i] + ch.upper() + l[i + 1:]
    return l
THAI, BUR, DEV, BEN = "๐๑๒๓๔๕๖๗๘๙", "၀၁၂၃၄၅၆၇၈၉", "०१२३४५६७८९", "০১২৩৪৫৬৭৮৯"
def num(n, tbl): return "".join(tbl[int(c)] if c.isdigit() else c for c in n)
def sc_link(uid):
    m = re.match(r"([a-z]+)(.*)", uid)
    if m.group(1) == "dhp": return ""
    return " · [" + uid.split(":")[0] + "](https://suttacentral.net/" + uid.split(":")[0] + ")"
def body_text(uid, tr=None):
    o = rawseg[uid]; pre = re.match(r"[a-z]+", uid).group(0); nn = display(uid)[len(NAMES[pre]) + 1:]
    zh_t, dev_t, ru_t, th_t, my_t, vi_t = TT[pre]; pname = NAMES[pre]
    src = f"**Source:** Pali Canon › {pname} {nn}{sc_link(uid)}" + (f" · {o['title']}" if o.get("title") else "")
    out = [src, ""]
    out += ["**Pali**"] + [re.sub(r"<[^>]+>", "", l) for l in o["pali"]] + [f"{pname} {nn}", ""]
    out += ["**English** (Bhikkhu Sujato, CC0)"] + [cap(re.sub(r"<[^>]+>", "", l).replace("“","").replace("”","")) for l in o["en"]] + [f"{pname} {nn}", ""]
    def draft(label, head, text): return [f"**{label}** (Claude draft · check with a fluent reader)"] + text.strip().split("\n") + [head, ""]
    if tr:
        import opencc
        zt = tr["zh"].strip(); zs = "\n".join(opencc.OpenCC("t2s").convert(l).replace("瞋", "嗔").replace("著", "着") for l in zt.split("\n"))
        out += draft("Traditional Chinese", f"{zh_t} {nn}", zt) + draft("Hindi", f"{dev_t} {num(nn, DEV)}", tr["hi"])
        out += draft("Nepali", f"{dev_t} {num(nn, DEV)}", tr["ne"]) + draft("Simplified Chinese", f"{opencc.OpenCC('t2s').convert(zh_t)} {nn}", zs)
        out += draft("Russian", f"{ru_t} {nn}", tr["ru"]) + draft("Thai", f"{th_t} {num(nn, THAI)}", tr["th"])
        out += draft("Burmese", f"{my_t} {num(nn, BUR)}", tr["my"])
        out += draft("Vietnamese", f"{vi_t} {nn}", cap_lines(tr["vi"]))
        out += draft("Marathi", f"{dev_t} {num(nn, DEV)}", tr["mr"])
        # Sinhala and Bengali: added from 7 Dec 2026; optional so older fill files still work
        if tr.get("si"): out += draft("Sinhala", f"{TT2[pre][0]} {nn}", tr["si"])
        if tr.get("bn"): out += draft("Bengali", f"{TT2[pre][1]} {num(nn, BEN)}", tr["bn"])
    return "\n".join(out).rstrip("\n")
def cap_lines(t): return "\n".join(cap(l) for l in t.strip().split("\n"))
def long_repo(uid):
    n = len(re.sub(r"\s+", " ", " ".join(rawseg[uid]["en"])).strip())
    return [f"English {n}"] if n > LIMIT else []

# ---------- read entries of Rejected / On Hold ----------
def read_entries(path):
    out = collections.OrderedDict()
    if not os.path.exists(path): return out
    for part in re.split(r"\n(?=## )", read(path))[1:]:
        m = re.match(r"## (?:Day \d+ · |Candidate · )?(.+)", part)
        if m: out[uid_from_heading(m.group(1))] = re.sub(r"\n-{3,}\s*$", "", part.rstrip())
    return out

# ---------- read Week notes and Candidates.md ----------
def wnum(p): return next(k for k in range(1, 400) if wlabel(k) + ".md" == os.path.basename(p))
files = sorted((p for p in glob.glob(os.path.join(vod, "Week *.md")) if _WK.search(os.path.basename(p))), key=wnum)
items = collections.OrderedDict()         # uid -> dict(blk, state: dated|bank|cand, date)
rej_new, hold_new = collections.OrderedDict(), collections.OrderedDict()
def take(path, section):
    if not os.path.exists(path): return
    for blk in re.split(r"\n(?=## )", read(path))[1:]:
        blk = re.split(r"\n# (?!#)", blk)[0].rstrip("\n").rstrip("-").rstrip("\n")
        m = HEAD.match(blk)
        if not m: continue
        uid = uid_from_heading(m.group(2))
        if uid not in units or uid in items or uid in rej_new or uid in hold_new: continue
        if REJM.search(blk): rej_new[uid] = blk; continue
        if HOLDM.search(blk): hold_new[uid] = blk; continue
        pm = PUB.search(blk); date = None
        if pm:
            try: date = datetime.date(int(pm.group(3)), int(pm.group(2)), int(pm.group(1)))
            except ValueError: date = None
        if date: state = "dated"
        elif APP.search(blk) or blk.startswith("## Approved"): state = "bank"
        else: state = "cand"
        items[uid] = {"blk": blk, "state": state, "date": date}
for p in files: take(p, "week")
take(CAND, "cand")
bank_order = {u: i for i, u in enumerate(items)}     # approval order = order of reading (Candidates.md Approved section first)
rej_old, hold_old = read_entries(REJ), read_entries(HOLD)
HELDRE = re.compile(r"^Held on (\d{4})-(\d{2})-(\d{2})\s*$", re.M)
def held_date(b):
    m = HELDRE.search(b)
    return datetime.date(*map(int, m.groups())) if m else None
released = [u for u, b in hold_old.items() if RELM.search(b) and u in units]
expired = [u for u, b in hold_old.items() if held_date(b) and (TODAY - held_date(b)).days >= HELD_DAYS and u not in released]
rej_all = set(rej_old) | set(rej_new)
hold_all = (set(hold_old) - set(released) - set(expired)) | set(hold_new)
for u in list(items):
    if u in rej_all or u in hold_all: del items[u]
for u in released:
    blk = re.sub(r"^## (?:Day \d+ · |Candidate · )?", "## Candidate · ", hold_old[u], count=1)
    items[u] = {"blk": RELM.sub("", blk), "state": "cand", "date": None}
# the Approved section of Candidates.md keeps its order; newly approved verses follow in the order they were read
order_bank = [u for u, it in items.items() if it["state"] == "bank"]

# ---------- dates ----------
occ = {}
for u, it in items.items():
    if it["state"] == "dated":
        d = dindex(it["date"])
        if d in occ or d < 1: it["state"] = "bank"; it["date"] = None; order_bank.append(u)
        else: occ[d] = u
def level(d, uid):
    th = units[uid]["theme"]; wa, wb = week_days(week_of(d)); lv = 0
    if any(units[occ[q]]["theme"] == th for q in range(d - 4, d + 5) if q in occ): lv += 100
    if any(units[occ[q]]["theme"] == th for q in range(wa, wb + 1) if q in occ): lv += 10
    if any(similar(uid, occ[q]) for q in range(d - 13, d + 14) if q in occ): lv += 1
    return lv
first_day = max(1, dindex(TODAY))
def open_days(k):
    a, b = week_days(k); return [d for d in range(max(a, first_day), b + 1) if d not in occ]
target = week_of(first_day)
while not open_days(target) and target < week_of(first_day) + 30: target += 1

def translated(it): return "**Hindi**" in it["blk"]

# ---------- fill translations ----------
filled = []
if "--fill" in A:
    for uid, tr in json.load(open(opt("--fill"), encoding="utf-8")).items():
        it = items.get(uid)
        if not it: print("fill: not in play:", uid); continue
        i = it["blk"].find("\n**Source:**")
        pre = "\n".join(l for l in it["blk"][:i].split("\n") if not l.startswith("⚠"))
        new_body = body_text(uid, tr)
        # Tenzin edits the Sujato English by hand (in Candidates or Week cards): keep his English block, never regenerate it
        m_old = re.search(r"(?ms)^\*\*English\*\*.*?(?=^\*\*(?!English)|\Z)", it["blk"][i:])
        m_new = re.search(r"(?ms)^\*\*English\*\*.*?(?=^\*\*(?!English)|\Z)", new_body)
        if m_old and m_new: new_body = new_body[:m_new.start()] + m_old.group(0).rstrip("\n") + "\n\n" + new_body[m_new.end():]
        it["blk"] = pre + "\n" + new_body; filled.append(uid)

# ---------- build the next week from the approved, translated verses ----------
placed, shortfall = [], None
od = open_days(target)
elig = [u for u in order_bank if items[u]["state"] == "bank" and translated(items[u])]
if od and (len(elig) >= len(od) or ("--partial" in A and elig)):
    best = None
    for att in range(60):
        rng = random.Random(seed + att); pr = list(elig)
        if att: rng.shuffle(pr)
        saved = dict(occ); left = list(pr); res = []; tot = 0
        for d in od:
            if not left: break
            u = min(left, key=lambda x: (level(d, x), pr.index(x)))
            lv = level(d, u); tot += lv; left.remove(u); occ[d] = u; res.append((u, d, lv))
        occ.clear(); occ.update(saved)
        key = (tot, att)
        if best is None or key < best[0]: best = (key, res)
    for u, d, lv in best[1]:
        occ[d] = u; it = items[u]; it["state"] = "dated"; it["date"] = day_date(d); placed.append((u, d, lv))
elif od:
    shortfall = (target, len(od), len(elig))

# ---------- propose candidates ----------
proposed = []
if "--propose" in A:
    k = target; od2 = open_days(k); a, b = week_days(k)
    have_n = sum(1 for it in items.values() if it["state"] == "cand")   # undecided only: approved verses waiting do not count (21 Dec 2026)
    want = (10 - have_n) if have_n < 8 else 0
    used = set(items) | rej_all | hold_all | USED_IDS
    pool = collections.defaultdict(list)
    for u in order:
        if u not in used and u not in {x for x in occ.values()}: pool[units[u]["theme"]].append(u)
    rng = random.Random(seed)
    for t in pool: rng.shuffle(pool[t])
    chosen = [u for u, it in items.items() if it["state"] in ("bank", "cand")]
    def tcount(txt):  # verses of this text already chosen or dated nearby: spread the texts evenly
        return sum(1 for u in chosen if units[u]["text"] == txt) * 3 + sum(1 for q in occ if a - 28 <= q <= b + 28 and units[occ[q]]["text"] == txt)
    for _ in range(max(0, want)):
        win = {units[occ[q]]["theme"] for q in range(a - 4, b + 5) if q in occ}
        have = {units[u]["theme"] for u in chosen}
        txts = sorted({units[u]["text"] for us in pool.values() for u in us[-40:]}, key=lambda x: (tcount(x), rng.random()))
        if not txts: break
        want_txt = txts[0]; best = None
        for t, us in pool.items():
            cand_us = [u for u in us if units[u]["text"] == want_txt]
            if not cand_us: continue
            u = cand_us[-1]
            lv = (100 if t in win else 0) + (10 if t in have else 0) + \
                 (1 if any(similar(u, c) for c in chosen + [occ[q] for q in occ if a - 14 <= q <= b + 14]) else 0)
            sp = 0 if rawseg[u]["speaker"] in ("yes", "likely") else 5
            key = (lv + sp, rng.random())
            if best is None or key < best[0]: best = (key, t, u)
        if not best: break
        pool[best[1]].remove(best[2]); chosen.append(best[2]); proposed.append(best[2])
        items[best[2]] = {"blk": None, "state": "cand", "date": None}

# ---------- output ----------
def heading_rest(blk): return HEAD.match(blk).group(2)
def week_header(k):
    a, b = week_days(k)
    return (f"# {wlabel(k)} · {dshort(a)} to {dshort(b)}\n\n"
            "Calendar week (Wednesday to Tuesday), built from the approved verses in Candidates.md. To swap a verse out, "
            "type `> On hold` or `> Rejected` under its heading and ask Claude to update; the free day is refilled. "
            "Pali and English are from the repo; the other languages are Claude drafts to be checked by a "
            "fluent reader. Every translation is at most 350 characters.\n")
def clean(blk, prefix, extra=""):
    rest = heading_rest(blk) if blk else ""
    body = PUB.sub("", blk.split("\n", 1)[1]).lstrip("\n") if blk and "\n" in blk else ""
    return f"## {prefix} · {rest}\n{extra}" + body
dated = collections.defaultdict(list); bank, cand = [], []
for u, it in items.items():
    if it["blk"] is None:
        bad = long_repo(u)
        flag = f"\n⚠ repo translation over 350 characters ({', '.join(bad)}): shorten when translating" if bad else ""
        spk = rawseg[u]["speaker"]
        if spk in ("likely", "unclear"): flag += f"\n⚠ speaker {spk}: check the Buddha is speaking. Lead-in: {rawseg[u]['intro']}"
        it["blk"] = f"## Candidate · {display(u)} · {units[u]['theme']}{flag}\n" + body_text(u)
for u, it in items.items():
    if it["state"] == "dated":
        d = dindex(it["date"])
        dated[week_of(d)].append((d, u, clean(it["blk"], f"Day {d}", f"Published on {it['date'].strftime('%d/%m/%Y')}\n").rstrip("\n")))
for u in order_bank:
    if items[u]["state"] == "bank": bank.append((u, clean(items[u]["blk"], "Approved").rstrip("\n")))
for u, it in items.items():
    if it["state"] == "cand": cand.append((u, clean(it["blk"], "Candidate").rstrip("\n")))
written = []
for k in sorted(set(dated) | {wnum(p) for p in files}):
    ds = sorted(dated.get(k, []))
    text = week_header(k) + ("\n" + "\n\n".join(b for _, _, b in ds) + "\n" if ds else "\nNo verses scheduled for this week yet.\n")
    path = os.path.join(vod, f"{wlabel(k)}.md")
    if not os.path.exists(path) or read(path) != text: write(path, text); written.append(os.path.basename(path))
ctext = ("# Candidates\n\nVerses for the coming weeks. Under **To decide**, type `> Approved`, `> On hold` or `> Rejected` below a "
         "heading and ask Claude to update. Approved verses move up to **Approved**, get translated into the nine other languages, "
         "and Claude builds the next Week note from them (dates included) as soon as there are enough.\n\n"
         "# Approved (ready for a week)\n\n" + ("\n\n".join(b for _, b in bank) + "\n" if bank else "None yet.\n") +
         "\n# To decide\n\n" + ("\n\n".join(b for _, b in cand) + "\n" if cand else "None. Ask Claude for more candidates.\n"))
if not os.path.exists(CAND) or read(CAND) != ctext: write(CAND, ctext); written.append("Candidates.md")
if rej_new:
    old = read(REJ) if os.path.exists(REJ) else "---\ntitle: Theravada rejected verses\n---\n\n# Rejected verses (decided not to use)\n\n"
    for uid, blk in rej_new.items():
        blk = REJM.sub("", re.sub(r"^## (?:Day \d+ · |Candidate · |Approved · )?", "## ", blk, count=1))
        old += "\n" + re.sub(r"\n{3,}", "\n\n", blk).rstrip() + "\n\n---\n"
    write(REJ, old)
if hold_new or released or expired:
    text = ("---\ntitle: " + os.path.basename(os.path.abspath(folder)) + ", verses on hold\n---\n\n# On hold (not decided yet)\n\n"
            "Verses you held wait here with their text and the date they were held. After 60 days a held verse goes back to the main pool and "
            "can be proposed again. To bring one back sooner, type `> Release` under its heading and ask Claude to update; it returns to "
            "Candidates (To decide). To drop one for good, type `> Rejected` instead.\n")
    for uid, blk in hold_old.items():
        if uid in released or uid in expired or REJM.search(blk): continue
        text += "\n" + blk + "\n\n---\n"
    for uid, blk in hold_new.items():
        blk = HOLDM.sub("", re.sub(r"^## (?:Day \d+ · |Candidate · |Approved · )?", "## ", blk, count=1))
        _h, _, _r = blk.partition("\n"); blk = _h + "\nHeld on " + TODAY.isoformat() + "\n" + _r
        text += "\n" + re.sub(r"\n{3,}", "\n\n", blk).rstrip() + "\n\n---\n"
    write(HOLD, text)

# ---------- Board.md ----------
def tr_of(u): return "**Hindi**" in items[u]["blk"]
out = ["---", "title: Theravada calendar", "---", "", "# Theravada: verse of the day calendar", "",
       "Kept by the script, do not edit. Work in Candidates.md and the Week notes.", "", "## Calendar", ""]
last = None
for d in sorted(occ):
    if week_of(d) != last:
        a, b = week_days(week_of(d)); out += ([""] if last else []) + [f"### {wlabel(week_of(d))} · {dshort(a)} to {dshort(b)}", ""]; last = week_of(d)
    u = occ[d]
    out.append(f"- {dlong(d)} · Day {d} · {display(u)} · {units[u]['theme']}" + ("" if tr_of(u) else " · ⏳ to translate"))
out += ["", "## Open days", ""]
for k in range(week_of(first_day), week_of(first_day) + 4):
    od3 = open_days(k); out.append(f"- {wlabel(k)}: " + (", ".join(dshort(d)[:-5] for d in od3) if od3 else "full"))
out += ["", f"## Approved, waiting for a week ({len(bank)})", ""] + \
       [f"- {display(u)} · {units[u]['theme']}" + ("" if tr_of(u) else " · ⏳ to translate") for u, _ in bank]
out += ["", f"## To decide ({len(cand)})", ""] + [f"- {display(u)} · {units[u]['theme']}" for u, _ in cand]
held = [u for u in list(hold_old) if u not in released] + list(hold_new)
out += ["", f"## On hold ({len(held)})", ""] + [f"- {display(u)} · {units[u]['theme']}" for u in held]
out += ["", f"## Rejected: {len(rej_all)} verses (see Rejected.md)", ""]
write(BOARD, "\n".join(out) + "\n")

# ---------- report ----------
print(f"{len(occ)} verses dated, {len(bank)} approved waiting, {len(cand)} to decide, {len(rej_new)} newly rejected, "
      f"{len(hold_new)} newly on hold, {len(released)} released, {len(expired)} back in the pool, {len(proposed)} proposed")
if placed:
    print(f"built {wlabel(week_of(placed[0][1]))}:")
    for u, d, lv in sorted(placed, key=lambda x: x[1]):
        print(f"  {dlong(d)} -> {display(u)}" + ("" if lv == 0 else f"  (rule relaxed, level {lv})"))
if shortfall: print(f"{wlabel(shortfall[0])} needs {shortfall[1]} approved and translated verses, has {shortfall[2]}")
print("Files written:", ", ".join(written) or "none")
print("to translate:", [display(u) for u in items if items[u]["state"] in ("bank", "dated") and not tr_of(u)] or "none")
if proposed: print("proposed:", [display(u) for u in proposed])
if filled: print("translations written for:", [display(u) for u in filled])
