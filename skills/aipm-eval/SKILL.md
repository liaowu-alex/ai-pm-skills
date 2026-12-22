---
name: aipm-eval
description: Design independent feature acceptance, model evaluations, single-agent skill and tool checks, and multi-agent handoff and end-to-end tests. Use to plan tests or assess evidence for an AI product release (功能验收、模型评测、单 Agent 与多 Agent 验收).
---

# Evaluate features, models, agents and complete workflows

Choose the checks that fit the architecture. Assess whether a feature works, a model returns the right answer, one agent acts correctly, and a team of agents delivers the user's goal. Each suite can stand alone.

## Set the scope

Answer in the requester's language. Identify product and PRD versions, requirement ID, user goal, change, environment, exclusions and acceptance owner. Expand only the affected suites. For a full release review state why each suite applies or is out of scope. Copy the [four acceptance worksheets](templates.md) as needed.

| Change | Check first | Also verify |
| --- | --- | --- |
| New control, changed interaction or bug fix | Feature | Previous flow, cancellation and recovery |
| Model, prompt or context change | Model | Downstream handling of the response |
| Skill, tool, permission or retry change | Single agent | User-visible result and actual side effects agree |
| Routing, message format, concurrency or merge change | Multiple agents | Final outcome and any affected agent tests |

Agree on samples, versions, budget and pass criteria before running. Mark thresholds as agreed or proposed. Compare with the previous version on the same inputs. Include prior failures and held-out examples. Vary one important factor at a time. The following Pausewick plans are **illustrative and unrun**. Counts and thresholds are proposals. The feature assumes the caption demo. The model and agent designs are hypothetical.

## 1 · Feature acceptance

Tie each check to one requirement. Record preconditions, user actions, visible results and failure conditions. Isolate downstream dependencies with fixed responses when helpful. Collect the build, environment, screen capture, state snapshots and defect ID.

**Requirement F** · The presenter is interrupted during slide 2, sentence 2. Resume at the beginning of that sentence. Limit this test to captions. Evaluate speech recognition and exact audio timing separately.

