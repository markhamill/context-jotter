# People

Everyone you meet or work with who you might follow up with. One file per person: `firstname-lastname.md`.

**Front matter:** `type: person`, `name`, `company`, `role`, `stage`, `met_at`, `met_on`, `last_contact`, `next_action`, `next_action_date`, `verified` (true once facts are checked against a real source), `created`, `updated`.

**Stages:** `met` → `in-touch` → `working-together`, or `dormant`.

**Follow-up rules** (the dashboard and Home flag these):
- Met more than 7 days ago with no follow-up.
- `next_action_date` has passed.
- In touch, but no contact for 30 days.

**Capture:** after an event, drop rough notes in `inbox/` (see `templates/meeting-notes.md`). Triage creates or updates each person and sets a follow-up date, three days out if you didn't give one.
