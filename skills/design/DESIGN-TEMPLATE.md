# DESIGN.md format

`design-init` writes this file at the project root. Every design skill reads it
first. Keep the heading names and the marker comment verbatim; the skills search
for both. Delete the guidance lines in angle brackets when you fill a section.

Rules have two parts: the rule and its reason. A rule without a reason gets applied
to cases it does not fit.

```markdown
# Design
<!-- design-skills v1 -->

## Product

<What the product is, in two or three sentences. Who pays, who uses it.>

## Users

<Primary users, their context of use (device, place, frequency), and their expertise.
Only what the user confirmed or the code shows; never invented personas.>

## Surfaces

| Surface | Where | Mode | Notes |
| --- | --- | --- | --- |
| App | `src/app/**` | Operate | Daily use by account managers |
| Marketing site | `apps/web/**` | Persuade | |
| Help center | `docs/**` | Read | |

<Mode is one of Operate, Read, Persuade, Experience. See MODES.md in the design skills.>

## Stack

- UI library: <MUI 6 / Angular Material / PrimeVue / Base UI / none>
- Styling: <Tailwind 4 / CSS modules / SCSS / Emotion>
- Motion tool: <CSS transitions / Motion / Vue Transition / Angular animate.enter>
- Icons: <one library, e.g. Lucide>
- Fonts: <families and where they load>

## Tokens

<Where the tokens live (file paths) and the values agents need most often. Point to
the source file instead of copying a long list; copies drift.>

- Source: <`src/theme.ts`, `tailwind.config.ts`, `styles/tokens.css`>
- Color roles: <background, surface, text, muted text, border, accent, danger, ...>
- Type scale: <sizes and line heights per step>
- Spacing: <base unit and scale>
- Radius: <scale>
- Shadow: <levels>
- Motion: <durations and easings, by name>

## Rules

<Project-specific rules that override the defaults in STANDARDS.md and MODES.md.
learn-taste adds to these sections. Leave a section out until it has a rule.>

### Surfaces

- **Raised surfaces (cards, popovers, menus) use `shadow-raised`, never a solid border.**
  Why: a solid border looks flat and heavy; the shadow adapts to both themes.
  <!-- 2026-11-12: "no, semi-transparent shadow, not a border" -->

### Color

### Typography

### Spacing & layout

### Motion

### Interaction

### Copy

## Decisions

<Dated direction choices and prototype winners, newest first. One entry per decision:
what was chosen, what was rejected, and why.>

- 2026-11-20 · Billing page · Chose "Dense ledger" over "Card summary" and "Timeline".
  Why: account managers compare many invoices at once.
```

## Section rules

- **Surfaces** decides the mode for every task. A path that matches no row has no
  recorded mode; the skill picks one and says so.
- **Tokens** points at code. When code and `DESIGN.md` disagree, code is the truth
  for values, and the skill reports the drift.
- **Rules** holds only rules the user stated or confirmed. Never add a rule because
  it seems like good practice.
- **Decisions** is append-only. A newer decision on the same surface replaces an
  older one; keep the older line and mark it `superseded`.
