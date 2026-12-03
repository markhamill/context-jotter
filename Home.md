# Home

## Focus this week
*Updated 2 Dec 2026 (example: Claude rewrites this for you)*

1. **Thu 10 Dec: demo at the meetup ([[tasks/T01-demo-at-meetup|T01]]).**
2. **Decide free or paid beta ([[decisions/D01-free-or-paid-beta|D01]]), so the landing page can be finished ([[tasks/T02-landing-page|T02]]).**
3. **Follow up with Jo: the beta link is overdue ([[people/jo-rivera|Jo Rivera]]).**

## Overdue
```dataview
TABLE WITHOUT ID file.link AS Task, title, due, status
FROM "tasks"
WHERE due AND date(due) < date(today) AND status != "done" AND status != "dropped"
SORT due ASC
```

## Due in the next 14 days
```dataview
TABLE WITHOUT ID file.link AS Task, title, due, status
FROM "tasks"
WHERE due AND date(due) >= date(today) AND date(due) <= date(today) + dur(14 days) AND status != "done" AND status != "dropped"
SORT due ASC
```

## In progress or waiting on someone
```dataview
TABLE WITHOUT ID file.link AS Task, title, status, due_note AS "Note"
FROM "tasks"
WHERE status = "in-progress" OR status = "waiting"
SORT file.name ASC
```

## Follow-ups due
```dataview
TABLE WITHOUT ID file.link AS Person, company, next_action AS "Next", next_action_date AS "When"
FROM "people"
WHERE next_action_date AND date(next_action_date) <= date(today) + dur(7 days) AND stage != "dormant"
SORT next_action_date ASC
```

## Goals
```dataview
TABLE WITHOUT ID file.link AS Goal, measure, target_date AS "By", status
FROM "goals"
WHERE id
SORT id ASC
```

## Open decisions
```dataview
TABLE WITHOUT ID file.link AS Decision, title, due
FROM "decisions"
WHERE status = "open"
SORT due ASC
```

## Recent ideas
```dataview
LIST
FROM "ideas"
WHERE file.name != "README"
SORT file.name DESC
LIMIT 5
```

---

**Where things live:** `tasks/`, `decisions/`, `people/`, `goals/` and `ideas/` hold one file per item. Drop rough notes in `inbox/` and Claude files them. `context/` is about you. `templates/`, `scripts/`, `status/`, `.claude/` and `CLAUDE.md` are machinery: you can ignore them.
