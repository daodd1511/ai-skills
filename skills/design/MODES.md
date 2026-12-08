# Surface modes

A mode names what success looks like for the person on one surface. Pick the mode
from the surface, not from the product. A developer tool's landing page is Persuade.
The same tool's settings screen is Operate. Its docs are Read.

One project usually has several surfaces in several modes. `DESIGN.md` records the
mode of each surface. When a surface is not listed, choose its mode from the table
below and say which you chose.

| Mode | The person wants to | Typical surfaces |
| --- | --- | --- |
| **Operate** | finish a task | app UI, dashboards, admin, settings, editors, forms, data tables |
| **Read** | understand something | docs, articles, help, changelogs, guides |
| **Persuade** | decide and act | landing pages, marketing, pricing, campaigns, sign-up |
| **Experience** | explore the work itself | portfolios, galleries, showcases, interactive stories |

## What each mode allows

`STANDARDS.md` is the floor for every mode. This table sets how far above the floor
a surface may go. A rule in `DESIGN.md` wins over this table for its project.

| Aspect | Operate | Read | Persuade | Experience |
| --- | --- | --- | --- | --- |
| Ambition | Precision and restraint. Familiar patterns earn their place | Comfort over long reading | A clear point of view, committed fully | The work leads; the interface recedes |
| Typography | One workhorse family is enough. System stacks are fine. Fixed rem scale, ratio 1.125–1.2 | One text face tuned for reading, measure 65–75ch, generous leading | A display face with character plus a quiet text face. Fluid size with `clamp()` is fine | Whatever the work needs |
| Color | Restrained: tinted neutrals and one accent. Accent marks actions, selection and state only | Restrained | Any strategy: committed, full palette, or drenched | Any strategy |
| Density | Dense where the task needs it. Tables at 120ch+ are fine | Low | Low to medium | Set by the work |
| Motion | Feedback and state only, 150–250ms. No page-load choreography | Almost none | One authored moment per page; a hero entrance is fine | Motion can carry the experience, within the floor |
| Layout | Standard structures: top bar, side nav, tabs, panels. Responsive by structure, not by fluid type | One reading path, clear wayfinding | Composition may break the grid on purpose | Composition follows the work |
| Components | Same component vocabulary on every screen. All states present | Clear headings, code blocks, callouts | Rebuild components in the page's own visual language | Minimal chrome |
| Copy | Labels name the action. Errors name the problem and the fix | Plain, structured, scannable | Facts over adjectives; one clear action | Short; the work speaks |

## Operate and Read: the familiarity test

The test: can a person who knows this category trust the interface at once, or must
they pause at every slightly odd component? Product UI rarely fails by looking plain.
It fails by being strange without a reason: decorated buttons, display fonts on
labels, invented controls for standard tasks, motion that delays the task.

- Keep one button shape, one form-control set and one icon style on every screen.
- Give every interactive component all its states: default, hover, focus, active,
  disabled, loading, error. Give every list an empty state that teaches the next step.
- Use a skeleton at the content's size for loading, not a spinner inside the content.
- Exhaust inline and progressive options before you open a modal.
- Let overlays escape their container: use the popover API, `<dialog>`, a portal or
  `position: fixed` when an ancestor has `overflow: hidden` or `overflow: auto`.
- Save delight for rare moments (first run, success), never for every screen.

## Persuade and Experience: commit to a direction

Do these steps before you write code for a new surface that has no established look.
When the surface sits inside an established look, inherit that look and skip to the
build.

1. **Purpose.** Write who must act, what they must believe, and which real proof
   (content, figures, assets) earns that belief.
2. **Direction.** Choose one direction and name it in a phrase: for example
   editorial, industrial, soft and tactile, brutally minimal, retro-technical. Bold
   and refined both work. The requirement is a decision, not intensity.
3. **The one memorable thing.** Name the single element a visitor remembers. Spend
   the effort budget there.
4. **Record it.** Write the direction, the palette strategy, the type pairing and the
   memorable element in `DESIGN.md` › Decisions before you build.

### Category defaults to avoid when the brief leaves the look free

Generated interfaces fall into a few looks whatever the subject. Each one is fine when
the brief asks for it. Choosing one by default means no decision happened.

- Warm cream ground, high-contrast serif display, italic accent, terracotta accent.
- Near-black ground, one neon accent, glowing edges.
- Editorial hairlines, italic display serif, small tracked monospace labels.
- Flat saturated color, black boxes, hard offset shadows, condensed display type.
- White ground with a purple-to-blue gradient and Inter everywhere.

Display faces that models pick by habit, so treat them as already used: Inter (as
display), Space Grotesk, Space Mono, DM Sans, DM Serif, Outfit, Plus Jakarta Sans,
Instrument Sans, Fraunces, Playfair Display, Cormorant, Syne, IBM Plex. This list
applies to Persuade and Experience only. In Operate and Read, a familiar workhorse
face is correct.

## Order of authority

When two sources disagree, the higher one wins:

1. The accessibility floor in `STANDARDS.md` (contrast, focus, zoom, reduced motion).
2. The user's explicit instruction for this task.
3. `DESIGN.md` for this project.
4. This file, for the surface's mode.
5. The rest of `STANDARDS.md`.
