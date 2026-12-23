"""Optional turn reminder. Return only the leading blockquote from SKILL.md."""
import json
import sys
from pathlib import Path


def response(event):
    if event not in ("UserPromptSubmit", "pre_llm_call"):
        return {}
    skill = Path(__file__).resolve().parents[1] / "SKILL.md"
    line = next((s[2:].strip() for s in skill.read_text(encoding="utf-8").splitlines()
                 if s.startswith("> ")), "")
    if not line:
        raise SystemExit("SKILL.md needs a one-line reminder beginning with '> '.")
    if event == "pre_llm_call":
        return {"context": line}
    return {"hookSpecificOutput": {"hookEventName": event, "additionalContext": line}}


if __name__ == "__main__":
    event = json.load(sys.stdin.buffer).get("hook_event_name")
    print(json.dumps(response(event)))
