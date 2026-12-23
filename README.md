# ai-skills

Personal library of authored Claude Code / Codex skills, agents, and
instruction files. Public repo, live-synced via symlinks — this repo is
the source of truth; `~/.claude`, `~/.agents`, and `~/.codex` hold symlinks
pointing here.

No settings, credentials, or machine state live here (see decisions below).
Because the repo is public, no client or work data lives here either: examples
and fixtures use invented projects, never real ticket text, keys, or URLs.

## Layout

```
skills/     - authored skills, shared across agents: symlinked into both
              ~/.claude/skills/<name> and ~/.agents/skills/<name> (the
              latter is a shared cross-provider location — Codex and
              others resolve skills from there; see links.txt)
  workflow/ - the spec-driven workflow: skills that only make sense
              together, plus the two files shared across them
              (SETUP.md, RULEBOOK-TEMPLATE.md). Install paths are
              flat regardless of nesting (~/.claude/skills/spec-plan,
              not .../workflow/spec-plan); skills reach the shared
              files as ../<file> from their realpath (the Read tool
              and Node resolve `..` before following the symlink, so
              the install path alone does not work). Start at
              SETUP.md when adopting
              the workflow in a repo.
  design/   - the design skills, same layout as workflow/: shared
              MODES.md, STANDARDS.md, DESIGN-TEMPLATE.md and
              scripts/design-lint.mjs, reached as ../<file>
claude/
  agents/   - subagent definitions, symlinked into ~/.claude/agents/<name>.md
  plugins/  - authored plugins (own .claude-plugin manifest), symlinked
              into ~/.claude/skills/<name>
  CLAUDE.md - global instructions (working style, git, writing, code
              comments), symlinked into ~/.claude/CLAUDE.md
codex/
  AGENTS.md - Codex copy of the global instructions, symlinked into
              ~/.codex/AGENTS.md and ~/.agents/AGENTS.md
evals/      - skill eval harness (see evals/README.md). Local-only:
              .gitignore keeps it off the remote, because it holds
              fixtures, agent transcripts, and run output
```

## What's in here

| Skill | Notes |
|---|---|
| grill-me | Interview/stress-test a plan until resolved (deliberately spec-agnostic) |
| handoff | Compact a conversation into a handoff doc |
| teach | Multi-session tutor in a teaching workspace: mission, cited resources, a 0–5 skill map with spaced review dates (`SKILL-MAP.md`), Socratic questioning, strict levels, final assessment. Merges ideas from Jane Street's socratic-tutor (see `NOTICE.md`) |
| terse-commit | Ultra-compressed commit message generator |
| pr-create | Write a reviewer-focused PR title and description, then open or update a draft PR after one confirmation. `references/description.md` is the description standard that `spec-phase` follows |
| pr-comment | Word PR review comments and approvals as a teammate would: one or two casual sentences, a soft-question opener, a short reason, empty approval bodies. Wording only; pair it with a review skill such as `code-review` |
| angular-frontend-developer | Angular frontend scaffold |
| react-frontend-developer | React 19 standards, plus references for React Hook Form, TanStack Query, MUI, React Router, and Luxon, read only when `package.json` lists the library |
| vue-frontend-developer | Vue frontend scaffold |
| fresh-review | Fresh-context read-only review of a risky change, on request. Each finding names its cause (`check`, `spec`, `brief`, `one-off`, `unknown`) so `learn` can fix the input that let it through |
| learn | Turn faults that will repeat into rules or checks that later tasks inherit. Sources are user corrections and review findings. Ranks destinations: check, then skill, then context file, then memory. Proposes, then writes only what you approve. `spec-phase` lists its candidates after each phase |
| visualize | Pick the right visual form for data/findings, render as self-contained HTML with a chosen layout and theme. Node-and-edge diagrams come from a JSON spec: `scripts/build.mjs` inlines the renderer and vendored dagre 3.1.1 (MIT); `scripts/check.mjs` screenshots the page and needs Node 22+ and Chrome |
| bro | Restate the last message in plain language, no jargon (`/bro` only) |
| eli5 | Explain a topic to a total beginner as a self-contained HTML page: big pictures, few words |
| qa-handoff | Write and post the "ready for QA" Jira comment for a merged feature ticket. The comment describes what changed and what the ticket delivers, never how to test. A fresh-context pass lists requirements from the ticket alone, so a gap report shows what the code missed before QA sees the comment. `scripts/md2adf.py` converts the draft to Atlassian Document Format; needs `acli` and `gh` |
| map-story-collage | Turn a voiceover into a 1920x1080 collage-style map story video, drawn fully in code on one engraved paper map. `scripts/` holds a complete example to copy and adapt. Needs Python 3, numpy, OpenCV, Pillow, and FFmpeg; fetches Google Fonts and Natural Earth data at setup |
| modern-go | Modern Go idioms for the project's Go version, newest first, with before/after examples. Vendors the rule data from JetBrains' go-modern-guidelines (Apache-2.0, see `NOTICE.md`); `scripts/modern_go.py` reads the version from `go.mod` or `go.work` and works offline. Needs Python 3 |
| reframe | Teach the expert terms for what you are building, borrow terms from neighboring fields, then rewrite your description with them. It opens every link it cites and drops any it cannot confirm. Vendored from Cursor's pstack plugin (MIT, see `NOTICE.md`) (`/reframe` only) |

