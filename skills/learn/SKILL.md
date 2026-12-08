---
name: learn
description: Turn a fault that will repeat into a rule or a check that every later task inherits. Sources are user corrections and review findings whose cause is a spec, a brief, or a missing check. Names the input that let each fault through, proposes a fix to that input with its source and reason, then stops until the user approves. Use when the user says "learn", "learn from this", "fix the factory", "make this a rule", "don't let this happen again", or invokes /learn, or when spec-phase reports factory candidates. For visual design, motion, or UI copy corrections in a project with DESIGN.md, use learn-taste.
---

# Learn

A review comment fixes one change. The next agent repeats the mistake, because nothing it reads has changed. This skill finds the faults that will repeat, names the input that let each one through, and proposes a fix to that input: a check, a skill, a planning step, or a context file.

It does ONE thing: propose and write rules and checks. It never changes the code under review, and it never writes a rule the user did not approve.

## Hard rules

1. **Every rule has a source.** It traces to something the user said, edited, rejected, or confirmed, or to a review finding the user accepted. Never add a rule because it looks like good practice.
2. **Never invent a why.** If the source gives no reason, propose one marked *inferred* and get it confirmed before you write. A wrong why makes the next agent apply the rule to cases it does not fit.
3. **Propose, then stop.** Present every candidate and write only what the user approves.
4. **A check beats a sentence.** If a violation can be found by matching code or by running something, propose a lint rule, test, type, hook, or eval case. A check runs every time. An agent with a full context skips a sentence.
5. **Tighten before you add.** If a rule already covers the fault, that rule failed. Rewrite it stricter (a number, a path, "never") or promote it to a check. Never add a second rule beside it. Every added rule costs attention on every later task.
6. **Never loosen a check.** Never propose to weaken, skip, or delete a test, lint rule, gate, or eval so that current work passes. If the user wants a check changed, list it under Conflicts for them to decide.
7. **Write for an agent that wasn't here.** No "like we discussed" or "the bug from earlier." Name the class of code, the value, the path, the command.

## Causes

Each fault has one cause: the standing input that should have prevented it.

| Cause | The input that failed | Where the fix goes |
| --- | --- | --- |
| `check` | A violation is mechanically detectable, and no gate caught it | A check, plus a one-line rule that records the why |
| `spec` | The plan, ticket, or checklist item was wrong or left the point open | The step that produced the plan (a planning skill, a plan template, the rulebook), and only when the next plan would have the same gap. Fixing this one plan is the change's job, not this skill's |
| `brief` | A standing instruction (context file, skill, rulebook) was wrong, silent, or too vague to follow | The narrowest file that governs this kind of work. See Phase 4 |
| `one-off` | No standing input would have prevented it | Nowhere. List it under Skipped |

When two causes fit, pick the first in table order. A fault that a check can catch goes to a check even when a brief was also silent.

## Workflow

### Phase 1: Collect

Read these sources:

- **This conversation**, from the first turn. Look for five signals:

  | Signal | Example |
  | --- | --- |
  | Explicit correction | "No, never call the API from the component" |
  | Silent edit | The user changed code you wrote. Find these through notices that a file changed outside your edits, or by diffing the file against what you last wrote |
  | Repeated nudge or correction loop | The same behavior needed two or more attempts. Record where the user landed, not the steps |
  | Revert or rejection | "Undo that", or the user deletes something you added |
  | Confirmed non-obvious choice | "Yes, keep the retry in the client." Record it only if a fresh agent would plausibly do otherwise |

- **Review findings** in this conversation: `fresh-review` output (each finding has a `Cause:` line), `/code-review` output, and a factory-candidate list from `spec-phase`.
- **PR review comments**, when the user names a PR: `gh pr view <n> --comments`, plus `gh api repos/{owner}/{repo}/pulls/<n>/comments` for line comments.
- **Earlier sessions**, when the user names them and you can read the transcripts.

Count a finding only if it was fixed or the user agreed with it. Skip findings that the user rejected.

