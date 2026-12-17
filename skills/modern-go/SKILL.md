---
name: modern-go
description: >
  Use before you write, modify, fix, or refactor any Go code, including small
  edits and new packages. Lists the idioms that the project's go.mod or
  go.work version supports, newest first, with before/after examples. Covers
  Go 1.0 through 1.27, including features newer than your training data and
  everything the modernize analyzer targets. Offline; needs python3.
---

# Modern Go

Write Go that uses the newest idioms the project's Go version supports. The
guidelines may describe features newer than your training data. Treat them as
the source of truth for modern Go style.

`<skill-dir>` is the directory that holds this file.

## Before you edit Go code

1. List the guidelines for the file you are about to edit:

   ```sh
   python3 <skill-dir>/scripts/modern_go.py list --file-path path/to/file.go
   ```

   The script takes the version from the nearest `go.mod`, then the nearest
   `go.work`, then `go env GOVERSION`. It reads the `go` directive, not the
   `toolchain` line, because the `go` directive decides which language
   features compile. If you already know the version, pass it instead:
   `list --go-version 1.24`.

2. Read the whole output. Never pipe it through `head`, `tail`, `grep`, or any
   other filter. The list is newest first, and older guidelines still apply.

3. Before you apply or skip a guideline that may fit, get its details and
   examples. Request only the IDs you will evaluate:

   ```sh
   python3 <skill-dir>/scripts/modern_go.py explain errors_as_type atomic_types
   ```

## Applying the guidelines

- Apply a guideline to every line you write or change, even when nearby code
  uses the older pattern.
- Skip a guideline only when it would not compile, would change behavior, or
  does not match the code.
- Do not rewrite code outside your change to adopt a guideline unless the user
  asks for it. Mention the candidates instead. To modernize a whole module,
  `go fix ./...` (Go 1.26 and later) applies the safe rewrites mechanically.
