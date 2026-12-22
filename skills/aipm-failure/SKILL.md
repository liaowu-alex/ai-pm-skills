---
name: aipm-failure
description: Investigate a concrete bad result in an AI product, isolate competing explanations and propose a regression test (Bad Case 分析、失败复盘、错误归因). Use when there is a specific failure to reconstruct.
---

# Locate the earliest divergence

Answer in the requester's language. Preserve the smallest useful redacted input and the user's expected outcome. Mark synthetic incidents and missing observations explicitly.

1. Build a short timeline from the original intent to what the person finally saw. Track the relevant state before the request, any intervening action, the returned content and the application's action. Label observed facts, reported facts and inferences separately.
2. Find the first known difference between expected and observed state. If the interval is uncertain, give the last confirmed good state and the first confirmed bad one. Avoid attributing the cause to a model from the final screen alone.
3. Compare plausible causes that would need different fixes. For each, give a discriminating observation and what finding would rule it out. Replaying a fixed response while changing only timing can separate state handling from generation quality.
4. Recommend an immediate safe recovery, the smallest supported fix or investigation, and a regression case with explicit pass and fail observations. Include a neighboring normal case to catch overcorrection. Call a cause confirmed only when the evidence distinguishes it from alternatives.

**Example.** The speaker resumes one sentence early. Inspect the stored bookmark before each question and the actual seek target. A correct bookmark with a wrong seek points to restoration. A bookmark that changes during follow-up points to saving. Preserve manual resume while investigating.