For each candidate, capture the source (the user's exact words, the diff, or the finding title with `file:line`), what the agent did, what was wanted, any reason given, and the cause.

Skip what does not belong here: content specific to one task, corrections to your understanding of the task, and visual-design taste. Send the taste items to `learn-taste`.

**Completion criterion:** every turn and every review has been read, and every candidate is listed with its source.

### Phase 2: Name the cause and filter

```
Would a fresh agent on a DIFFERENT task in this repo make the same mistake?
├── No → Skipped (one-off)
└── Yes → name the cause, in Causes table order:
    ├── Can a check find the violation? → check
    ├── Did the plan or ticket get the point wrong or leave it open,
    │   and would the next plan do the same? → spec
    └── Otherwise → brief
    Then: does an existing rule, skill line, or check already cover it?
    ├── Yes, and it says the same thing → Rewrite stricter, or promote it to a check
    ├── Yes, and it contradicts → Conflict. Show both. The user picks
    └── No → New
```

A finding's `Cause:` line is the reviewer's view, and the reviewer may not have seen the skills or context files. Confirm the cause against this tree. If you disagree, say so in the report. Resolve `unknown` here.

To find existing rules, search the project context files (`CLAUDE.md`, `AGENTS.md`), the project's skills, the global instructions, the skill that ran the task, and the lint and test configuration.

**Completion criterion:** every candidate ends as Skipped, New, Rewrite, Conflict, or Hand off.

### Phase 3: Generalize and find the why

Pick the narrowest level that would have prevented the mistake on the next, different task:

| Level | Example | Verdict |
| --- | --- | --- |
| Instance | "`refundOrder` checks the idempotency key" | Too narrow. It protects one function |
| Class | "Handlers that write money or durable data take an idempotency key and reject a reused key with 409" | Write this |
| Universal | "Every endpoint is idempotent" | Too broad. It breaks reads and webhooks |

If the same fault came up in two or more different places, that is evidence for the class level. If two levels both seem right, ask.

Write the rule strictly: names and values from this codebase, "always" or "never", no "prefer" or "try to". Use softer wording only when the user framed it as a preference.

Use the user's reason, in their words, when they gave one. For a review finding, the finding's impact is the reason. Otherwise write your best candidate, mark it *inferred*, and add it to the questions.

**Self-test before you propose:** read only the rule and its why, then picture the original task. Would an agent that knows nothing else get it right? If it could still get it wrong, the rule is too vague. Add the value, the path, or the exception.

**Completion criterion:** every kept rule has a level and a why, marked as the user's, the finding's, or *inferred*.

### Phase 4: Decide where it goes

Use the first destination that fits:

| Destination | Use when |
| --- | --- |
| A check: the project's lint config, a test, a type, a hook, or an eval case | A violation is mechanically detectable |
| The skill that runs this kind of task | The fault happens only during that task, such as a commit step or a PR description |
| The project's context file (`CLAUDE.md`, `AGENTS.md`) | The rule applies to any work in this repo |
| The global instructions | The user said the rule applies in every repo. Ask where their global instructions live |
| Agent memory | Last resort: a personal preference that no file above can hold. Memory lives on one machine and is read by one agent |

Apply these constraints:

- **Fix a skill with an eval case first.** If the fault is in a skill and that skill has an eval suite, propose an eval case that reproduces the fault. Write it before the text change, so that a later rewrite cannot undo the fix unnoticed.
- **Change the template, not the copy.** Some files are generated from a template, such as a project's `specs/RULEBOOK.md`. Propose the change to the template. An upgrade overwrites the copy.
- **Change every copy.** If several agents each read their own copy of the same instructions (a `CLAUDE.md` and an `AGENTS.md`), propose the same change to each one.
- **Keep the file loaded.** A rule in a file that no agent loads changes nothing. A rule in a skill works only if the skill's description triggers on the task. Check this, and propose a description change when it would not trigger.
- **Watch the size.** If a context file has grown past about 200 lines, prefer a check or a skill to another line in it.

Match the target file's format and length. Put the source and date in the report and the commit message, not in the target file.

### Phase 5: Report and stop

Present the report below, then stop.

### Phase 6: Write on approval

Write only the approved items, then show the diff of each changed file.

- **A check:** implement it and run it across the codebase. If it flags existing code, report the count and ask whether to make it a warning or fix the violations. Never fix them without asking.
- **An eval case:** run it against the current skill when the harness is available, and confirm it fails before the text change and passes after it.

Never commit. The user decides when to commit.

## Required output format

### Rules to add

| # | Source | Cause | Rule or check | Why | Where |
| --- | --- | --- | --- | --- | --- |
| 1 | fresh-review P1 "Refund retries charge twice" `api/refund.ts:42` | brief | Handlers that write money or durable data take an idempotency key and reject a reused key with 409 | A retried request charges the customer twice | `AGENTS.md` › API |
| 2 | "Never `git add -A`" (said twice) | check | `PreToolUse` hook blocks `git add -A` and `git add .` | *inferred:* a broad add stages unrelated files and secrets | `settings.json` hooks |

### Rewrite stricter

The existing rule, the file and line, and the stricter text.

### Make it a check

Each check with its exact implementation (the rule config, test, hook, or eval case) and what it would flag in the current codebase.

### Needs your answer

Each *inferred* why, each unclear generalization level, each disputed cause, and each global-or-project question. Use one line for each, with your recommendation.

### Conflicts

The existing rule or check, the new source, and which one you would keep.

### Hand off

Visual-design taste for `learn-taste`, one line each.

### Skipped

One line per skipped candidate and why, so the user can override.

Close with: "Say `write all` or `write 1, 3`, and answer the questions above."

If nothing in the sources will repeat, say so in one line. That is a good result, not a failure.

## Invocation variants

| Invocation | Behavior |
| --- | --- |
| `/learn` | Current session, full workflow, stop at the report |
| `/learn pr <n>` | Also read the review comments on PR `<n>` |
| `/learn <sessions>` | Also read the named or most recent N session transcripts |
| `write all` / `write 1, 3` | Write the approved items from the last report |
| `/learn prune <file>` | Read the file and propose merges for duplicates, fixes for contradictions, stricter wording for vague rules, and rules to promote to checks. Same propose-then-stop rule |
