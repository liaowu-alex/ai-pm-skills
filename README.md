# AI PM Skills

[![English](https://cdn.jsdelivr.net/gh/AlexsStudio/.github@d8349fe0eeea39404541ca66e1601c250e79d681/profile/assets/lang-en-active.svg)](#ai-pm-skills) [![简体中文](https://cdn.jsdelivr.net/gh/AlexsStudio/.github@d8349fe0eeea39404541ca66e1601c250e79d681/profile/assets/lang-zh.svg)](README.zh-CN.md)

**The user changed their mind while the model was working. What should the product do next?**

Eight standalone product management skills from [Alex’s Studio](https://github.com/AlexsStudio). Take one user action from a design decision to a release check, or pick the skill that answers today's question.

[Try a rewrite in Codex](#try-one-decision) without installing any skills.

## v0.2 · From a design choice to a release

| Decision | Start here |
| --- | --- |
| Which agent needs a stronger model? | [Route by task](skills/aipm-model/SKILL.md) and compare cost, latency and risk |
| Buy, rent or pay per call? | [Capacity and cost](skills/aipm-cost/SKILL.md) separates a busy fleet from a model that no longer fits |
| What changed since the last release? | [PRD workflow](skills/aipm-prd/SKILL.md) · [Four linked snapshots in Chinese](skills/aipm-prd/examples/fictionwick/PRD-v2.0.md) |
| How much instruction is enough? | [Six prompt types](skills/aipm-prompt/SKILL.md) from short edits to tool contracts |
| What would block release? | [Feature, model, agent and end-to-end checks](skills/aipm-eval/SKILL.md) · [Worksheets](skills/aipm-eval/templates.md) |

## Try one decision

[Download v0.2](https://github.com/liaowu-alex/ai-pm-skills/archive/refs/tags/v0.2.zip) and unzip it. Open the folder containing `skills/` in Codex and paste this prompt.

```text
Read skills/aipm-prd/SKILL.md and skills/aipm-eval/SKILL.md.
An author asks AI to rewrite “He boarded the train.”
While waiting, the author changes it to “He stepped back onto the platform.”
The AI suggests “He caught the last train.”

Which sentence should stay in the draft?
What if the author deletes the sentence instead and keeps typing?
Give one rule and a table of actions, expected behavior and release blockers.
Mark the checks as unrun. Reply in chat and leave files unchanged.
```

**Example answer · Checks not yet run**

**Keep the author's latest edit, including a deletion.** In the first case, “He stepped back onto the platform” stays in the draft. Show the suggestion separately and label it as based on an earlier draft.

| Action | Expected behavior | Proposed release blocker |
| --- | --- | --- |
| The author edits while waiting | Writing can continue | The editor locks until generation finishes |
| The old suggestion arrives | The latest text stays in place beside the suggestion | An automatic write replaces the author's edit |
| The author dismisses the suggestion | The latest sentence remains | Dismissal restores the original sentence |
| The author deletes the sentence and keeps typing | Show the suggestion separately. Discard leaves the draft untouched. To reinsert, the author chooses a location and confirms. | The editor restores the sentence automatically or overwrites what the author typed next |

This is a proposed specification. The cases distinguish existing test coverage from checks that still need to run.

## Two products, two decisions

| Case | Decision | What to take away |
| --- | --- | --- |
| [Fictionwick · A draft changes](cases/fictionwick.md) | Who decides which line stays? | All eight skills applied to one feature, from design choices to failure analysis |
| [Pausewick · Two interruptions](cases/pausewick.md) | Where should the talk resume? | Separate checks for bookmarks, factual support and manual control |

## Pick a skill

| Question | Invoke | Result |
| --- | --- | --- |
| How do alternatives handle the same task? | [`$aipm-compare`](skills/aipm-compare/SKILL.md) | Sourced workflow comparison and tradeoffs |
| Does this step need a model? | [`$aipm-model`](skills/aipm-model/SKILL.md) | Constraints, a baseline trial and a switch condition |
| What does one accepted result cost? | [`$aipm-cost`](skills/aipm-cost/SKILL.md) | A reproducible monthly estimate and unit cost |
| Who gets to decide what changes? | [`$aipm-prd`](skills/aipm-prd/SKILL.md) | A short spec with recovery behavior |
| What belongs in the model request? | [`$aipm-prompt`](skills/aipm-prompt/SKILL.md) | A prompt, a response example and app checks |
| Which failures should hold a release? | [`$aipm-eval`](skills/aipm-eval/SKILL.md) | Acceptance cases, decision rules and evidence gaps |
| Which user reports deserve attention first? | [`$aipm-feedback`](skills/aipm-feedback/SKILL.md) | Distinct incidents, impact and priorities |
| Where did the failure begin? | [`$aipm-failure`](skills/aipm-failure/SKILL.md) | Reproduction, competing causes and regression checks |

## Try locally

Open the extracted project folder in Codex. To try a skill without installing it, ask the following.

> Read `skills/aipm-eval/SKILL.md` and use it to design three checks for resuming the same sentence after two audience questions. Mark them unrun because I have no measurements.

For repeated use, copy each desired skill directory into `$CODEX_HOME/skills/` (usually `~/.codex/skills/`), preserving existing versions, and start a new session. Invoke by name as shown above. The instructions are in English. Responses follow the language of your request.

### Try a capacity estimate

[Download v0.2](https://github.com/liaowu-alex/ai-pm-skills/archive/refs/tags/v0.2.zip), unzip it and open [capacity.html](skills/aipm-cost/assets/capacity.html) in your browser. The calculator runs offline. GitHub displays the HTML source.

From the project root, run the illustrative [scenario](skills/aipm-cost/scripts/example.json) in Node.js 18 or newer. Replace all rates, capacity and growth assumptions with your own.

```sh
node skills/aipm-cost/scripts/run.mjs skills/aipm-cost/scripts/example.json
```

### Check token costs offline

Run from the project root with Python 3.10 or later. Rates are hypothetical and priced per million tokens. No API key is needed.

```sh
python3 skills/aipm-cost/scripts/estimate.py --tasks 1000 --input-tokens 800 --output-tokens 200 --input-per-million 2 --output-per-million 8 --attempts 1.25 --accepted 800 --fixed 6 --currency USD
```

1,000 tasks take 1,250 attempts. Usage costs $4 and fixed costs add $6. The monthly total is $10, or $0.0125 per accepted task across 800 acceptances. Run `python3 skills/aipm-cost/scripts/test_estimate.py` to check the calculations.