`skills/workflow/` — the spec-driven workflow, five skills that run as one
pipeline. Setup and the context-file section each project must add
(`CLAUDE.md`, `AGENTS.md`, or both) are in `skills/workflow/SETUP.md`.

| Skill | Notes |
|---|---|
| grill-with-docs | grill-me, plus it maintains the domain model as it goes |
| domain-modeling | Pin down the ubiquitous language; record ADRs |
| spec-plan | Turn a /grill-me PLAN.md into a phased EXECUTION.md |
| spec-phase | Drive phased execution of a spec (start/resume phases) |
| spec-archive | Fold a finished spec's delta into the capability baseline |

`skills/design/` — the design skills. Each project keeps its surfaces, modes,
tokens and rules in a root `DESIGN.md`; every skill reads it first and judges
work by the surface's mode (Operate, Read, Persuade, Experience). Setup and the
context-file section are in `skills/design/SETUP.md`; sources and licenses are in
`skills/design/NOTICE.md`.

| Skill | Notes |
|---|---|
| design-init | Write or refresh `DESIGN.md` from the code plus a few confirmed answers |
| design-build | Build or refine UI in the surface's mode, then check it with design-lint |
| design-prototype | 3–4 divergent variants behind a fixed picker; promote one and record the decision |
| design-review | Critique, audit and motion review ranked P0–P3; read-only until `fix` |
| break-ui | Worst-case data behind a dev-only toggle; report what broke |
| fix-layout-shift | Record shifts on Slow 4G at two widths, fix causes, prove with video. `scripts/shifts.cjs` needs `playwright-core`, Chrome, and system `ffmpeg` for `compare` |
| learn-taste | Turn session corrections into `DESIGN.md` rules with their why (`/learn-taste` only) |

`skills/design/scripts/design-lint.mjs` — zero-dependency static checks (Node 18+)
for motion, accessibility, visual and copy tells. Exits 2 on errors, so it can
gate CI.

`claude/agents/code-locator.md` — read-only subagent for locating code
(file:line lookups) without proposing fixes.

`claude/plugins/codex` — `/codex` command + subagent that shells out to
the OpenAI Codex CLI (`codex exec`). Self-authored, packaged as a plugin
(has its own `.claude-plugin/plugin.json`) rather than a plain skill.

## Deliberately excluded

- **caveman**, **frontend-design** — these came from marketplaces/official
  Anthropic skill packages, not authored here. The local `frontend-design`
  copy is narrowed to Persuade surfaces and defers to `DESIGN.md` and the
  design skills; re-apply that edit after reinstalling it.
- **gh-stack** — GitHub maintains it in `github/gh-stack`, versioned with the
  CLI it documents. The spec workflow defers to it for `gh stack` command
  mechanics and falls back to `--help` when it is missing. Installed with
  `gh skill`, not symlinked; see Bootstrap.
- **settings.json / config.toml / auth.json** — secrets and machine-specific
  paths; never committed.

## Bootstrap (new machine)

```
git clone <repo-url> ~/dev/personal/ai-skills
~/dev/personal/ai-skills/bootstrap.sh
gh skill install github/gh-stack gh-stack --scope user --agent claude-code
gh skill install github/gh-stack gh-stack --scope user --agent codex
```

The last two install GitHub's `gh-stack` skill into `~/.claude/skills` and
`~/.agents/skills`. Updates land without review and `gh skill update` shows
no diff: run `gh skill update gh-stack --dry-run` to see whether one is
available, update, then read the changed files before relying on them.

Reads `links.txt` and symlinks each repo path into its install path.
Idempotent — safe to re-run. If an install path already holds a real file
(not a symlink), the script skips it; move that file into the repo first
(matching the repo-relative path in `links.txt`), then re-run.
