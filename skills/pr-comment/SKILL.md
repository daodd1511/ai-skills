---
name: pr-comment
description: >
  Words PR review comments and approvals so they read like the user wrote them in a quick
  teammate review, not like an AI summary: one or two casual sentences, soft-question openers,
  a short reason, empty approval bodies. Covers wording only, not what to review; pair it with
  a review skill such as code-review. Use when drafting, rewording, or posting review comments
  or approvals under the user's GitHub account, or when the user says "write the PR comment",
  "draft review comments", "make it sound like me", or invokes /pr-comment.
---

# PR comment style

The comments go out under the user's GitHub account, so they must read like the user. This skill
sets the wording only. Decide what to flag with a review skill first, then word each finding here.

## Rules

- Write one or two sentences. Use no headings, bullets, or bold, and do not recap what the PR does.
- Open with a soft question or suggestion: "Maybe ...?", "Could we ...?", "Can we ...?",
  "Do we need ...?", "I think we can ...", "It would be better if ...", "Seem like ...".
- Give the reason in one short clause with "so", "since", or "That way".
- Wrap identifiers in backticks. Use a ```suggestion block when the fix is a small, exact code change.
- For a repeat of an earlier comment, write only "Same with above" or "Same as the <other file>".
- An occasional "Thanks!" or "Nice touch" is fine. Keep the tone casual, and do not polish the
  grammar too much.
- Leave approval bodies empty. Never write "LGTM, the change correctly ...".
- Put each finding as an inline comment on the exact diff line. Keep long reasoning, tradeoffs, and
  process notes (rebase, CI gaps) in the chat with the user, not on the PR.

## Examples

> Maybe return early here when there's no job, like `add()` does? Right now it carries on with `jobId` undefined, which is harmless but a bit inconsistent.

> Do we need `| null` here? Both callers pass a playlist, and `createShareLink` already requires one.

> If one of the uploads fails, the others may already be saved, so clicking Save again uploads them twice. Maybe drop the uploaded ones from the pending list, or close and refresh the files on error?

> Is the label repeating the section title intended by the design? Also, this `<label>` isn't tied to any control, so maybe a `span` works better here.

> Same as the members tab

## Before posting

1. Show the user every draft with its `path:line`, and post nothing until the user approves.
2. Check that each PR head still matches the commit the comments were written against, and that
   each line anchor still points at the same code.
3. Post each review as an approval or a comment with an empty body, plus the inline comments.
