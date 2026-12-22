# 验收记录表 · Acceptance worksheets

每次复制需要的表格，保留原始用例和历次结果。每个用例、尝试或交接单独一行。先填计划，执行后再填实测和结论。  
Copy the relevant sheets per release. Preserve earlier records. Give each case, attempt or handoff its own row. Fill in the plan before attaching observations and decisions.

## 评审范围 · Scope

| 项目 / Product | PRD 版号与需求 ID / PRD and requirement | 基线与候选版本 / Baseline and candidate | 环境与数据版本 / Environment and dataset | 验收人及日期 / Owner and date |
| --- | --- | --- | --- | --- |
| … | … | … | … | … |

| 范围内外与原因 / Scope and exclusions | 样本分组、数量及重复次数 / Strata, counts and repeats | 统计单位 / Unit | 指标、门槛及来源 / Metrics, thresholds and source | 阻断项与预算 / Blockers and limits |
| --- | --- | --- | --- | --- |
| … | … | … | … | … |

## F · 功能验收 / Feature

| ID 与需求 / Requirement | 前置状态 / Start | 用户操作 / Actions | 预期、禁止行为及恢复 / Expected, forbidden and recovery | 实际状态与证据 / Actual and evidence | 结果与缺陷 / Verdict and defect |
| --- | --- | --- | --- | --- | --- |
| F… | … | … | … | … | 未执行 / Unrun |

## M · 模型评测 / Model

| 样本 ID 与分组 / Item and stratum | 模型、提示词版号、参数、轮次 / Model, prompt, settings and trial | 输入与依据 / Input and source | 可接受答案、禁答、评分 / Criteria and rubric | 原始输出、得分与耗时 / Output, score and latency | 结果与证据 / Verdict and evidence |
| --- | --- | --- | --- | --- | --- |
| M… | … | … | … | … | 未执行 / Unrun |

## A · 单 Agent / Single agent

| 任务 ID、目标及输入 / Task, goal and input | Skill、工具版本与权限 / Skill, tools and permissions | 预期动作、预算与停止条件 / Actions, budget and stop rule | 实际调用顺序、重试与回执 / Calls, retries and receipts | 回复、状态变化及停止原因 / Response, effects and stop reason | 结果与证据 / Verdict and evidence |
| --- | --- | --- | --- | --- | --- |
| A… | … | … | … | … | 未执行 / Unrun |

## E · 多 Agent / Multiple agents

每次交接记一行，每条完整任务另记一行。  
Log one row per handoff and a separate summary per complete task.

| 任务与轮次 / Task and turn | 发送方、接收方与版本 / Sender, receiver and versions | 输入与预期输出 / Input and expected output | 实际接收、校验和执行次数 / Receipt, validation and executions | 用时与费用 / Time and cost | 结果与证据 / Verdict and evidence |
| --- | --- | --- | --- | --- | --- |
| E… | … | … | … | … | 未执行 / Unrun |

| 任务 / Task | 用户请求与故障注入 / Request and fault | 最终交付标准 / Expected delivery | 实际输出、状态和降级 / Outcome, state and fallback | 总等待、总费用、首个异常交接 / Wall time, spend and first bad hop | 结果与证据 / Verdict and evidence |
| --- | --- | --- | --- | --- | --- |
| E… | … | … | … | … | 未执行 / Unrun |

## 结论与复测 · Decision and retest

每个适用层分别填写。保留通过率的分子与分母，另报未执行和无法判定数。  
Use one row per applicable suite. Keep the numerator and denominator. Separate unrun and inconclusive counts.

| 层级与版本 / Suite and version | 通过、失败、未执行、无法判定 / Pass, fail, unrun, inconclusive | 通过率及覆盖 / Passed per judged, judged per planned | 阻断项与决定 / Blockers and decision | 缺陷、负责人、目标版本 / Issue, owner and target | 复测用例与新证据 / Retest IDs and new evidence |
| --- | --- | --- | --- | --- | --- |
| … | … | … | … | … | … |
