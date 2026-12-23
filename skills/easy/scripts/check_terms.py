"""Check known literals in a Git worktree and/or index. Never write the terms."""
import argparse
import getpass
import json
import os
import subprocess
import sys
import warnings
from pathlib import Path


def git(root, *args, stdin=b"", no_match_ok=False):
    cmd = ["git", "--no-optional-locks", "-c", "core.fsmonitor=false",
           "-c", "submodule.recurse=false", *args]
    proc = subprocess.run(cmd, cwd=root, input=stdin, capture_output=True, timeout=90)
    if proc.stderr or proc.returncode not in ((0, 1) if no_match_ok else (0,)):
        raise RuntimeError("Git could not complete the check.")
    return proc.stdout


def terms_from_input():
    if sys.stdin.isatty():
        # Refuse to fall back to visible entry on a terminal without echo control.
        with warnings.catch_warnings():
            warnings.simplefilter("error", getpass.GetPassWarning)
            rows = [getpass.getpass("Text to check (hidden): ")]
    else:
        rows = sys.stdin.buffer.read().decode("utf-8-sig").splitlines()
    terms = {line.strip() for line in rows if line.strip()}
    if not terms or any("\0" in term for term in terms):
        raise ValueError("No valid input.")
    return terms


def inspect(root, scope, terms, show_paths):
    index = scope == "index"
    options = ["--cached"] if index else ["--cached", "--others", "--exclude-standard"]
    names = git(root, "ls-files", "-z", *options).split(b"\0")
    folded = [term.casefold() for term in terms]
    private = {p for p in names if p and any(t in os.fsdecode(p).casefold() for t in folded)}
    if private and not index:
        private.difference_update(git(root, "ls-files", "-z", "--deleted").split(b"\0"))
    hits = git(root, "grep", "--no-color", "--cached" if index else "--untracked",
               "--no-textconv", "-I", "-l", "-z", "-i", "-F", "-f", "-", "--",
               stdin=("\n".join(terms) + "\n").encode("utf-8"), no_match_ok=True)
    content = set(hits.split(b"\0")) - {b""}
    print(f"{scope}: {len(content)} content hits (files), {len(private)} path hits")
    if show_paths:
        for path in sorted(content - private):
            print("  " + json.dumps(os.fsdecode(path), ensure_ascii=False))
        if private:
            print("  [matching paths withheld]")
    return bool(private or content)


def main():
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--scope", choices=("worktree", "index", "both"), default="both")
    cli.add_argument("--paths", action="store_true", help="show relative paths except matching names")
    opts = cli.parse_args()
    try:
        root = Path(os.fsdecode(git(None, "rev-parse", "--show-toplevel").removesuffix(b"\n")))
        terms = terms_from_input()
        scopes = ("worktree", "index") if opts.scope == "both" else (opts.scope,)
        failed = [inspect(root, scope, terms, opts.paths) for scope in scopes]
        return int(any(failed))
    except (EOFError, OSError, RuntimeError, ValueError, subprocess.SubprocessError,
            getpass.GetPassWarning):
        print("Incomplete check. Verify Git, repository access and nonempty UTF-8 input.",
              file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
