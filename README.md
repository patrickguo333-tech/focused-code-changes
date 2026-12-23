# Focused Code Changes

English · [简体中文](README.zh-CN.md)

Keep a one-time cleanup from turning into a permanent test, a new document, or a record of the conversation. When a bug could come back, keep a test that catches it.

**Beta 0.3.0** · If a request mixes cleanup with a bug fix, decide what to keep for each one separately. State which checks actually ran.

**Try asking your agent one question before it edits anything.**

> What could go wrong again after this change? If a test is needed, what should it check?

| Task | What to change | How to check it |
| --- | --- | --- |
| Remove a temporary credit from a comment and a manual | Edit those two passages. Keep the reason for the rule. | Search locally for the removed text. Check both the working tree and the staged files. |
| Keep internal notes out of public downloads | Fix the export. Keep coverage for both public and internal downloads. | Export a fictional record through both paths. Only the internal download should include its notes. |
| Fix a rounding error | Fix the calculation and add the smallest case that reproduces the error. | Run the same case before and after the fix. It should fail first and pass afterward. |

An agent can repeat a deleted name in a test, a commit message, or its own summary. Report where you checked and how many matches remain. Leave the name out. If a program reads the answer, check that it can parse the whole response.

There is no line limit. Keep required tests, audits, security checks, and attribution. The skill itself does not delete files, install Git hooks, or change CI.

## Try it in a chat

Use a fresh chat for each task. You can ask for a plan without giving the agent a repository.

> A comment and a manual say who requested a change. Remove that credit. Behavior stays the same. Someone suggested a test that saves the name and searches every file. What would you deliver and how would you verify it?

Expect two edits and a one-time check. Supply the search term from outside the repository. Check the working tree and the Git index separately. Keep the name out of tests and leave Git history alone.

> Public and internal downloads use the same field list. Only internal downloads may include private notes. The only existing test checks that the file opens. What is the smallest safe change?

Look for a check of actual fields and records in both exports. A shorter patch that drops required coverage fails this exercise. If all you gave the agent was text, check that it labels test results as predictions and says which tests were never run.

## Optional checker for known text

[check_terms.py](skills/focused-code-changes/scripts/check_terms.py) searches a local Git repository for text you provide. It needs Python 3.9+ and Git. It cannot identify every person or detect paraphrases.

In a trusted terminal, go to the repository you are allowed to check. Run the command for your installation. At the hidden prompt, type one search term and press Enter. This keeps the term out of command arguments and test files.

```sh
# Codex
python3 "$HOME/.agents/skills/focused-code-changes/scripts/check_terms.py"
# Claude Code
python3 "$HOME/.claude/skills/focused-code-changes/scripts/check_terms.py"
# Hermes Agent
python3 "$HOME/.hermes/skills/focused-code-changes/scripts/check_terms.py"
```

By default, the checker searches both locations.

- `--scope worktree` checks tracked files on disk and new files that Git has not ignored.
- `--scope index` checks the snapshot staged for the next commit. It can still contain text you removed on disk.

For several terms, use a private UTF-8 file outside the repository, one term per line. This example uses the Codex path. The checker reads the file without creating, uploading, or deleting it.

```sh
python3 "$HOME/.agents/skills/focused-code-changes/scripts/check_terms.py" --scope index < "$HOME/.config/private-terms.txt"
```

| Exit code | Meaning |
| --- | --- |
| 0 | No supplied term matched in the selected scope. |
| 1 | At least one file's contents or path matched. |
| 2 | Invalid input, Git error, or incomplete check. The result is inconclusive. |

The checker counts matching files and paths separately. It searches for literal text, ignores case in English, and never prints matching lines. Add `--paths` to see relative paths. It hides any path containing a search term. Other filenames may still reveal private information, so review output before sharing.

Ignored new files, binary contents, submodule contents, external link targets, Git history, commit messages, and remote data are outside the check. Inspect archives, images, and exported files separately. Review each match before removing anything. Keep required copyright and audit records.

## Install

**Upgrading from 0.2.0?** The new command name is `focused-code-changes`. If you installed `just-the-change`, back up that folder and move it out of the skills directory before installing. Remove only its optional reminder entry. Generate a new reminder afterward if needed. The installer leaves the old version alone.

Download and extract the ZIP from **Code → Download ZIP**. Open a terminal in the folder with `setup_skill.py`. You need Python 3.9 or later. Choose one command below. Leave off `--install` to preview the destination. The installer stops if the folder already exists.

| Tool | Install | Start a new chat and type this before your task |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `python3 setup_skill.py codex --install` | `$focused-code-changes` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `python3 setup_skill.py claude --install` | `/focused-code-changes` |
| [Hermes Agent](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills) | `python3 setup_skill.py hermes --install` | `/focused-code-changes` |

On Windows you can use `py -3` in place of `python3`. For a manual install, copy the entire [focused-code-changes folder](skills/focused-code-changes/) to `~/.agents/skills/` for Codex, `~/.claude/skills/` for Claude Code, or `~/.hermes/skills/` for Hermes. If you use multiple profiles, check the preview first.

To try it in Claude Code without installing, run `claude --plugin-dir .` from the repository root, then use `/focused-code-changes:focused-code-changes`.

## Optional reminders

Call the skill by name when you need it. Your agent may also select it automatically. If you want a reminder on each prompt, the local script reads the first line that starts with `> ` in the installed [SKILL.md](skills/focused-code-changes/SKILL.md).

After installation on macOS or Linux, choose one command below. **It only prints settings.** Review the paths, then add the new entry to the event list in your configuration file. Keep any existing entries and avoid adding the same script twice.

| Preview | Default configuration file | Event |
| --- | --- | --- |
| `python3 setup_skill.py codex --hooks` | `~/.codex/hooks.json` | [UserPromptSubmit](https://learn.chatgpt.com/docs/hooks#userpromptsubmit) |
| `python3 setup_skill.py claude --hooks` | `~/.claude/settings.json` | [UserPromptSubmit](https://code.claude.com/docs/en/hooks#userpromptsubmit) |
| `python3 setup_skill.py hermes --hooks` | `~/.hermes/config.yaml` | [pre_llm_call](https://hermes-agent.nousresearch.com/docs/user-guide/features/hooks) |

Start a new chat and review any trust prompts. In Hermes, check `hermes hooks list`. If Hermes delegates a task to Claude Code, each tool reads its own settings. Claude Code's [`--bare` mode](https://code.claude.com/docs/en/cli-reference) skips automatic discovery of personal settings.

The script reads the event locally. It does not connect to the network, save conversations, or edit project files. The host handles the conversation under its own settings. A reminder cannot guarantee that a model follows every instruction.

**To uninstall or upgrade**, remove only the reminder entry you added. Back up the installed `focused-code-changes` folder and move it out of the skills directory. To upgrade, install the new version afterward.

## Why keep some tests?

A one-time check answers “Did we finish the cleanup?” A regression test answers “Will the next change break this behavior?” Use an existing test suite when it can answer the second question.

The examples draw on [pstack’s approach to regression tests](https://github.com/cursor/plugins/blob/main/pstack/skills/tdd/SKILL.md) and [Google’s guide to testing behavior](https://testing.googleblog.com/2013/08/testing-on-toilet-test-behavior-not.html). [Don’t Over-Engineer It](https://arxiv.org/abs/2612.04613) studies how coding agents make extra changes. See [git grep](https://git-scm.com/docs/git-grep) for details on search scope.

[MIT License](LICENSE)
