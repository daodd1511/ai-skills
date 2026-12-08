#!/usr/bin/env node
// Static checks for UI defects that a pattern can find. Node 18+, no dependencies.
//
//   node design-lint.mjs [path ...] [--json] [--only rule,rule] [--list]
//
// Paths default to the current directory. Exit codes: 0 no errors (warnings
// allowed), 2 at least one error, 1 bad invocation or unreadable path.
//
// Waive a finding on its line with `design-lint-disable-line <rule>`, or on the
// next line with `design-lint-disable-next-line <rule>`. Without a rule id the
// comment waives every rule on that line. Keep the reason in the same comment.
import { readFileSync, readdirSync, statSync } from "node:fs";
import { extname, join, relative } from "node:path";

const STYLE_EXT = new Set([".css", ".scss", ".sass", ".less"]);
const MARKUP_EXT = new Set([".html", ".vue", ".svelte", ".astro", ".jsx", ".tsx"]);
const SCRIPT_EXT = new Set([".js", ".mjs", ".ts"]);
const SKIP_DIRS = new Set([
  "node_modules", ".git", "dist", "build", "out", ".next", ".nuxt", ".angular",
  ".svelte-kit", "coverage", "vendor", "storybook-static",
]);

const SLOP_WORDS = [
  "seamless", "seamlessly", "effortless", "effortlessly", "unleash", "supercharge",
  "turbocharge", "cutting-edge", "game-changer", "game-changing", "next-level",
  "best-in-class", "world-class", "state-of-the-art", "revolutionary", "transformative",
  "delve", "tapestry", "embark", "unparalleled", "unrivalled", "elevate", "empower",
  "synergy", "reimagine", "holistic",
];

const STOCK_PHRASES = [
  "in today's fast-paced", "look no further", "at your fingertips", "unlock the power of",
  "say goodbye to", "one-stop shop", "to the next level", "imagine a world where",
  "the future of .{1,40} is here", "it's not just a",
];

