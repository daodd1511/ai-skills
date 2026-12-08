# Design standards

The single source of rules and values for every skill in `skills/design/`. Cite the
values here; do not approximate them. `MODES.md` says how far each mode may go above
this floor, and `DESIGN.md` in the project wins over both, except for the
accessibility floor.

Each rule carries a mode tag when it does not apply everywhere: **[O]** Operate,
**[R]** Read, **[P]** Persuade, **[E]** Experience. No tag means every mode.

`scripts/design-lint.mjs` checks the rules marked *(lint: id)*. Run it before you
hand back UI work: `node <design-dir>/scripts/design-lint.mjs <changed paths>`.

## 1. Accessibility floor

Nothing overrides this section.

- Text contrast is at least 4.5:1; large text (24px, or 18.7px bold) at least 3:1.
  On a colored surface, tint secondary text from that hue; never use plain gray.
- Every interactive element has a visible `:focus-visible` style *(lint: outline-removed)*.
- Never disable zoom *(lint: zoom-disabled)*. If inputs zoom on focus, set their font
  size to 16px.
- Touch targets are 44×44px where possible, never under 24×24px with less than 8px
  between them.
- Every control has an accessible name. Icon-only buttons have `aria-label`.
- Never convey meaning by color alone. Pair color with text, an icon or a pattern.
- Form fields have visible labels, not placeholder-only labels. Each error appears
  under its own field and names the problem and the fix.
- Headings go down one level at a time. Pages have landmarks.
- `prefers-reduced-motion` gets a gentler variant (see 4.7), not a global kill that
  removes useful feedback.

## 2. Craft floor

Check these on the rendered result, not as intentions.

- **States.** Every interactive component has default, hover, focus, active, disabled,
  loading and error states. Every collection has an empty state.
- **Type.** Body measure 65–75ch. Display text at most 6rem. Letter-spacing no tighter
  than -0.04em; tighten large headings to about -0.02em. Balance headings
  (`text-wrap: balance`). Run the real copy at every breakpoint.
- **Spacing.** Tight inside groups, generous between them. More space above a heading
  than below it.
- **Depth.** Shadows have an offset and a soft blur. A semi-transparent shadow
  separates a raised surface better than a solid border.
- **Numbers.** `font-variant-numeric: tabular-nums` for numbers that update or align
  in columns. Format with `Intl.NumberFormat`; pluralize with `Intl.PluralRules`;
  dates with `Intl.DateTimeFormat` and `Intl.RelativeTimeFormat`. Switch from a
  relative to an absolute date after 7 days.
- **Long data.** Text columns in flex or grid get `min-width: 0`. Unbreakable strings
  (emails, URLs) get `overflow-wrap: anywhere`. Fixed-size boxes (avatars, icons)
  get `flex-shrink: 0`. Truncated text always has a way to read the full value.
- **Browser surfaces.** Theme the parts you did not draw: text selection, caret,
  scrollbars, focus ring, underline offset.
- **Icons.** One library, one stroke and weight. No emoji or Unicode glyphs as icons.
- **Layout stability.** Images and embeds have dimensions or `aspect-ratio`. Loading
  states match the final size. `scrollbar-gutter: stable` on `html` when overlays
  lock scroll.

## 3. Visual tells to refuse

These are category defaults, not bans. The brief or `DESIGN.md` can earn any of them
back. Reaching for one when the choice was free means no decision happened.

- Same-size cards of icon + heading + text as the whole page structure. Cards inside
  cards are always wrong.
- The hero-metric template: big number, small label, a row of supporting stats.
- A small label (eyebrow) above every section heading. Section numbers (01 / 02 / 03)
  when the order carries no meaning.
- Gradient text *(lint: gradient-text)*. Use weight or size for emphasis.
- Glass and backdrop blur as decoration rather than as a specific effect.
- A colored bar down one side of a rounded box. Use a full border, a tint or a
  leading icon.
- Hard offset shadows outside a chosen neobrutalist look *(lint: offset-shadow)*.
- Monospace as a costume for "technical". Use it for code, data and measurements.
- Sparklines, progress rings and rounded rectangles that stand in for real content.
- A modal for a task that needs neither interruption nor focus protection. **[O]**
- Light or dark chosen by category. Choose it from where and when people use the
  product.

