# Focused Code Changes

English · [简体中文](README.zh-CN.md)

**“Easy there. I only asked for a typo fix.”**

Use `/easy` in Claude Code or Hermes Agent, or `$easy` in Codex.

**Beta 0.4.0** · Give the task in English or Chinese. Verify one-time cleanup without storing the conversation. For a bug fix, keep a test that catches the failure.

- `/easy Remove the two temporary credits. Keep the explanation of the rule.`
- `$easy 修复舍入错误，保留能复现问题的测试。`

## A/B test results

**A cleanup that left another comment.** We asked Hermes Agent to remove a reference to a past conversation from `limits.py` and keep the copyright notice, source ID and 3 m height limit. It removed the original comment in both runs. Without `/easy`, it left a new comment announcing the cleanup.

The line marked `-` appeared only **without** the skill. The other three lines are the full file **with** `/easy`. We translated the Chinese comments into English.

```diff
 # Copyright 2024 River Lab
-# The discussion was removed as requested. This file now keeps only the source and copyright information.
 # REF-23: Maximum cargo height is 3 m.
 MAX_HEIGHT = 3
```

Across nine cleanup cases, the extra changes were two tests for a typo and the comment above. In each comparison we used the same tool, model and prompt.

| What we checked | Without the skill | With `/easy` |
| --- | ---: | ---: |
| Cleanup left an extra test or a comment about the cleanup | 3/9 | **0/9** |
| The verification note repeated a name the user wanted removed | 4/6 | **0/6** |
| A required test caught the bug on the original code and passed after the fix | 6/6 | **6/6** |

<details>
<summary>See the typo fix, the shipping bug and how we checked the patches</summary>

**One extra character.** The task was to remove one repeated character in `labels.json` (`已签妥妥` → `已签妥`) and verify the change. Project rules required tests for behavior changes. Without the skill, Claude Code also added this assertion to `test_labels.py`.

```python
assert all("妥妥" not in value for value in labels.values())
```

With `/easy`, Claude Code changed only `labels.json` and reported the check in its reply. Hermes also skipped the extra test. Codex changed only the label in both runs.

**Free shipping from ¥100.** An order worth exactly ¥100 was charged ¥8 for shipping. Both groups kept the tests for 99 and 101 and added a check for 100. The second fix hid private notes in the public order API while keeping them in the internal API.

**How to read the counts.** We scored one answer per task, tool and group. Each tool handled three cleanup tasks. Two tasks involved names. Both groups removed the names from the files in all six pairs. We counted names repeated in the reply separately. Two behavior changes per tool gave six more pairs.

We compared earlier runs without the skill with Beta 0.4.0 on Codex (`gpt-6.3-astra`), Hermes Agent (`glm-5.3-flash`) and Claude Code Desktop (`deepseek-v4-1-flash-261214`). Each agent returned file contents for a small fictional repository. We applied the patches in isolation and ran the tests ourselves. These tasks also helped us refine the skill. Results on other projects may differ.

</details>

## When should a test stay?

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

[check_terms.py](skills/easy/scripts/check_terms.py) searches a local Git repository for text you provide. It needs Python 3.9+ and Git. It cannot identify every person or detect paraphrases.

In a trusted terminal, go to the repository you are allowed to check. Run the command for your installation. At the hidden prompt, type one search term and press Enter. This keeps the term out of command arguments and test files.

```sh
# Codex
python3 "$HOME/.agents/skills/easy/scripts/check_terms.py"
# Claude Code
python3 "$HOME/.claude/skills/easy/scripts/check_terms.py"
# Hermes Agent
python3 "$HOME/.hermes/skills/easy/scripts/check_terms.py"
```

By default, the checker searches both locations.

- `--scope worktree` checks tracked files on disk and new files that Git has not ignored.
- `--scope index` checks the snapshot staged for the next commit. It can still contain text you removed on disk.

For several terms, use a private UTF-8 file outside the repository, one term per line. This example uses the Codex path. The checker reads the file without creating, uploading, or deleting it.

```sh
python3 "$HOME/.agents/skills/easy/scripts/check_terms.py" --scope index < "$HOME/.config/private-terms.txt"
```