/** Every rule. `files` names the file kinds the rule reads. */
export const RULES = [
  {
    id: "transition-all",
    severity: "error",
    files: ["style", "markup", "script"],
    pattern: /transition(?:-property)?\s*:\s*['"`]?all\b|\btransition-all\b|transitionProperty\s*:\s*['"`]all['"`]/,
    message: "Name the animated properties. `all` also animates layout properties nobody meant to animate.",
  },
  {
    id: "scale-zero",
    severity: "error",
    files: ["style", "markup", "script"],
    pattern: /scale\(\s*0\s*\)|\bscale\s*:\s*0\s*[,}\s]|\bscale-0\b/,
    message: "An entrance from scale(0) looks like it comes from nowhere. Start at 0.95 with opacity 0.",
  },
  {
    id: "ease-in",
    severity: "warn",
    files: ["style", "markup", "script"],
    pattern: /\bease-in(?!-out)\b|easing\.easeIn\b|['"`]easeIn['"`]/,
    message: "ease-in delays the first frames, so the UI feels slow. Use ease-out for enter and exit.",
  },
  {
    id: "layout-transition",
    severity: "warn",
    files: ["style"],
    pattern: /transition(?:-property)?\s*:[^;{}]*\b(?:width|height|top|left|right|bottom|margin|padding)\b/,
    message: "Animating a layout property moves neighbours and drops frames. Use transform or opacity (an accordion height is the exception).",
  },
  {
    id: "zoom-disabled",
    severity: "error",
    files: ["markup", "script"],
    pattern: /user-scalable\s*=\s*(?:no|0)|maximum-scale\s*=\s*1(?:\.0)?\b/,
    message: "Disabling zoom fails accessibility. If inputs zoom on focus, set their font size to 16px.",
  },
  {
    id: "outline-removed",
    severity: "warn",
    files: ["style", "markup", "script"],
    pattern: /outline\s*:\s*['"`]?(?:none|0)\b|\boutline-none\b/,
    message: "Removing the outline hides keyboard focus. Keep a visible :focus-visible style.",
  },
  {
    id: "vh-height",
    severity: "warn",
    files: ["style", "markup", "script"],
    pattern: /\b100vh\b/,
    message: "100vh is the large viewport on mobile and hides content behind the toolbar. Use 100svh for layout, 100dvh for full-screen overlays.",
  },
  {
    id: "gradient-text",
    severity: "warn",
    files: ["style", "markup", "script"],
    pattern: /background-clip\s*:\s*text|\bbg-clip-text\b|backgroundClip\s*:\s*['"`]text['"`]/,
    message: "Gradient text is a generated-UI tell. Use weight or size for emphasis, unless DESIGN.md allows it.",
  },
  {
    id: "offset-shadow",
    severity: "warn",
    files: ["style", "markup", "script"],
    pattern: /box-shadow\s*:\s*['"`]?-?[1-9]\d*(?:px)?\s+-?[1-9]\d*(?:px)?\s+0(?:px)?\s+[#a-z(]/i,
    message: "A hard offset shadow (zero blur) belongs only to a chosen neobrutalist look. Use a blurred shadow.",
  },
  {
    id: "copy-residue",
    severity: "error",
    files: ["markup"],
    pattern: /lorem ipsum|\[company name\]|\[your (?:name|company)\]|\bTODO: copy\b/i,
    message: "Placeholder text left in the UI.",
  },
  {
    id: "copy-slop-word",
    severity: "warn",
    files: ["markup"],
    pattern: new RegExp(`(?<![\\w-])(?:${SLOP_WORDS.join("|")})(?![\\w-])`, "i"),
    message: "A word that stands in for a fact. Replace it with the fact it implies (a step count, a figure, a limit).",
  },
  {
    id: "copy-stock-phrase",
    severity: "warn",
    files: ["markup"],
    pattern: new RegExp(STOCK_PHRASES.join("|"), "i"),
    message: "A stock line that fits any product. Say what this product does.",
  },
];

/** File kind for a path, or null when no rule reads it. */
export function fileKind(path) {
  const ext = extname(path).toLowerCase();
  if (STYLE_EXT.has(ext)) return "style";
  if (MARKUP_EXT.has(ext)) return "markup";
  if (SCRIPT_EXT.has(ext)) return "script";
  return null;
}

function waivedRules(line, marker) {
  const at = line.indexOf(marker);
  if (at === -1) return null;
  const ids = line.slice(at + marker.length).match(/[a-z][a-z-]+/g) || [];
  return new Set(ids.filter((id) => RULES.some((r) => r.id === id)));
}

function isWaived(waiver, ruleId) {
  return waiver !== null && (waiver.size === 0 || waiver.has(ruleId));
}

/** Findings for one file's text. Pure: reads nothing but its arguments. */
export function lintText(text, kind, rules = RULES) {
  const findings = [];
  const lines = text.split(/\r?\n/);
  const active = rules.filter((r) => r.files.includes(kind));
  lines.forEach((line, i) => {
    const sameLine = waivedRules(line, "design-lint-disable-line");
    const prevLine = i > 0 ? waivedRules(lines[i - 1], "design-lint-disable-next-line") : null;
    for (const rule of active) {
      const match = rule.pattern.exec(line);
      if (!match || isWaived(sameLine, rule.id) || isWaived(prevLine, rule.id)) continue;
      findings.push({
        line: i + 1,
        column: match.index + 1,
        rule: rule.id,
        severity: rule.severity,
        match: match[0],
        message: rule.message,
      });
    }
  });
  return findings;
}

function collectFiles(path, out) {
  const stat = statSync(path);
  if (stat.isFile()) {
    if (fileKind(path)) out.push(path);
    return out;
  }
  for (const entry of readdirSync(path, { withFileTypes: true })) {
    if (entry.isDirectory() && (SKIP_DIRS.has(entry.name) || entry.name.startsWith("."))) continue;
    collectFiles(join(path, entry.name), out);
  }
  return out;
}

function parseArgs(argv) {
  const opts = { paths: [], json: false, only: null, list: false };
  for (let i = 0; i < argv.length; i++) {
    const arg = argv[i];
    if (arg === "--json") opts.json = true;
    else if (arg === "--list") opts.list = true;
    else if (arg === "--only") opts.only = new Set((argv[++i] || "").split(",").filter(Boolean));
    else if (arg.startsWith("--")) throw new Error(`unknown option ${arg}`);
    else opts.paths.push(arg);
  }
  if (!opts.paths.length) opts.paths.push(".");
  return opts;
}

function main(argv) {
  let opts;
  try {
    opts = parseArgs(argv);
  } catch (e) {
    console.error(`design-lint: ${e.message}`);
    return 1;
  }
  if (opts.list) {
    for (const r of RULES) console.log(`${r.id.padEnd(18)} ${r.severity.padEnd(5)} ${r.message}`);
    return 0;
  }
  const rules = opts.only ? RULES.filter((r) => opts.only.has(r.id)) : RULES;
  const results = [];
  for (const root of opts.paths) {
    let files;
    try {
      files = collectFiles(root, []);
    } catch (e) {
      console.error(`design-lint: cannot read ${root}: ${e.message}`);
      return 1;
    }
    for (const file of files) {
      const findings = lintText(readFileSync(file, "utf8"), fileKind(file), rules);
      for (const f of findings) results.push({ file: relative(process.cwd(), file), ...f });
    }
  }
  const errors = results.filter((r) => r.severity === "error").length;
  if (opts.json) {
    console.log(JSON.stringify({ errors, warnings: results.length - errors, findings: results }, null, 2));
  } else {
    for (const r of results) console.log(`${r.file}:${r.line}:${r.column}  ${r.severity.padEnd(5)}  ${r.rule.padEnd(18)} ${r.message}`);
    console.log(`\n${errors} error(s), ${results.length - errors} warning(s)`);
  }
  return errors ? 2 : 0;
}

if (import.meta.url === `file://${process.argv[1]}` || process.argv[1]?.endsWith("design-lint.mjs")) {
  process.exitCode = main(process.argv.slice(2));
}
