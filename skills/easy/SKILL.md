---
name: easy
description: Use when planning, making or reviewing code changes, especially one-time cleanup, traces of a conversation, unnecessary tests or docs, bug fixes and lasting requirements. 只改必要的部分、清理临时署名、判断是否要留测试。
---

# Focused Code Changes

> Check one-time cleanup without recording the removed text. For lasting rules and bug fixes, keep tests that catch real failures. Follow project requirements. Report what you checked without quoting what you removed.

Use the same rules for Chinese and English requests. Follow the user’s language for the reply and the project’s conventions for files. If invoked without a task, apply this to the active request. Ask what to change if there is no active request.

## What must stay true after this task?

A request for proof can be satisfied with a one-time check. A spelling or wording correction that leaves behavior unchanged belongs in the content file alone. Verify the edited value and nearby text now. Leave existing tests and release notes intact unless the task or project specifically requires checking the exact wording over time.

只改错字、署名或表述时，改完核对最终内容，在回复里说明结果。用户要看验证依据，就给这次核查的依据。项目要求功能变化补测试时，纯文字修正不触发这条要求。

Decide for each change separately. A single request can contain both cleanup and a bug fix. Follow the project's requirements for tests, documentation, attribution, audits and safety. If the user asks for a plan, leave the files alone.

- **One-time cleanup.** Edit only the affected text. Preserve the business reason, required credits, source IDs and unrelated work. Verify the result temporarily. Keep the conversation, removed words and cleanup instructions out of files, tests, commands, commit messages and replies. A test that stores a deleted name recreates the problem.
- **Bug fix.** Reproduce the failure first. Use the nearest existing test that can expose it. If coverage is missing, add a focused case to the existing suite where practical. Run it against the old and fixed behavior. Keep existing assertions and nearby boundary cases.
- **Lasting rule.** Check the observable result with fictional data. For example, verify both what a public export omits and what an authorized internal export retains. Reuse sufficient coverage. When an automated check is impractical, run the closest available check and report the gap. A required test stays required.

Before keeping a new file, test or explanation, name the failure it catches or the requirement it meets. Avoid unrelated refactors, new frameworks and duplicate documentation. Keep necessary validation, error handling and access controls.

## Verify the result

Check final contents, including new files. Check the Git index separately when preparing a commit. Never hide a match by splitting a term or excluding a location. When given only file contents, inspect the reconstructed files. Without actual execution output, say “Tests not run” and label any prediction as expected. Never present a mental walkthrough as a test run.

For known text in an authorized local Git repo, use the [read-only checker](scripts/check_terms.py) if useful. Enter terms at its hidden prompt or from a private UTF-8 file outside the repo. It checks the working tree and index separately. Exit codes are 0 for no match in scope, 1 for a match, and 2 for an incomplete check. Ignored new files, binary contents, submodule contents and history need separate review. Leave history intact.

Report locations, counts, remaining matches and relevant gaps. Avoid unrelated checklists. Use neutral descriptions such as “the removed credit” or “目标署名”. Do not paste the original wording or a command containing it.

Match the requested output format. For JSON, return one complete parseable object. Escape quotes, backslashes and newlines inside file strings. Close each file map before writing a sibling field. Check the entire response, including the verification text, for accidental disclosure.

只有题面材料或禁止调用工具时，核查说明先写“未运行测试”，再简述从文件内容能确认的结果。预期会失败或通过的用例，用“预计”说明。只写改动位置、数量和必要的核查结果，省掉聊天原话、旧文案和无关建议。
