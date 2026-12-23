"""Preview by default. Only --install creates a new skill folder."""
import argparse
import json
import os
import shlex
import shutil
import sys
from pathlib import Path


def locations():
    home = Path.home()
    return {"codex": home / ".agents" / "skills",
            "claude": Path(os.environ.get("CLAUDE_CONFIG_DIR") or home / ".claude") / "skills",
            "hermes": Path(os.environ.get("HERMES_HOME") or home / ".hermes") / "skills"}


def hook_config(host, target):
    helper = target / "scripts" / "remind.py"
    if not helper.is_file():
        raise SystemExit("Install the skill before generating hook settings.")
    if os.name != "posix":
        raise SystemExit("Automatic command quoting is available on macOS and Linux only.")
    command = shlex.join([sys.executable, "-IB", str(helper.resolve())])
    if host == "hermes":
        print("hooks:\n  pre_llm_call:\n    - command: " + json.dumps(command) + "\n      timeout: 5")
    else:
        item = {"type": "command", "command": command, "timeout": 5}
        print(json.dumps({"hooks": {"UserPromptSubmit": [{"hooks": [item]}]}},
                         indent=2, ensure_ascii=False))


def main():
    targets = locations()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("host", choices=targets)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--install", action="store_true", help="copy to a new directory only")
    mode.add_argument("--hooks", action="store_true", help="print settings without saving")
    args = parser.parse_args()
    source, = (Path(__file__).resolve().parent / "skills").glob("*/SKILL.md")
    source = source.parent
    target = targets[args.host].expanduser() / source.name
    if not target.is_absolute():
        raise SystemExit("Use an absolute configuration directory.")
    if args.hooks:
        hook_config(args.host, target)
    elif args.install:
        if target.exists() or target.is_symlink():
            raise SystemExit(f"Already exists. Nothing overwritten: {target}")
        if any(p.is_symlink() for p in [source, *source.rglob("*")]):
            raise SystemExit("Refusing to copy symbolic links.")
        shutil.copytree(source, target, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"))
        print(f"Installed: {target}")
    else:
        print(f"Preview only: {target}")


if __name__ == "__main__":
    main()
