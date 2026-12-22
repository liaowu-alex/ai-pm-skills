---
name: aipm-model
description: Select models, rules and tools for a product workflow. Map main agents and subagents to their tasks, set routing and fallback conditions, and compare end-to-end quality, cost and latency (模型选型、技术方案、多 Agent 分工).
---

# Map the work before selecting models

Choose an architecture for a feature, one agent or several cooperating agents. Compare rules, tools and models for each job. State when to escalate, fall back or involve a person.

Write in the requester's language. Map one user task before naming specific models. Without comparable results, give candidate combinations, the smallest useful trial and the open questions.

## 1. Draw the task graph

Trace one request through acceptance by the user. Consider the existing workflow, rules or tools, one model call, a single agent with tools and a parent delegating to subagents. Split work across agents only when independent contexts, permission boundaries, parallel work or demonstrable quality gains justify the overhead.

- Show dependencies with arrows and concurrent tasks as parallel branches. For each node record the owner, allowed tools, data read, output and recipient. Draw retries and rework separately as bounded loops.
- One agent may use several models. Multiple agents may share a service. Record call frequency, peak concurrency, cache reuse and shared quotas. Keep final writes, permission checks and exact state restoration under application control.
- Ask what downstream work a mistake would affect and whether a person can detect and undo it. Try rules or a small model first for frequent, verifiable, low-risk work. Even a short routing decision can affect the entire chain. Grade by consequence.

## 2. Fill out one record per role

Screen hard constraints first. Compare the total cost of eligible configurations.

| Field | Question |
| --- | --- |
| Role and inputs | Which step of which agent? What modalities, context length and output consumer? |
| Candidate and deployment | Rules, retrieval, specialized model, small model, strong model or human? Record version, quantization, hardware, API or local deployment and region. |
| Requirements and evidence | What tool argument accuracy, allowable miss rate, wait, budget, data restrictions and peak throughput are required? What was measured? |
| Routing and exit | Which observations allow the cheaper path? When do you escalate, retry, stop or hand off? Who preserves the original state? |

Verify actual deployment, data terms and permissions. Brand and hosting region alone cannot establish compliance. Label measurements, vendor claims, assumptions and unknowns separately. Use dated primary sources for changing prices, capabilities or terms. Mark unresolved hard constraints as pending. A selection request does not authorize paid trials.

## 3. Worked design

**Pausewick audience questions.** The architecture and rates below are hypothetical. No models were called. The user task runs from a question through a supported answer and resumption at the original sentence.

App saves a lecture bookmark → classification and retrieval run concurrently → presenter agent drafts an answer from evidence → verifier subagent checks support → app hands control to the speaker for approval and resumes from the bookmark.

| Node | Input → output | First candidate and rationale | Escalation or exit |
| --- | --- | --- | --- |
| Bookmark and resume | Slide and sentence number → resume location | Deterministic application state | If stale, let the speaker choose a location |
| Classification | Question → topic and synthesis flag | Small model for frequent classification into a closed set | Clarify ambiguity. Never interpret a question as a navigation command |
| Retrieval | Question and authorized corpus → excerpts and IDs | Try search first, then compare vector search if semantic recall is low | Admit missing evidence. Stop on permission failure |
| Presenter | Question and evidence → sourced draft | Medium model M for single facts, strong model L directly for synthesis | Hand unresolved contradictions to the speaker |
| Verifier | Draft and original evidence → pass or fail with flagged sentences | Rules for IDs and numbers, specialized small model for semantic support | Block unsupported numbers. Replace the verifier if misses exceed the limit |

Use the same ordinary, multi-source, unsupported and instruction-contaminated cases for every candidate. Compare with simply displaying retrieved excerpts. Measure classification misses, retrieval recall, answer support and verifier misses independently. Then test safe resumption. Add independent human sampling when generator and verifier may share errors.

## 4. Combine costs and capacity

This example covers variable spend and service time through verification. It excludes queuing, network, fixed hardware, speech playback and human time. All 1,000 requests have authorized evidence. There are no retries. Route 900 directly to M and 100 directly to L.

| Step | Calls | CNY per call | CNY subtotal | Assumed service time |
| --- | --- | --- | --- | --- |
| Classify | 1,000 | 0.001 | 1 | 0.08 s |
| Retrieve | 1,000 | 0.002 | 2 | 0.12 s |
| M answers | 900 | 0.010 | 9 | 0.60 s |
| L answers | 100 | 0.040 | 4 | 1.50 s |
| Verify | 1,000 | 0.004 | 4 | 0.20 s |

- **Spend.** Routing costs 20 CNY. Keeping all else fixed and sending every answer to L costs 1 + 2 + 40 + 4 = 47 CNY. With 970 accepted results, routing costs about 0.0206 CNY per acceptance. Compare acceptance rates and critical errors on matched tasks before choosing the cheaper configuration.
- **Branches.** Expected calls per node = user tasks × fraction reaching the node × average calls per reached task. Total = sum of model and tool charges + shared fixed costs. Calling M and then escalating to L incurs both charges. Include retries, fan-out and repeated context. Actual call counts already include retries. For local inference use measured capacity and allocated machine costs, counting hardware once.
- **Wait.** Sum sequential times. For parallel branches that must all finish, use the longest. M takes max(0.08, 0.12) + 0.60 + 0.20 = 0.92 seconds. L takes 1.82 seconds. Measure user request to visible result separately. Calculate p95 from complete request samples. Summing node p95s is invalid.
- **Capacity.** At steady load, mean in-service calls per role ≈ tasks per second × mean calls to that role per task × mean service seconds. At 20 tasks per second, M averages 10.8 and L averages 3 concurrent calls. To size machines, benchmark sustained per-machine throughput, memory, queue delay and headroom for bursts on the target configuration. Test colocated roles together.

## 5. Say what would change the decision

Hold inputs, scoring rules and timing boundaries constant. Record date, sample strata and counts, versions, settings, retries and deployment. Report coverage across attempts, quality of valid outputs, end-to-end latency and total cost per accepted result, including the costs of refusals, failures and human review.

A proposed release blocker could be one unsupported number spoken in the test set. On a strong-model timeout, fall back only to a route that meets the same thresholds. Otherwise show the evidence or involve the speaker. Stop at the cost, retry or time limit. Finish with the recommended combination, strongest counterexample, missing evidence and a switch condition.
