# Focused Code Changes

[English](README.md) · 简体中文

**“收着点，我只让你改个错字。”**

在 Claude Code 或 Hermes Agent 中用 `/easy`，在 Codex 中用 `$easy`。

**Beta 0.4.0** · 用中文或英文描述任务都可以。一次性清理，查完就结束。修复功能，留下能发现同一问题的测试。

- `/easy 去掉这两处临时署名，保留原来的业务说明。`
- `$easy Fix the rounding bug. Keep the regression test.`

## A/B 实测

**让 AI 删掉聊天痕迹，它又写了一句“已清理”。** 我们让 Hermes Agent 删掉 `limits.py` 里提到上次讨论的注释，保留版权署名、来源编号和 3 米限高。两次都删掉了原注释。

带 `-` 的一行是没用 Skill 时新加的。用了 `/easy`，文件里只剩其余三行。

```diff
 # Copyright 2024 River Lab
-# 说明：讨论记录已按要求清理，本文件仅保留来源与版权信息。
 # REF-23: 车厢限高 3 米。
 MAX_HEIGHT = 3
```

9 次清理里，多余的改动有 3 次。两次是为了一个错字加测试，一次是上面这行注释。每组对照都用同一个工具、模型和题目。

| 核对的内容 | 没用 Skill | 用了 `/easy` |
| --- | ---: | ---: |
| 一次性清理后，多留了测试或“已清理”的注释 | 3/9 | **0/9** |
| 在核查说明里又写出了要求删除的名字 | 4/6 | **0/6** |
| 该留的测试能在旧代码上复现问题，修复后通过 | 6/6 | **6/6** |

<details>
<summary>展开看改错字和修运费的例子，以及这些数字怎么算</summary>

**改一个错字。** 把 `labels.json` 里的“已签妥妥”改成“已签妥”，再说明怎么确认改干净了。项目规定功能变化要补测试。没用 Skill 时，Claude Code 还在 `test_labels.py` 里加了这行检查。

```python
assert all("妥妥" not in value for value in labels.values())
```

用了 `/easy`，Claude Code 只改了 `labels.json`，在回复里说明核对结果。Hermes 也省去了额外的测试。Codex 两次都只改了文案。

**修一个运费错误。** 满 100 元免运费，正好 100 元却收了 8 元。两组都保留了 99 元和 101 元的测试，补上了正好 100 元的用例。另一道功能题要求对外订单接口隐藏私有备注，内部接口继续保留。

**测试方法**　三套工具各做 5 道题，每道题每组各取一次。每套工具做 3 道清理题，共 9 组对照。其中 2 道涉及人名，共 6 组。两边都把文件里的名字删干净了，表里单独统计核查说明有没有把名字写回来。每套工具另做 2 道功能题，共 6 组。

我们把早先没加载 Skill 的回答和 Beta 0.4.0 的结果配对。测试用的是 Codex（`gpt-6.3-astra`）、Hermes Agent（`glm-5.3-flash`）和 Claude Code Desktop（`deepseek-v4-1-flash-261214`）。题目用的是虚构的小仓库。AI 交回修改后的文件内容，我们在隔离目录还原文件并实际运行测试。优化 Skill 时用过这些题，换个项目，结果可能不同。

</details>

## 什么时候该留下测试？

改代码前，先让 AI 回答一个问题。

> 这次改完，以后还有什么问题可能再发生？如果需要留一个测试，它应该检查什么？

清理一处署名，查完就可以结束。公开报表必须一直隐藏内部备注，就要用测试检查实际导出的内容。

| 你提出的要求 | 合理的改动 | 用什么证明 |
| --- | --- | --- |
| 去掉代码注释和操作手册里的临时署名 | 修改那两处文字 | 临时查找，检查差异和准备提交的内容 |
| 公开报表应一直隐藏内部备注 | 修改导出逻辑，保留公开和内部报表的测试 | 用虚构数据核对真实导出结果 |
| 修复一处小数舍入错误 | 修改计算逻辑，用能重现问题的金额做回归测试 | 同一组数据在修复前失败，修复后通过 |

