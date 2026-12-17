# Notice

This skill vendors the guideline data from JetBrains'
[go-modern-guidelines](https://github.com/JetBrains/go-modern-guidelines)
repository, at commit `155dc7ca10da5e1f6c841503086957b1b37f5815`
(2026-09-10). The license is Apache License 2.0, copyright JetBrains s.r.o.
`LICENSE` holds the full license text.

## Files and changes

| File | Source | Changes |
|---|---|---|
| `assets/guidelines.json` | `internal/guidelines/guidelines.json` | None |
| `scripts/modern_go.py` | `internal/goversion/goversion.go`, `internal/guidelines/guidelines.go`, `internal/cli/cli.go` | Ported from Go to Python so that the skill needs no download or build. `list` and `explain` print the same output as the upstream CLI at this commit. Two behaviors differ: `list` accepts a path that does not exist yet and searches from its nearest existing folder, and flags may follow positional IDs. |
| `SKILL.md` | `plugin/skills/use-modern-go/SKILL.md` | Rewritten. It calls the Python script instead of the CLI launcher. It applies guidelines only to code the agent writes or changes, not to untouched code. |

## Upgrading

1. Copy `internal/guidelines/guidelines.json` from a newer upstream commit
   into `assets/`.
2. Read the upstream `CHANGELOG.md` and the diff of `internal/goversion/` and
   `internal/guidelines/guidelines.go`. Port any change in version detection
   or output format to `scripts/modern_go.py`.
3. Build the upstream CLI at that commit and compare the output of `list`
   for several Go versions and of `explain` for every ID. The two must match:

   ```sh
   GOBIN=/tmp/gmg go install github.com/JetBrains/go-modern-guidelines@<commit>
   diff <(/tmp/gmg/go-modern-guidelines list --go-version 1.26) \
        <(python3 scripts/modern_go.py list --go-version 1.26)
   ```

4. Update the commit and date in this file.
