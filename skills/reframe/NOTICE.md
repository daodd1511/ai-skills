# Notice

This skill vendors the `reframe` skill from the pstack plugin in Cursor's
[plugins](https://github.com/cursor/plugins/tree/main/pstack) repository, at
commit `9e278fe4d4ecd8bfe98b1b79bf4be662efb338cc` (2026-11-24). The license is
the MIT License, copyright (c) 2026 Lauren Tan. `LICENSE` holds the full
license text.

## Files and changes

| File | Source | Changes |
|---|---|---|
| `SKILL.md` | `pstack/skills/reframe/SKILL.md` | None |
| `LICENSE` | `pstack/LICENSE` | None |

## Upgrading

1. Find the latest commit that changed the upstream file:

   ```sh
   gh api 'repos/cursor/plugins/commits?path=pstack/skills/reframe/SKILL.md&per_page=1' --jq '.[0].sha'
   ```

2. Read the diff between the commit above and the new one.
3. Copy the new `SKILL.md` into this folder.
4. Update the commit and date in this file.
