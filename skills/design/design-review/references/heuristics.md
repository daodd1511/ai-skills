# Critique rubric

The critique pass in `design-review` uses three lenses. Use all three on a whole
surface; on a single component, use the heuristics only.

## Nielsen's ten heuristics

Score each 0–4. A 4 means excellent, not "good enough". Score only what the target
shows; mark a heuristic `n/a` when the target cannot exercise it.

| # | Heuristic | Look for | 0 | 4 |
| --- | --- | --- | --- | --- |
| 1 | Visibility of system status | Loading, saving and progress feedback; current location; inline validation | Actions produce no visible response | Every action confirms; progress always visible |
| 2 | Match with the real world | The user's terms, natural order, recognizable icons | Internal jargon | The user's language throughout |
| 3 | User control and freedom | Undo, cancel, back, clear filters, escape from flows | The person gets trapped | Undo, cancel and escape everywhere |
| 4 | Consistency and standards | Same words, same components, platform conventions | Looks like several products joined | One predictable system |
| 5 | Error prevention | Constraints, safe defaults, confirmation before destruction, autosave | Errors are easy to make | Errors are nearly impossible |
| 6 | Recognition over recall | Visible options, labels on icons, recent items | The person must memorize paths | Everything is discoverable |
| 7 | Flexibility and efficiency | Shortcuts, bulk actions, saved views | One rigid path | Fast paths that do not burden beginners |
| 8 | Aesthetic and minimal design | Hierarchy, only what the step needs | Everything competes equally | Every element earns its place |
| 9 | Error recovery | Plain messages next to the field, a fix, work preserved | Codes or "Something went wrong" | Names the issue, suggests the fix, keeps the work |
| 10 | Help | Contextual hints, task-based docs | No help | The right hint at the right moment |

Total out of 40 (or out of 4 × the scored count). Bands: 36+ excellent, 28–35 good,
20–27 needs work, under 20 poor.

## Cognitive load

Check eight items; each failure counts one.

- One primary focus per screen.
- Information in groups of four or fewer.
- Related items grouped by proximity, a border or a shared ground.
- An obvious visual hierarchy: one primary element, two or three secondary.
- One decision at a time.
- Four or fewer visible options at a decision point (one primary action, one or two
  secondary, the rest in a menu).
- No need to remember information from an earlier screen.
- Complexity revealed only when needed.

0–1 failures: low load. 2–3: moderate. 4+: high, a P1 finding at least.

## Personas

Walk the primary task as two or three of these. Report concrete red flags, not
general worries. When `DESIGN.md` › Users describes a real audience, add one persona
from it; never invent audience details.

| Persona | Exposes | Red flags |
| --- | --- | --- |
| **Power user**: expert, impatient, keyboard first | Speed and accelerators | No shortcuts, forced tours, slow motion, one-at-a-time work where batch is natural, needless confirmations |
| **First-timer**: new to the category, literal reader | Clarity | Unlabeled icons, jargon, unclear next step, no confirmation of success |
| **Assistive-tech user**: screen reader, keyboard only, 200% zoom | Access | Click-only controls, invisible focus, color-only meaning, unlabeled fields, unannounced state changes |
| **Stress tester**: edge cases on purpose | Robustness | Empty states with no guidance, lost data on refresh, raw errors, silent failures |
| **Mobile, distracted**: one thumb, interruptions, slow network | Reach and resilience | Actions out of thumb reach, lost progress after switching apps, tiny targets, heavy assets |

| Surface | Personas |
| --- | --- |
| Dashboard, admin, data-heavy | Power user, assistive-tech user |
| Forms, wizards, checkout | First-timer, assistive-tech user, mobile |
| Onboarding | First-timer, mobile |
| Landing and marketing | First-timer, stress tester, mobile |
| Docs | First-timer, power user |
