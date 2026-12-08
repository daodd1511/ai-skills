# SKILL-MAP.md Format

`SKILL-MAP.md` lives at the workspace root. It records where the user stands on each
subskill of the mission, with the evidence and the dates that drive spaced review. It is
the state that lets a new session continue without a pasted summary.

## Template

```md
# Skill map: {Topic}

Target: level 4 on every subskill (5 when the user asked for full mastery).

| Subskill | Level | Target | Last checked | Next review | Streak | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| Read a query plan | 3 | 4 | 2026-12-08 | 2026-12-11 | 2 | LR-0004 |
| Choose an index | 1 | 4 | 2026-12-08 | next session | 0 | diagnostic |
| Rewrite a slow join | ? | 4 | — | — | 0 | not placed |
```

For a broad topic, group rows under `## {Branch}` headings and keep one table per branch.
Work on one branch at a time.

## Levels

| Level | Meaning |
| --- | --- |
| `?` | Not placed yet |
| 0 | Unaware |
| 1 | Has heard of it |
| 2 | Can follow along when shown |
| 3 | Can do it with help |
| 4 | Can do it alone, from memory |
| 5 | Can handle edge cases and adversarial questions, and could teach it |

## Columns

- **Subskill**: a concrete thing the user can do, traced to a line in `MISSION.md` ›
  Success looks like. Use the glossary's terms.
- **Level**: changes only on evidence, under the rules in `SKILL.md` › Evaluation.
- **Target**: the level this subskill needs for the mission. Default 4.
- **Last checked**: the date of the last question on this subskill.
- **Next review**: when to re-test it without warning. See Review schedule.
- **Streak**: consecutive successful reviews since the last failure.
- **Evidence**: the learning record that justifies the level, or `diagnostic`.

## Review schedule

After a successful check at level 2 or higher, set the next review from the streak:

| Streak after this check | Next review |
| --- | --- |
| 1 | 1 day |
| 2 | 3 days |
| 3 | 7 days |
| 4 | 14 days |
| 5+ | 30 days |

After a failed review, lower the level by one, reset the streak to 0, and set the next
review to `next session`.

## Rules

- **Update the file in the same turn as the change.** Never keep the map only in the
  conversation.
- **Never raise a level from coverage.** Teaching a subskill does not change its level;
  only the user's answers do.
- **Keep 4–10 subskills per table.** More means the subskills are too small; fewer means
  they hide distinct skills.
- **Revise subskills when the mission changes.** Remove rows that left the mission; keep
  their learning records.
