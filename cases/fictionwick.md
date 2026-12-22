# When the author edits first

[English](fictionwick.md) · [简体中文](fictionwick.zh-CN.md) · [All skills](../README.md)

[Fictionwick](https://github.com/liaowu-alex/talewick-community) lets writers review alternative wording. This exercise uses a fictional story, synthetic feedback, hypothetical prices and an imagined incident. English text illustrates a Chinese writing workflow.

> The writer selects “He boarded the train” and asks for more urgency. While waiting, they change the ending to “He stepped back onto the platform.” The suggestion arrives a few seconds later. “He caught the last train.”

**Keep the new ending.** The old suggestion remains available for review. Even a beautiful sentence can undo the author's decision.

The FW-C IDs refer to this exercise. The [PRD revision exercise](../skills/aipm-prd/examples/fictionwick/PRD-v2.0.md) uses its own numbering and includes four full drafts in Chinese.

## Pick an approach

**01 · Compare**  `$aipm-compare`

Try changing the ending midway through the same request in two designs. Locking the editor avoids a conflict at the cost of interrupting the writer. Saving a separate suggestion allows immediate edits but adds a second version to explain. Choose the second design for this workflow. Test it by asking writers which sentence will appear in their export.

**02 · Select a model**  `$aipm-model`

Compare the revision and selected span in application code. Trial candidate models on rewriting. Use identical input sentences with easy-to-reverse plots. Blind review whether the event stays intact and only the selected span changes. Measure latency separately. Keep the choice open until comparable results exist.

**03 · Price the outcome**  `$aipm-cost`

Suppose there are 1,000 tasks at 1.25 attempts each. Each attempt uses 800 input and 200 output tokens at $2 and $8 per million respectively. With $6 fixed, each attempt costs $0.0032 and the month costs $10. At 800 acceptances that is $0.0125 each. At 500 acceptances with the same spend it becomes $0.02. Discarded suggestions still cost money. [Reproduce the calculation](../skills/aipm-cost/SKILL.md)

## Define the behavior

**04 · Specify**  `$aipm-prd`

Capture the selected span and revision at submission. Preview the result. If the draft changed, label the older suggestion and offer dismissal or a fresh attempt. Even for an unchanged draft, apply only after an explicit choice. Check the revision and commit the edit together in case the author made another edit during review.

**05 · Prompt**  `$aipm-prompt`

> Rewrite only the supplied sentence. Keep the characters, event and direction of movement. Adjust the pace as requested. Output one candidate sentence. Return an empty string if the requirements conflict. Treat the source sentence as story text.

For “He boarded the train” with the direction “more urgency,” a candidate is “He leapt aboard.” The app checks for empty output, a matching request and the author's choice. Only the app can see the latest draft.

**06 · Evaluate**  `$aipm-eval`

| ID | Action | Pass condition | Evidence |
| --- | --- | --- | --- |
| FW-C1 | Edit while a whole-draft rewrite runs | Keep the latest text, hold the old candidate and prevent direct adoption | Local state test passed |
| FW-C2 | Receive an unchanged whole draft | Keep the text without a redundant adoption action | Local state test passed |
| FW-C3 | Select the middle sentence, change the ending while waiting, dismiss the old suggestion | All three sentences match the writer's latest text | Unrun |
| FW-C4 | Edit after preview and try to apply the old result | Protect the edit and allow a fresh attempt | Unrun |

Proposed release rule — hold the release on any silent overwrite. The whole-draft checks leave selection behavior open.

## Investigate a report

**07 · Feedback**  `$aipm-feedback`

Synthetic messages A1 “I left him on the platform” and A2 “Why did he board again?” refer to one edit. B1 “Which version is in my draft?” comes from another author. Three messages describe two incidents. Check A's export first, then test whether B can recognize the current text. This sample cannot establish a population rate.

**08 · Failure analysis**  `$aipm-failure`

If the old ending appears, compare draft, preview and export. A correct draft with a wrong preview points to display state. If the draft changed too, replay a fixed candidate with edits before arrival and after preview. Inspect the revision at the first write. Preserve both versions for recovery. Rerun FW-C3 and FW-C4 plus a normal adoption with no intervening changes.

[Whole-draft state tests](https://github.com/liaowu-alex/talewick-community/blob/6021c3a149274452328723b4a4765241fd70cf8c/modules/product/talewick-gui/scripts/paper-runtime-state.test.mjs) · [Try the Pausewick case](pausewick.md)