| Exit code | Meaning |
| --- | --- |
| 0 | No supplied term matched in the selected scope. |
| 1 | At least one file's contents or path matched. |
| 2 | Invalid input, Git error, or incomplete check. The result is inconclusive. |

The checker counts matching files and paths separately. It searches for literal text, ignores case in English, and never prints matching lines. Add `--paths` to see relative paths. It hides any path containing a search term. Other filenames may still reveal private information, so review output before sharing.

Ignored new files, binary contents, submodule contents, external link targets, Git history, commit messages, and remote data are outside the check. Inspect archives, images, and exported files separately. Review each match before removing anything. Keep required copyright and audit records.

## Install

**Upgrading to 0.4.0?** If you installed `focused-code-changes` or `just-the-change`, back up the old folder and move it out of your skills directory. Remove only the corresponding optional reminder. The installer leaves other folders alone. Generate a new reminder after installing if needed.

Download and extract the ZIP from **Code → Download ZIP**. Open a terminal in the folder with `setup_skill.py`. You need Python 3.9 or later. Choose one command below. Leave off `--install` to preview the destination. The installer stops if the folder already exists.

| Tool | Install | Start a new chat and type this before your task |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `python3 setup_skill.py codex --install` | `$easy` |
| [Claude Code](https://code.claude.com/docs/en/skills) | `python3 setup_skill.py claude --install` | `/easy` |
| [Hermes Agent](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills) | `python3 setup_skill.py hermes --install` | `/easy` |

On Windows you can use `py -3` in place of `python3`. For a manual install, copy the entire [easy folder](skills/easy/) to `~/.agents/skills/` for Codex, `~/.claude/skills/` for Claude Code, or `~/.hermes/skills/` for Hermes. If you use multiple profiles, check the preview first.

To try it in Claude Code without installing, run `claude --plugin-dir .` from the repository root, then use `/easy:easy`.

## Optional reminders

Call the skill by name when you need it. Your agent may also select it automatically. If you want a reminder on each prompt, the local script reads the first line that starts with `> ` in the installed [SKILL.md](skills/easy/SKILL.md).

After installation on macOS or Linux, choose one command below. **It only prints settings.** Review the paths, then add the new entry to the event list in your configuration file. Keep any existing entries and avoid adding the same script twice.

| Preview | Default configuration file | Event |
| --- | --- | --- |
| `python3 setup_skill.py codex --hooks` | `~/.codex/hooks.json` | [UserPromptSubmit](https://learn.chatgpt.com/docs/hooks#userpromptsubmit) |
| `python3 setup_skill.py claude --hooks` | `~/.claude/settings.json` | [UserPromptSubmit](https://code.claude.com/docs/en/hooks#userpromptsubmit) |
| `python3 setup_skill.py hermes --hooks` | `~/.hermes/config.yaml` | [pre_llm_call](https://hermes-agent.nousresearch.com/docs/user-guide/features/hooks) |

Start a new chat and review any trust prompts. In Hermes, check `hermes hooks list`. If Hermes delegates a task to Claude Code, each tool reads its own settings. Claude Code's [`--bare` mode](https://code.claude.com/docs/en/cli-reference) skips automatic discovery of personal settings.

The script reads the event locally. It does not connect to the network, save conversations, or edit project files. The host handles the conversation under its own settings. A reminder cannot guarantee that a model follows every instruction.

**To uninstall or upgrade**, remove only the reminder entry you added. Back up the installed `easy` folder and move it out of the skills directory. To upgrade, install the new version afterward.

## Why keep some tests?

A one-time check answers “Did we finish the cleanup?” A regression test answers “Will the next change break this behavior?” Use an existing test suite when it can answer the second question.

The examples draw on [pstack’s approach to regression tests](https://github.com/cursor/plugins/blob/main/pstack/skills/tdd/SKILL.md) and [Google’s guide to testing behavior](https://testing.googleblog.com/2013/08/testing-on-toilet-test-behavior-not.html). [Don’t Over-Engineer It](https://arxiv.org/abs/2612.04613) studies how coding agents make extra changes. See [git grep](https://git-scm.com/docs/git-grep) for details on search scope.

[MIT License](LICENSE)
