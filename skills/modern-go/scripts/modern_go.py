#!/usr/bin/env python3
"""List and explain the modern Go guidelines that a project's Go version supports.

Usage:
  modern_go.py list [--go-version <version> | --file-path <path> | <path>]
  modern_go.py explain <id>...

Reads ../assets/guidelines.json. Needs only the Python standard library; it
runs `go env GOVERSION` only when no go.mod or go.work file is found.
"""

import json
import re
import subprocess
import sys
from pathlib import Path

GUIDELINES_PATH = Path(__file__).resolve().parent.parent / "assets" / "guidelines.json"

# Language versions the go command assumes when go.mod or go.work has no go
# directive. See https://go.dev/ref/mod#go-mod-file-go and #workspaces.
DEFAULT_MODULE_VERSION = "1.16"
DEFAULT_WORKSPACE_VERSION = "1.18"

VERSION_IN_TEXT = re.compile(r"(?i)(?:^|\s)(?:go)?(\d+)\.(\d+)")
GO_DIRECTIVE = re.compile(r"^\s*go\s+(\S+)")


class UsageError(Exception):
    pass


def load_guidelines():
    with open(GUIDELINES_PATH, encoding="utf-8") as f:
        return json.load(f)


def major_minor(version):
    major, _, minor = version.partition(".")
    return int(major), int(minor.partition(".")[0])


def latest_known_version(guidelines):
    latest = max(major_minor(g["since_version"]) for g in guidelines)
    return "%d.%d" % latest


def normalize(raw, devel_version):
    text = raw.strip()
    if text.lower() == "devel":
        return devel_version
    match = VERSION_IN_TEXT.search(text)
    if not match:
        raise UsageError(
            "cannot parse Go version %r. Use values like 1.24, go1.24.3, or devel" % raw
        )
    return "%d.%d" % (int(match.group(1)), int(match.group(2)))


def version_from_module_file(path, devel_version):
    try:
        lines = path.read_text(encoding="utf-8").splitlines()
    except OSError as err:
        raise UsageError("cannot read %s: %s" % (path, err))
    for line in lines:
        match = GO_DIRECTIVE.match(line.split("//", 1)[0])
        if match:
            return normalize(match.group(1), devel_version)
    if path.name == "go.work":
        return DEFAULT_WORKSPACE_VERSION
    return DEFAULT_MODULE_VERSION


def find_up(start, name):
    for directory in [start, *start.parents]:
        candidate = directory / name
        if candidate.is_file():
            return candidate
    return None


def version_from_module_files(start, devel_version):
    # A go.mod anywhere above wins over a go.work, as in the upstream CLI.
    for name in ("go.mod", "go.work"):
        path = find_up(start, name)
        if path:
            return version_from_module_file(path, devel_version)
    return None


def version_from_toolchain(source, devel_version):
    try:
        output = subprocess.run(
            ["go", "env", "GOVERSION"], capture_output=True, text=True, check=True
        ).stdout
        return normalize(output, devel_version)
    except (OSError, subprocess.CalledProcessError, UsageError):
        raise UsageError(
            "cannot determine the Go version from %s. "
            "Pass --go-version explicitly, for example --go-version=1.24" % source
        )


def resolve_version(file_path, go_version, devel_version):
    if go_version.strip():
        return normalize(go_version, devel_version)

    if file_path.strip():
        path = Path(file_path.strip()).absolute()
        if path.is_file() and path.name in ("go.mod", "go.work"):
            return version_from_module_file(path, devel_version)
        # A file the agent is about to create does not exist yet; search from
        # its nearest existing folder.
        start = path if path.is_dir() else path.parent
        while not start.is_dir():
            start = start.parent
        return version_from_module_files(start, devel_version) or version_from_toolchain(
            "Go toolchain for " + file_path, devel_version
        )

    return version_from_module_files(Path.cwd(), devel_version) or version_from_toolchain(
        "local Go toolchain", devel_version
    )


def parse_list_args(args):
    file_path, go_version, positional = "", "", []
    i = 0
    while i < len(args):
        arg = args[i]
        name, has_value, value = arg.partition("=")
        if name in ("--file-path", "-file-path", "--go-version", "-go-version"):
            if not has_value:
                i += 1
                if i == len(args):
                    raise UsageError("flag needs an argument: " + name)
                value = args[i]
            if name.endswith("file-path"):
                file_path = value
            else:
                go_version = value
        elif arg.startswith("-"):
            raise UsageError("unknown flag " + arg)
        else:
            positional.append(arg)
        i += 1

    if len(positional) > 1:
        raise UsageError("list accepts at most one positional file path")
    if (go_version and (file_path or positional)) or (file_path and positional):
        raise UsageError(
            "list accepts only one Go version source: --go-version, --file-path, "
            "or one positional file path"
        )
    return (positional[0] if positional else file_path), go_version


def run_list(args, guidelines):
    file_path, go_version = parse_list_args(args)
    target = major_minor(resolve_version(file_path, go_version, latest_known_version(guidelines)))
    lines = [
        "%s: %s" % (g["id"], g["guideline"])
        for g in guidelines
        if target >= major_minor(g["since_version"])
    ]
    print("\n".join(lines))


def indent(text, prefix="    "):
    return "\n".join(prefix + line for line in text.split("\n"))


def explain_text(guideline):
    parts = [
        "%s:\n  Since: Go %s\n\n  Summary:\n%s\n\n  Details:\n%s"
        % (
            guideline["id"],
            guideline["since_version"],
            indent(guideline["guideline"]),
            indent(guideline["details"]),
        )
    ]
    examples = guideline.get("examples") or []
    if examples:
        parts.append("\n\n  Examples:")
    for number, example in enumerate(examples, 1):
        if len(examples) > 1:
            parts.append("\n\n  Example %d:" % number)
        parts.append("\n\n  Before:\n" + indent("\n".join(example["before"])))
        parts.append("\n\n  After:\n" + indent("\n".join(example["after"])))
    return "".join(parts)


def run_explain(args, guidelines):
    requested = []
    i = 0
    while i < len(args):
        arg = args[i]
        name, has_value, value = arg.partition("=")
        if name in ("--guideline-id", "--guideline-ids", "-guideline-id", "-guideline-ids"):
            if not has_value:
                i += 1
                if i == len(args):
                    raise UsageError("flag needs an argument: " + name)
                value = args[i]
        elif arg.startswith("-"):
            raise UsageError("unknown flag " + arg)
        else:
            value = arg
        for part in value.split(","):
            part = part.strip()
            if part and part not in requested:
                requested.append(part)
        i += 1

    if not requested:
        raise UsageError(
            "explain requires at least one guideline id. Run list to see the available ids"
        )
    by_id = {g["id"]: g for g in guidelines}
    unknown = [gid for gid in requested if gid not in by_id]
    if unknown:
        raise UsageError(
            "unknown guideline ids: %s. Available ids: %s"
            % (", ".join(unknown), ", ".join(g["id"] for g in guidelines))
        )
    print("\n\n".join(explain_text(by_id[gid]) for gid in requested))


def main(argv):
    if not argv or argv[0] in ("-h", "--help", "help"):
        print(__doc__.strip())
        return 0
    commands = {"list": run_list, "explain": run_explain}
    if argv[0] not in commands:
        print("unknown command %r. Run with --help for usage." % argv[0], file=sys.stderr)
        return 1
    try:
        commands[argv[0]](argv[1:], load_guidelines())
    except UsageError as err:
        print(err, file=sys.stderr)
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