## 4. Motion

### 4.1 Should it animate?

| How often the person sees it | Decision |
| --- | --- |
| 100+ times a day: keyboard shortcuts, command palette, list navigation | No animation |
| Tens of times a day: hover, frequent toggles | Near-imperceptible: color or opacity only, ≤150ms, or nothing |
| Occasionally: modals, drawers, toasts | Standard animation |
| Rarely: onboarding, success, first run | The place for delight |

Never animate an action the keyboard starts. Name the purpose of every animation:
feedback, spatial consistency, state indication, preventing a jarring change,
explanation, or (rare tier only) delight. No purpose, no animation. Data the person
reads or acts on does not move for style.

### 4.2 Easing

| Situation | Easing |
| --- | --- |
| Entering or exiting | ease-out |
| Moving or morphing on screen | ease-in-out |
| Hover or color change | ease |
| Constant motion (marquee, progress) | linear |
| Anything else | ease-out |

Never use ease-in on UI *(lint: ease-in)*. It delays the first frames, which is the
moment the person watches. When the project has no easing tokens, use these:

```css
--ease-out: cubic-bezier(0.23, 1, 0.32, 1);
--ease-in-out: cubic-bezier(0.77, 0, 0.175, 1);
--ease-drawer: cubic-bezier(0.32, 0.72, 0, 1);
```

When the project already has tokens (an MUI `theme.transitions`, a Tailwind config,
CSS variables), extend them. Never add a parallel set.

### 4.3 Duration

| Element | Duration |
| --- | --- |
| Press feedback | 100–160ms |
| Tooltips, small popovers | 125–200ms |
| Dropdowns, selects | 150–250ms |
| Modals, drawers, sheets | 200–500ms |
| Toasts | up to 400ms |
| Marketing and explanatory **[P][E]** | longer when it explains something |

UI animations stay under 300ms; the rows above are the only exceptions. Exit is
faster than enter (for example 250ms in, 200ms out).

### 4.4 Properties

- Animate `transform` and `opacity`. `clip-path` is also safe. `height` is allowed
  for an accordion only *(lint: layout-transition)*.
- Name the properties; never `transition: all` *(lint: transition-all)*.
- Never enter from `scale(0)` *(lint: scale-zero)*. Start at `scale(0.95)` with
  `opacity: 0`.
- An opacity-only entrance is valid. Add a small transform only when the direction
  carries meaning (where the element came from).
- Popovers, dropdowns and tooltips scale from their trigger (`transform-origin` at
  the trigger, `var(--transform-origin)` in Base UI). Modals stay centered.
- Keep animated blur under 20px.
- Never drive a child's transform through a CSS variable on its parent.
- Pressable elements may scale to 0.97 on `:active` **[O][P]**.

### 4.5 Interruption

- Use transitions, not keyframes, for anything a person can trigger twice in a
  second: toasts, toggles, menus. Transitions retarget; keyframes restart.
- Use springs for gesture-driven motion: `{ type: "spring", duration: 0.5, bounce: 0.2 }`.
  Keep bounce at 0.1–0.3 and only where the motion is playful or physical.
- Slow where the person decides (hold to confirm: 2s linear), fast where the system
  answers (release: 200ms ease-out).

### 4.6 Groups

- One entrance per container. If the panel slides in, its content is already there.
- No stagger on frequent or keyboard-driven UI: menus, dropdowns, tabs, list rows.
- When a stagger is right, keep 30–80ms between items, vary it by importance, and
  never block interaction while it plays.
- An element that leaves stops taking space at once, so siblings close the gap while
  it fades.
- **[O]** No orchestrated page-load sequence. **[P]** One authored page moment, not
  the same fade-in on every section. No scroll-reveal on every card.

### 4.7 Reduced motion and hover

- Under `prefers-reduced-motion: reduce`, drop movement and keep opacity and color
  changes that explain state. Nothing stays hidden.
- Gate hover motion behind `@media (hover: hover) and (pointer: fine)`. Touch devices
  apply hover on tap and keep it.

### 4.8 Framework mapping