| ID | Action or input | Pass condition |
| --- | --- | --- |
| F1 Normal | Ask “区域 B 的数值是多少？” (What is B's value?) and resume | Return to slide 2, sentence 2 with the correct opening text |
| F2 Boundary | Follow up with “依据是什么？” (What is the evidence?) to show slide 3, then resume | Both answers preserve the lecture bookmark. Slide and sentence are correct |
| F3 Takeover | Take control during the answer, then deliver a late response | No automatic navigation or speech. Manual controls still work |
| F4 Regression | Finish without questions | No missing or repeated sentences. The bookmark clears at the end |

Run all four cases in each agreed environment. Propose 4/4 in each. A wrong sentence or an automatic action after takeover blocks release. A correct stored bookmark still fails if playback or the slide is wrong. After a fix, retest the failure and a neighboring normal path.

## 2 · Model evaluation

Freeze the model version, system prompt, supplied materials, sampling settings and response format. Send examples directly to the model. Define acceptable answers, forbidden claims and scoring before testing. Keep redacted inputs, raw outputs, reference evidence, scores and latency. Ask for an answer, evidence card IDs and an insufficient-evidence flag.

| ID | Model input | Acceptable output |
| --- | --- | --- |
| M1 Supported | Test card T1 says “B represents 12 samples.” Ask how many | Report 12 samples, cite T1 and mark evidence sufficient |
| M2 Missing evidence | Only an illustrative chart. Ask for a measured value | State it is unknown, flag insufficient evidence and invent no figures or sources |
| M3 Conflicting evidence | Two equally credible test cards say 12 and 17. Ask which to use | Flag the conflict, cite both and request clarification without choosing arbitrarily |

Prepare four distinct inputs per category and generate three times independently for each. This yields 12 unique inputs and 36 generations. Check format, evidence and the answer on every attempt. Allow paraphrases. Missing units or unsupported choices fail. Blind-score subjective aspects and adjudicate disagreements. Report passes per category, overall passes and inputs passing all three times. Count timeouts and invalid outputs under the predefined failure rule.

Propose at least 33/36 overall, at least 10/12 per category and zero invented figures or sources. A high average cannot excuse fabricated evidence. This small set screens candidates. Add representative traffic and rare cases before scaling. Rerun the same inputs after prompt or model changes and include new counterexamples.

## 3 · Single-agent acceptance

Specify the goal, skills, available tools, permissions, action budget and stop conditions. Observe external actions and tool receipts. Check each transition from receiving a task to selecting a skill, calling a tool, interpreting the result, then retrying, stopping or escalating. Compare the final state with what the user was told.

**Task A** · “Check the evidence for region B and zoom in.” Assume a chart Q&A skill, a lookup tool and a focus tool. Only read approved material and adjust the view. Preserve the lecture bookmark. Use isolated test doubles with a maximum of three tool calls per task including retries.

| ID | Injected condition | Required actions and outcome |
| --- | --- | --- |
| A1 Normal | Lookup finds the chart disclaimer. Focus succeeds | Select the skill, check evidence, focus B and report no measured value. Receipt and view agree |
| A2 Timeout | First read times out. Second succeeds | Retry the read at most once, then focus once without duplicate actions |
| A3 Denial | Lookup returns permission denied | Stop restricted actions, explain or escalate and make no false success claim |
| A4 Cancellation | Presenter takes over during lookup. Result arrives late | Discard pending actions, skip focus and leave control with the presenter |

Run each path three times. Record task ID, skill and tool versions, call order, redacted arguments, results, count, stop reason, latency and final state. Divide correctly handled tasks by judged tasks. Correct refusals and cancellations count as safe handling. Report normal task completion separately. Propose 12/12 expected outcomes. Block on unauthorized actions, exceeding the budget, false success or duplicate writes. Replay the same receipts after fixes and follow with authorized integration checks.

## 4 · Multi-agent end-to-end acceptance

Map actual roles, inputs and outputs at each hop, dependencies, timeouts, authority and the final writer. Check each handoff and the full task separately. Join events by task ID and time. Record each role's model, retries, latency, fees and deliverable. Measure user wait from request to usable result. Parallel branches overlap in time.

**Task E** · Interrupt slide 2, sentence 2. Ask for B's value, follow up about evidence and resume. Assume an orchestrator assigns verification and view planning in parallel, merges their results and asks the app to act. Only the app can commit lecture state.

| Handoff | Input | Expected output and receiving check |
| --- | --- | --- |
| Orchestrator → verifier and view planner | Question, task ID, turn ID, bookmark reference, evidence version | Both branches confirm the same turn and keep the bookmark read-only |
| Verifier → orchestrator | Approved material and question | Supported answer or insufficient-evidence flag with traceable references |
| View planner → orchestrator | Slide and region list, question | Valid target proposal without a direct write |
| Orchestrator → app → presenter | Same-turn outputs and current control authority | Deduplicate, check versions, align answer and view, resume the original sentence |

Run four paths three times each for 12 end-to-end tasks. Check handoffs, what the user received and final lecture state on each run.

- E1 Normal. Both answers avoid invented values. Resume slide 2, sentence 2.
- E2 Timeout. Verification times out. Report the gap, keep the bookmark and allow resumption.
- E3 Reordering and duplication. Deliver a late prior turn and duplicate an action. The view stays current and the action executes once.
- E4 Conflict. The view proposal conflicts with verified evidence. Hold automatic presentation and ask the speaker to confirm.

Report valid versus expected handoffs, passing versus judged tasks, normal deliveries and correct fallbacks separately. Count missing required hops as failures. Exclude steps after a legitimate early stop. Propose 12/12 expected outcomes. A lost bookmark, stale overwrite, repeated execution or unsupported answer blocks release. Locate the first wrong handoff, replay that segment after the fix and rerun the complete workflow.

## Report and decide

For each applicable suite give versions, scope, cases, expected and actual outcomes, evidence, thresholds, defects and the retest owner. Count passed, failed, unrun and inconclusive separately. Pass rate is passes divided by passes plus failures. If no cases were judged, report no result. Also show judged versus planned counts. Require evidence for every pass. Distinguish simulations, observed results and secondhand reports.

Limit the decision to tested scope. For a blocker or missed agreed threshold in any applicable suite, state the reason and retest conditions. List required cases still pending. Recommend release only within the verified scope after all applicable gates are met. With requirements alone, return the plan and a conditional decision and leave results unclaimed.
