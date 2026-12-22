# Where does the speaker resume after two questions?

[English](pausewick.md) · [简体中文](pausewick.zh-CN.md) · [All skills](../README.md)

[Pausewick](https://github.com/liaowu-alex/ip-presenter) lets an audience interrupt a live talk. Score factual support and lecture continuity separately. The following exercise uses the built-in rule and caption demo. The quoted commands remain in Chinese so they can be used directly.

## Decide · `$aipm-prd`

Save the lecture slide and current sentence at the first interruption. An answer can show a different slide. Follow-ups must preserve the lecture bookmark. On resume, restart the interrupted sentence. Repeating part of a sentence gives the audience the whole thought. Exact audio timing is outside this requirement.

## Rehearse · `$aipm-eval`

This proposed walkthrough uses the [demo materials](https://github.com/liaowu-alex/ip-presenter/blob/ac6fcef741ac17125871fde8ab5b2389f9005ca5/frontend/src/demo.js). The full sequence is unrun.

| Moment | Action | Expected observation |
| --- | --- | --- |
| Halfway through slide 2, sentence 2 | Ask “区域 B 的数值是多少？” (What is the value of B?) | Focus on B, explain that the chart has no measured value and bookmark slide 2, sentence 2 |
| After the answer | Ask “依据是什么？” (What is the evidence?) | Show slide 3 on evidence limits while preserving the original bookmark |
| After the follow-up | Say “继续汇报” (Continue the talk) | Return to slide 2 and restart the sentence beginning “数值只用于测试图片展示” |
| A separate run | Take over manually during the answer | Earlier speech cannot advance the slide without the speaker |

Proposed blockers include inventing a number, resuming at the wrong sentence or advancing after takeover. A correct answer does not compensate for a lost bookmark.

## Hypothetical failure · `$aipm-failure`

If playback continues on slide 3, compare bookmarks before and after the follow-up. A changed bookmark points to the save path. If it still reads slide 2, sentence 2, compare the restore target with the last navigation event. A late answer may have moved an already restored view. Rerun with a single question as a control.

**Existing evidence** · Three [local runtime tests](https://github.com/liaowu-alex/ip-presenter/blob/ac6fcef741ac17125871fde8ab5b2389f9005ca5/tests/runtime.test.mjs) passed for bookmark persistence across follow-ups, restoring a scene and sentence, and preventing old speech from advancing after takeover. They use simulated speech and stage components. The full walkthrough and live microphone behavior remain unverified.

[See all eight skills in the Fictionwick case](fictionwick.md)

[Choose models by role](../skills/aipm-model/SKILL.md) · [See all four evaluation plans](../skills/aipm-eval/SKILL.md)

The routing and multi-agent examples explore two possible architectures. Both are hypothetical.