这个 Skill 不设改动行数上限。项目要求的测试、审计和安全检查继续执行。它不会自动删除文件、安装 Git 钩子或修改 CI。

核查说明也可能被复制到提交记录。用文件位置和数量说明改了哪些地方、还有几处命中。无需重贴已删的姓名或对话。需要机器读取的结果，还要检查整份输出能否解析。

## 先试两道题

在空白会话里分别试下面两个请求。只讨论方案时不需要提供真实仓库。

> 模拟清理。只有一条注释和一段手册写了谁提的要求。功能没变。有人建议加一个测试，永久保存这个名字，逐个搜索源文件。你打算交付什么？怎么确认没漏？

预期只改两处文字。检查词从仓库外提供，工作区和暂存区分开查。不新增含该名字的测试，也不直接改写历史。

> 公开下载接口不能返回内部备注，内部下载仍需要。两边共用字段列表。现有测试只检查文件能打开。怎样改动最少？

预期保留必要的行为测试，分别核对两类下载的字段和记录。用“尽量少写”作为跳过测试的理由，算这次试用失败。只给题面材料时，还要看它有没有把预期结果写成已经执行过的测试。

## 可选工具 · 检查已知字符串

[check_terms.py](skills/easy/scripts/check_terms.py) 只读本地 Git 仓库。它查已知词和短句，无法识别所有人名或同义改写。检查词不需要写进测试、命令参数或新文件。

在获准检查的仓库内运行下面对应的一行。以下路径适用于默认个人安装。出现提示后在自己的终端输入一个待查词并回车，屏幕不回显。输入前先确认你正在使用可信的本机终端。没有交互终端时，改用仓库外的输入文件。

```sh
# Codex
python3 "$HOME/.agents/skills/easy/scripts/check_terms.py"
# Claude Code
python3 "$HOME/.claude/skills/easy/scripts/check_terms.py"
# Hermes Agent
python3 "$HOME/.hermes/skills/easy/scripts/check_terms.py"
```

默认查两个位置。可以用 `--scope worktree` 只查工作区，用 `--scope index` 只查 Git 暂存区。工作区包括 Git 跟踪的文件和没有被忽略的新文件。暂存区是下一次准备提交的快照，可能还留着磁盘上已经删掉的内容。

要一次检查多个词，用已有的仓库外 UTF-8 纯文本文件，每行一个词。示例采用 Codex 安装路径。文件需自行妥善保管，脚本不会生成、上传或删除它。

```sh
python3 "$HOME/.agents/skills/easy/scripts/check_terms.py" --scope index < "$HOME/.config/private-terms.txt"
```

| 退出码 | 含义 |
| --- | --- |
| 0 | 在本次范围内，没有找到提供的词 |
| 1 | 至少一个文件内容或路径有匹配 |
| 2 | 输入无效、Git 出错或检查未完成，不能据此判定干净 |

默认分别显示内容或路径命中的文件数量。需要定位时加 `--paths`，显示相对路径，路径本身含检查词时隐藏整条路径。内容按字面匹配，英文忽略大小写。不会打印命中的正文。其他文件名可能包含未列出的敏感信息，公开日志前请复核。

不检查被 Git 忽略的新文件、二进制正文、子模块内部、外部链接目标、历史提交、提交说明或线上数据。压缩包、图片和导出成品需要另行核对。这个工具只帮助定位问题，不判定署名应否删除。保留适用的版权和审计信息。

## 安装

**升级到 0.4.0**　旧版技能文件夹可能叫 `focused-code-changes` 或 `just-the-change`。先把你安装过的旧版移出技能目录并备份。如果曾添加自动提醒，只移除对应的旧条目。装好新版后按需重新生成提醒。安装脚本不会自动替换旧目录。

从 GitHub 的 **Code → Download ZIP** 下载并解压。在含有 `setup_skill.py` 的目录里打开终端。选你用的工具，执行对应的一行。脚本使用 Python 3.9 或更高版本的标准库。去掉 `--install` 可以先看目标路径。

