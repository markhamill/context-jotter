#!/usr/bin/env python3
"""Write status/dashboard-generated.md from the front matter in tasks/, decisions/, people/ and goals/.

Usage: python3 scripts/dashboard.py [YYYY-MM-DD]
Defaults to today's date on this machine. Standard library only.
"""
import datetime
import glob
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def parse(path):
    text = open(path, encoding="utf-8").read()
    if not text.startswith("---"):
        return None
    meta = {}
    for line in text.split("---", 2)[1].strip().splitlines():
        if ":" not in line:
            continue
        k, v = line.split(":", 1)
        v = v.strip()
        if len(v) >= 2 and v[0] == v[-1] == '"':
            v = v[1:-1]
        meta[k.strip()] = v
    meta["_path"] = os.path.relpath(path, ROOT)
    return meta


def load(folder):
    out = []
    for p in sorted(glob.glob(os.path.join(ROOT, folder, "*.md"))):
        if os.path.basename(p) == "README.md":
            continue
        m = parse(p)
        if m:
            out.append(m)
    return out


def date(v):
    try:
        return datetime.date.fromisoformat(v or "")
    except ValueError:
        return None


today = date(sys.argv[1]) if len(sys.argv) > 1 else datetime.date.today()
tasks, decisions, people, goals = load("tasks"), load("decisions"), load("people"), load("goals")
open_tasks = [t for t in tasks if t.get("status") not in ("done", "dropped")]


def link(m):
    return f"[{m['_path']}](../{m['_path']})"


def task_line(t):
    d = date(t.get("due"))
    when = f" (due {d.strftime('%a %d %b')})" if d else (f" ({t['due_note']})" if t.get("due_note") else "")
    return f"- **{t.get('id', '?')}** {t.get('title', '')}{when}: `{t.get('status', '')}` {link(t)}"


overdue = sorted([t for t in open_tasks if date(t.get("due")) and date(t.get("due")) < today], key=lambda t: date(t["due"]))
soon = sorted([t for t in open_tasks if date(t.get("due")) and today <= date(t["due"]) <= today + datetime.timedelta(days=14)], key=lambda t: date(t["due"]))
inprog = [t for t in open_tasks if t.get("status") == "in-progress"]
waiting = [t for t in open_tasks if t.get("status") == "waiting"]
open_dec = [d for d in decisions if d.get("status") == "open"]

nudges = []
for p in people:
    stage, last, met, nxt = p.get("stage"), date(p.get("last_contact")), date(p.get("met_on")), date(p.get("next_action_date"))
    if stage == "dormant":
        continue
    if nxt and nxt < today:
        nudges.append((p, f"next action was due {nxt.isoformat()}: {p.get('next_action', '')}"))
    elif stage == "met" and met and (today - met).days > 7 and not last:
        nudges.append((p, f"met {met.isoformat()}, no follow-up yet"))
    elif stage == "in-touch" and last and (today - last).days > 30:
        nudges.append((p, f"no contact since {last.isoformat()}"))

L = ["# Dashboard", "", f"Generated {today.strftime('%A %d %B %Y')}. Don't edit: run `python3 scripts/dashboard.py`.", ""]
L += ["## Overdue", ""] + ([task_line(t) for t in overdue] or ["Nothing overdue."]) + [""]
L += ["## Due in the next 14 days", ""] + ([task_line(t) for t in soon] or ["Nothing dated."]) + [""]
L += ["## In progress", ""] + ([task_line(t) for t in inprog] or ["Nothing in progress."]) + [""]
L += ["## Waiting on someone", ""] + ([task_line(t) for t in waiting] or ["Nothing waiting."]) + [""]
L += ["## People to follow up", ""] + ([f"- **{p.get('name', p['_path'])}**: {why} {link(p)}" for p, why in nudges] or ["Nobody."]) + [""]
L += ["## Goals", ""] + ([f"- **{g.get('id', '?')}** {g.get('title', '')}: `{g.get('status', '')}`, by {g.get('target_date', '?')}" for g in goals] or ["None set."]) + [""]
L += ["## Open decisions", ""] + ([f"- **{d.get('id', '?')}** {d.get('title', '')} {link(d)}" for d in open_dec] or ["None."]) + [""]

os.makedirs(os.path.join(ROOT, "status"), exist_ok=True)
with open(os.path.join(ROOT, "status", "dashboard-generated.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(L))
print(f"dashboard: {len(overdue)} overdue, {len(soon)} due in 14 days, {len(waiting)} waiting, {len(nudges)} follow-ups, {len(open_dec)} open decisions")
