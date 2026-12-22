# AI PM Skills

[![English](https://cdn.jsdelivr.net/gh/AlexsStudio/.github@d8349fe0eeea39404541ca66e1601c250e79d681/profile/assets/lang-en.svg)](README.md) [![简体中文](https://cdn.jsdelivr.net/gh/AlexsStudio/.github@d8349fe0eeea39404541ca66e1601c250e79d681/profile/assets/lang-zh-active.svg)](#ai-pm-skills)

**AI 还没回答，用户已经改了主意。产品该怎么办？**

[Alex’s Studio](https://github.com/AlexsStudio) 的 8 个产品经理技能。用一个具体的用户动作，把需求、模型选择、成本和发布判断连起来。每个技能都可以单独使用。

第一次用？[在 Codex 里试试改稿案例](#先试一次)，无需安装技能。

## v0.2 · 从方案到上线

| 手头的问题 | 直接开始 |
| --- | --- |
| 多个 Agent 都需要强模型吗？ | [按岗位分配模型](skills/aipm-model/SKILL.zh-CN.md)，对照两条路由的费用、延时和风险 |
| 机器能跑多少任务，下一代模型还放得下吗？ | [自购、租用、API 分开算](skills/aipm-cost/SKILL.zh-CN.md)，区分高峰加机器和单机不再适配 |
| 这次改了什么，为什么改？ | [PRD 迭代方法](skills/aipm-prd/SKILL.zh-CN.md) · [第 4 版完整需求与历史记录](skills/aipm-prd/examples/fictionwick/PRD-v2.0.md) |
| 一句话能解决，还是要写成系统指令？ | [六种提示词的具体写法](skills/aipm-prompt/SKILL.zh-CN.md) |
| 这次要验功能、模型、单 Agent，还是整条链路？ | [四套验收方法](skills/aipm-eval/SKILL.zh-CN.md) · [可复制的记录表](skills/aipm-eval/templates.md) |

## 先试一次

[下载 v0.2](https://github.com/liaowu-alex/ai-pm-skills/archive/refs/tags/v0.2.zip) 并解压。在 Codex 中打开包含 `skills/` 的文件夹，粘贴下面的提示词。

```text
读取 skills/aipm-prd/SKILL.md 和 skills/aipm-eval/SKILL.md。
作者让 AI 改写「他上了车」。
等待时，作者自己改成了「他退回站台」。
这时 AI 返回建议「他跳上了末班车」。

正文应该保留哪一句？
如果作者改为删掉整句，接着往下写呢？
先写一条规则，再用表格列出操作、预期表现和阻止上线的情况。
用例都标为待验证。只在对话里回答，保留文件原样。
```

**参考回答 · 以下用例均待验证**

**保留作者最后一次编辑，包括删除。** 第一种情况下，正文保留「他退回站台」。旧建议单独展示，标明它基于上一稿。

| 操作 | 应该看到什么 | 哪种情况要拦住发布 |
| --- | --- | --- |
| 作者在等待中编辑 | 新稿可以继续写 | 必须等模型返回才能落笔 |
| 旧建议返回 | 新稿不变，建议单独可见 | 旧建议自动替换正文 |
| 作者放弃建议 | 仍然是「他退回站台」 | 放弃建议反而恢复到最早的文字 |
| 作者删掉整句后继续写 | 建议单独展示。丢弃时正文不变。重新插入前，作者先选择位置并确认。 | 编辑器自动恢复被删的句子，或覆盖作者后来写的内容 |

这是示例需求。下方案例分开列出已有测试和仍需验证的行为。

## 两个产品，两个决定

| 案例 | 关键问题 | 可带走的内容 |
| --- | --- | --- |
| [Fictionwick · 作者又改了稿](cases/fictionwick.zh-CN.md) | 谁决定哪一句留下？ | 同一需求的方案比较、模型选择、成本、PRD、提示词、验收、反馈与复盘 |
| [Pausewick · 观众追问两次](cases/pausewick.zh-CN.md) | 回到演讲的哪一句？ | 书签恢复、回答依据和人工接管的独立检查 |

## 按问题选技能

| 想做的决定 | 调用 | 得到什么 |
| --- | --- | --- |
| 同样的任务，别的产品怎么处理？ | [`$aipm-compare`](skills/aipm-compare/SKILL.zh-CN.md) | 可核对的操作对比和取舍 |
| 这一步用规则还是模型？ | [`$aipm-model`](skills/aipm-model/SKILL.zh-CN.md) | 限制条件、对照实验和切换条件 |
| 每次真正被采纳的结果花多少钱？ | [`$aipm-cost`](skills/aipm-cost/SKILL.zh-CN.md) | 可复算的月账单与采纳成本 |
| 用户、应用、模型分别决定什么？ | [`$aipm-prd`](skills/aipm-prd/SKILL.zh-CN.md) | 一页需求和异常处理 |
| 哪些内容可以交给模型？ | [`$aipm-prompt`](skills/aipm-prompt/SKILL.zh-CN.md) | 可用提示词、示例和应用端检查 |
| 哪种错误足以推迟上线？ | [`$aipm-eval`](skills/aipm-eval/SKILL.zh-CN.md) | 用例、判定规则和证据缺口 |
| 用户说「不好用」，先改什么？ | [`$aipm-feedback`](skills/aipm-feedback/SKILL.zh-CN.md) | 去重后的事件、影响与优先级 |
| 错误第一次出现在哪一步？ | [`$aipm-failure`](skills/aipm-failure/SKILL.zh-CN.md) | 复现路径、区分原因的实验和回归用例 |

## 本地试用

解压后，在项目根目录打开 Codex。未安装时可直接试这一句。

> 读取 `skills/aipm-eval/SKILL.md`，按其中的方法为「观众提问两次后，演讲仍能从原句继续」写三条验收测试。没有实测记录，请标明待验证。

想长期使用时，把需要的技能文件夹完整复制到 Codex 的 `$CODEX_HOME/skills/`（通常是 `~/.codex/skills/`），打开新会话，用表格里的名称调用。保留已存在的同名目录，先处理版本差异。每个技能都有英文指令和中文对照，回答沿用提问语言。

### 先试一次容量规划

[下载 v0.2](https://github.com/liaowu-alex/ai-pm-skills/archive/refs/tags/v0.2.zip) 并解压，用浏览器打开 [capacity.html](skills/aipm-cost/assets/capacity.html)，即可离线使用双语试算器。GitHub 文件页只显示源码。

在项目根目录使用 Node.js 18+ 运行示例。机器数量、费率和增长是假设值。变更 [参数文件](skills/aipm-cost/scripts/example.json) 之后可以重算。

```sh
node skills/aipm-cost/scripts/run.mjs skills/aipm-cost/scripts/example.json
```

### 只复算 token 成本

在项目根目录用 Python 3.10 或更高版本执行。以下是假设费率，按每百万 token 计价，不需要 API 密钥。

```sh
python3 skills/aipm-cost/scripts/estimate.py --tasks 1000 --input-tokens 800 --output-tokens 200 --input-per-million 2 --output-per-million 8 --attempts 1.25 --accepted 800 --fixed 6 --currency USD
```

1,000 个任务共尝试 1,250 次，调用费 4 美元，固定费 6 美元。月总额 10 美元，800 个被采纳的结果平均每个花费 0.0125 美元。运行 `python3 skills/aipm-cost/scripts/test_estimate.py` 可以检查计算逻辑。