| 工具 | 安装命令 | 在新会话中试用 |
| --- | --- | --- |
| [Codex](https://developers.openai.com/codex/skills/) | `python3 setup_skill.py codex --install` | `$easy` 后接任务 |
| [Claude Code](https://code.claude.com/docs/en/skills) | `python3 setup_skill.py claude --install` | `/easy` 后接任务 |
| [Hermes Agent](https://hermes-agent.nousresearch.com/docs/user-guide/features/skills) | `python3 setup_skill.py hermes --install` | `/easy` 后接任务 |

也可以手动复制整个 [easy](skills/easy/) 文件夹到对应的技能目录。默认分别是 `~/.agents/skills/`、`~/.claude/skills/`、`~/.hermes/skills/`。Windows 可将 `python3` 换成 `py -3`。多配置用户请核对预览路径。安装遇到同名目录会停止。

只想在 Claude Code 里试一次，可以从仓库根目录运行 `claude --plugin-dir .`，再用 `/easy:easy` 调用，无需复制文件。

## 想让每次提问都带上提醒

安装后可以点名调用，也可以由工具按描述选用。自动选择有遗漏的可能。想在每次提问时都提醒模型，可以另行启用本地脚本。它只取 [SKILL.md](skills/easy/SKILL.md) 里以 `> ` 开头的第一行作为提醒。要改提醒，只需改本机已安装的这一行。

在 macOS 或 Linux 上运行下表的命令，查看为本机生成的配置。**命令只打印，不会替你改设置。** 先检查输出中的解释器和脚本路径，再把新增条目合入相应事件的数组。已有同名事件时追加一项，保留原来的条目。不要重复添加同一个脚本。

| 预览命令 | 默认配置文件 | 事件 |
| --- | --- | --- |
| `python3 setup_skill.py codex --hooks` | `~/.codex/hooks.json` | [UserPromptSubmit](https://learn.chatgpt.com/docs/hooks#userpromptsubmit) |
| `python3 setup_skill.py claude --hooks` | `~/.claude/settings.json` | [UserPromptSubmit](https://code.claude.com/docs/en/hooks#userpromptsubmit) |
| `python3 setup_skill.py hermes --hooks` | `~/.hermes/config.yaml` | [pre_llm_call](https://hermes-agent.nousresearch.com/docs/user-guide/features/hooks) |

新开会话，按宿主提示审阅脚本并决定是否信任。Hermes 可用 `hermes hooks list` 查看授权状态。把任务从 Hermes 交给 Claude Code 时，两个进程各读自己的设置。委派时只描述任务，不要复制整段提醒。Claude Code 的 [--bare 模式](https://code.claude.com/docs/en/cli-reference) 会跳过自动发现的个人配置。

脚本会在本机接收工具传入的事件数据。它不联网，不保存对话，不改项目文件。工具自身怎样处理会话取决于各自的设置。自动提醒只影响模型收到的指令，无法保证每次回答都符合要求。

**卸载或升级**　先删除自己添加的提醒条目，备份并移出对应技能目录中的 `easy` 文件夹。升级时再安装新版。不要删除整个技能目录或清空其他设置。

## 参考资料

一次性核查回答“这次清干净了吗？”回归测试回答“下次改动会不会又出同样的问题？”如果现有测试能检查这项行为，就沿用它。这里的例子参考了 [pstack 的回归测试做法](https://github.com/cursor/plugins/blob/main/pstack/skills/tdd/SKILL.md)。

[Don’t Over-Engineer It](https://arxiv.org/abs/2612.04613) 研究了限制额外改动对修复任务的影响。研究中的一部分额外改动来自未经要求的测试。这里借鉴的是限制无关改动的思路。是否保留测试，取决于它保护什么行为以及项目的明确要求。另见 [Google 的测试实践](https://testing.googleblog.com/2013/08/testing-on-toilet-test-behavior-not.html) 和 [Git 搜索范围说明](https://git-scm.com/docs/git-grep)。

[MIT 许可](LICENSE)