| Stack | Tokens | Enter and exit |
| --- | --- | --- |
| React + MUI | `theme.transitions.duration`, `theme.transitions.easing` | MUI `Fade`/`Grow`/`Collapse`, or CSS transitions |
| React (other) | CSS variables or Tailwind config | CSS `@starting-style`, or Motion (`motion/react`) for springs, layout and exit |
| Vue | CSS variables or Tailwind config | `<Transition>` and `<TransitionGroup>` with CSS classes |
| Angular | CSS variables or Angular Material theme | `animate.enter` / `animate.leave` (v20.2+) with CSS classes; `@angular/animations` only in legacy code |
| Plain HTML | CSS variables | CSS transitions, `@starting-style`, WAAPI (`element.animate()`) |

Pick the cheapest tool that works: a CSS transition before a library.

## 5. Mobile web

| Problem | Fix |
| --- | --- |
| Hover stays stuck after a tap | Gate hover styles behind `(hover: hover) and (pointer: fine)` |
| Gray or blue flash on tap | `-webkit-tap-highlight-color: transparent`, plus your own press state |
| Full-height layout is wrong | `100svh` for layout, `100dvh` for full-screen overlays *(lint: vh-height)* |
| Page zooms into an input | Input font size at least 16px |
| Taps feel slow | Feedback on pointer-down; `touch-action: manipulation` |
| Pull-to-refresh fights a scroll area | `overscroll-behavior: contain` on the scroll area |
| Content runs under the notch | `viewport-fit=cover` and `env(safe-area-inset-*)` |
| Long-press selects button text | `user-select: none` on controls only, never on body text |
| A horizontal carousel scrolls the page | `touch-action: pan-y` on the gesture surface |
| Status bar color does not match | `<meta name="theme-color">` per color scheme |

Device emulation in a desktop browser does not reproduce sticky hover, tap delay,
safe areas or the on-screen keyboard. Say which fixes you verified on a device.

## 6. Copy

Copy is part of the design. These tells make text read as generated. One tell proves
little; clusters and repetition are the signal.

- **Words that stand in for a fact** *(lint: copy-slop-word)*: seamless, effortless,
  unleash, supercharge, cutting-edge, game-changing, next-level, world-class,
  state-of-the-art, revolutionary, transformative, elevate, empower, delve, tapestry.
  Replace each with the fact it implies: the step count, the figure, the limit. A
  word that is literal for the trade stays (a seamless knit).
- **Stock lines** *(lint: copy-stock-phrase)*: "In today's fast-paced world", "Look
  no further", "at your fingertips", "Unlock the power of", "Say goodbye to", "It's
  not just X, it's Y".
- **Placeholder residue** *(lint: copy-residue)*: lorem ipsum, `[Company Name]`.
- **Shapes**: two-fragment headings ("Twelve rooms. Three ways to stay.") more than
  once a page; "not X but Y" frames and their substitutes ("rather than", "without
  the"); a row of three round, unsourced figures; three polished testimonials;
  invented specifics added for texture; a joke closing every paragraph.
- **Default cast**: names models reuse (Priya, Marcus, Dana, Aisha; Acme, Northwind,
  Nimbus, Apex). Use names from the brief, or names that fit the product's audience.
- **Process talk**: "Below, you'll find", "Here are 3 reasons". The page never talks
  about itself.

Over-correction is also a tell. Banning em dashes breeds comma splices. Banning
"not X but Y" breeds "rather than". Banning hype breeds calm virtue words (honest,
thoughtful, intentional). The fix is always a fact.

Not tells: plain "is" and "has", a list of three when there are three things, the
client's own words, persuasion on a sales page when it stands on facts.

**[O]** Controls name their action ("Save draft", not "OK"). Errors name the problem
and the recovery. Empty states say what to do next.

## 7. Performance

- Animate composite-only properties (4.4). Name the cause before you change code for
  a dropped frame.
- CSS animations of `transform` and `opacity` stay smooth while the main thread is
  busy; requestAnimationFrame-driven animation does not.
- Use `will-change` only on an element you saw stutter, and remove it at rest.
- Virtualize lists of 1,000+ rows.
- Lazy-load images below the fold; give every image dimensions.
