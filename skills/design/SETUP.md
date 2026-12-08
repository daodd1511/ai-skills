# Design skills: per-project setup

The design skills install globally, but the decisions they need are per project:
which surfaces exist, which mode each one is in, and where the tokens live. That
information lives in `DESIGN.md` at the project root.

## The one-time step

1. Run `/design-init` in the project. It reads the code, asks what it cannot infer,
   and writes `DESIGN.md`.
2. Make sure every agent session loads it. `design-init` proposes this section for the
   project's context file (`CLAUDE.md`, `AGENTS.md`, or both). Keep the marker comment
   verbatim; the skills search for it.

```markdown
## Design
<!-- design-skills v1 -->

Before you build or change UI, read `DESIGN.md`. It records each surface's mode,
the tokens, and the project's design rules.
```

Without this section, an agent that edits UI outside a design skill never reads
`DESIGN.md`, and the rules in it change nothing.

## The skills

| Skill | Use it to |
| --- | --- |
| `design-init` | Write or refresh `DESIGN.md` |
| `design-build` | Build or refine UI in the surface's mode |
| `design-prototype` | Build 3–4 different versions behind a picker, then promote one |
| `design-review` | Critique and audit UI; report findings ranked P0–P3 |
| `break-ui` | Stress a component with worst-case data behind a toggle |
| `fix-layout-shift` | Record, fix and prove layout shifts on a slow connection |
| `learn-taste` | Turn the session's design corrections into `DESIGN.md` rules |

A typical flow: `design-init` once, then `design-prototype` when the direction is
open, `design-build` to implement, `break-ui` and `design-review` before you merge,
and `learn-taste` at the end of a session that had corrections.

## Shared files

Skills reach these files as `../<file>` from their real directory. The install path
(`~/.claude/skills/<name>`) is a symlink, and both the Read tool and Node resolve `..`
as text before they follow it, so `~/.claude/skills/design-build/../MODES.md` points
at `~/.claude/skills/MODES.md`, which does not exist. Each skill therefore runs
`realpath` on its own directory first.

- `MODES.md`: the four surface modes and what each allows.
- `STANDARDS.md`: the rules and values every skill cites.
- `DESIGN-TEMPLATE.md`: the `DESIGN.md` format.
- `scripts/design-lint.mjs`: static checks, Node 18+, no dependencies. Run it in CI
  with `node <path>/design-lint.mjs src`; it exits 2 when it finds an error.

## Sources

The content adapts ideas and material from these MIT and Apache 2.0 projects. See
`NOTICE.md` for what came from where.
