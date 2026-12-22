---
name: aipm-cost
description: Compare metered API pricing, rented servers and purchased hardware for an AI workload. Estimate throughput, peak fleet size, when model upgrades will exceed local capacity, and cost per accepted result (API 计价、本地部署、自购硬件、单机吞吐、模型承载窗口、扩容与成本估算).
---

# What does a task cost, and how long can this hardware run the model?

Price the same workload three ways using a third-party API, rented servers and hardware you own. Check output quality, response time and data requirements before comparing cost per accepted result. Replace the illustrative prices and growth assumptions with quotes, invoices and benchmark results.

## Define the unit of work

Count one video delivered to a user as one task. Script generation, image generation, rendering and review are separate stages. Discarded results, retries and escalation to a more capable model can all incur charges.

- Let D be daily task submissions and d be operating days per month. Monthly volume Q = D × d. Use actual monthly volume directly when available. Count each accepted task once to obtain A. Divide total spend by Q for cost per task and by A for cost per accepted result. If A is zero or unknown, report that separately and leave the ratio undefined.
- For each stage, record the probability p of reaching it, calls k per trigger and mean attempts r per call including the first. Monthly calls at that stage = Q × p × k × r. Use actual billable call counts directly when available. If 10% of first attempts fail and only those calls get one retry, r = 1.1.
- Document the model, version, region, pricing date, numerical precision, context length, output size and acceptance criteria for each workflow. Add costs across parallel agents and use the critical path for elapsed time. Calculate each option separately when retries or acceptance rates differ. Label unmeasured inputs as assumptions and keep currencies separate.

## 1. Reconstruct the API bill

For each independent meter, record monthly event count N, usage q per event, billing increment b, monthly free allowance F, units u per quoted block and price P per block.

1. Use raw q when there is no rounding. Otherwise, bill ceil(q ÷ b) × b per event. For identical events, multiply by N. For varying quantities, round each event before summing. Rounding the average duration can misstate the bill.
2. Line cost = max(0, monthly billable quantity − F) × P ÷ u. Apply a shared allowance once per billing pool. For progressive tiers, price the quantity in each tier separately and sum. For a volume discount that applies to all usage, reprice the full quantity at the qualifying rate.
3. Monthly spend = fixed fees + sum of independent line costs + uncovered storage, egress, tools and other charges. Add overages to bundle fees and apply minimum commitments and credits according to the contract. Discount only eligible batch usage. Reconcile one task, one full day and the full month against billing records.

| Meter | Calculation | Check |
| --- | --- | --- |
| Text and multimodal tokens | (uncached input × input rate + cache reads × read rate + separately billed cache writes × write rate + output × output rate) ÷ units per block | Normalize rates to one basis. Multiply per-thousand prices by 1,000 for per-million rates. Avoid counting reasoning or image tokens twice when already included. |
| Requests or tools | Billable events × price per event | Include retries, subagents, searches, reranking and any per-session tool fees. |
| Images, pages or characters | Sum output count × rate for each class | Check resolution, quality, number of variants and whether filtered images are billed. |
| Seconds or minutes | Round each clip to the billing increment and multiply by the time rate | Distinguish input audio, output video and inference runtime. At whole-minute increments, 61 seconds costs 2 minutes. |
| Compute or reserved capacity | Instances × billable hours × hourly rate + uncovered charges | Distinguish GPU-hours from server-hours. A server rate already covers its GPUs. Include idle time for always-on instances. |
| Mixed workflows | Price each stage once with its own meter | Drop a separate script token charge if script generation is bundled with video. |

## 2. Measure throughput before sizing the fleet

Fix the model, hardware, concurrency, precision and task specification. Warm up and run sustained tests with representative inputs. For typical, long-input and peak-load runs, record batches completed, failures, peak memory on the busiest GPU, whole-server power, queue time and end-to-end P95. P95 is the time within which 95% of requests finish. A 5-second video may take 60 seconds to render.

Let B be attempts completed per batch on one server, S measured seconds per batch, H powered hours per day, a availability, u target utilization after reserving headroom, and r mean attempts per task. Express a and u as fractions. B and S already reflect concurrency and GPU count. If effective throughput was measured directly, adjust only for losses the measurement omits.

| Question | Calculation |
| --- | --- |
| How much can one server finish daily? | Attempts C = floor(H × 3,600 × a × u ÷ S) × B. Tasks per server per day = floor(C ÷ r). |
| How many servers cover daily volume? | n_day = ceil(D × r ÷ C). If C is zero, a single batch cannot finish within the available window. |
| How many cover sustained peak traffic? | n_peak = ceil(peak tasks per hour × r × S ÷ (3,600 × B × a × u)). Replay real arrivals to test queues during short bursts. |
| How many servers and GPUs are required? | n = max(n_day, n_peak) + spare servers. GPUs = n × GPUs per server. Additional servers = max(0, n − installed servers). |
| How long is the fleet busy? | Monthly busy server-hours = ceil(D × r ÷ B) × S × d ÷ 3,600, rounding batches each day. Powered hours = n × H × d. Idle hours = powered hours − busy hours. |

These formulas assume one server type, similar tasks and a sustained peak. For a mix of short and long tasks, sum daily attempts × server-seconds per attempt across classes, then divide by effective seconds per server. Round up separately for each dedicated model pool. Retest queue delays even if both volume checks pass.

## 3. Estimate how long this configuration can support the model family

Build a table covering today's model, the next candidate and a stress case. Record the projected month, model version, quantization, maximum context or resolution, peak GPU memory, batch time, P95, quality result, required fleet and evidence. Prefer direct candidate benchmarks. If only current measurements exist, give conservative, base and optimistic assumptions plus a retest date.

- **Check fit.** Compare peak combined memory for weights, KV cache or activations, and runtime workspaces on the busiest GPU with usable memory after system reservations. Verify sharding, driver support and minimum quality. Do not assume GPU memory pools automatically. If memory is tight, trial quantization, smaller batches, shorter contexts or model parallelism. Retest quality and latency after each change.
- **Identify the first expansion month.** If a single server can run the model within quality and latency targets but the fleet is too small, record when extra servers are needed. For queue delays, add replicas and retest. For excessive single-request execution time, assess alternative hardware or models.
- **Identify the first configuration limit.** For upgrades every K months, project each metric at step j as current value × (1 + growth per upgrade)^j. Estimate memory, batch time, P95 and demand independently. Record the first upgrade month when the workload exceeds usable per-GPU memory, the latency target or the processing window. Shorten that window manually if quality, compatibility or cost becomes unacceptable earlier. Parameter count alone cannot predict speed.
- **Bound the claim.** If the current setup cannot run the workload, mark it infeasible and stop quoting its unit cost. If the 24-month scenario shows no breach, report only that the configuration met the modeled limits within the horizon. Allocate hardware cost over the period it can serve this workload and credit recoverable value on redeployment.

## 4. Allocate hardware and operating costs

| Cost | Monthly formula |
| --- | --- |
| Owned hardware | n × (purchase and deployment cost per server including GPUs − expected net resale or reuse value at exit) ÷ effective months L |
| Effective months | Use the shortest positive period among the budget horizon, configuration limit and known workload retirement date. Do not add the full purchase to monthly allocation. |
| Electricity | (busy server-hours × active server watts + idle server-hours × idle server watts) ÷ 1,000 × price per kWh × PUE. PUE is total facility energy divided by IT energy. Use 1 when the rate includes facility overhead. |
| Owned fleet total | Hardware allocation + electricity + n × per-server maintenance and rack fees + shared storage, operations, staffing, software, network and other charges. Report upfront cash separately. |
| Server rental including electricity and maintenance | n × monthly billable hours per server × all-in hourly rate + shared services. For per-second rentals, apply the billing increment to each actual session. |
| Hybrid deployment | Actual local workload cost + cloud overflow or fallback charges + extra transfers. Charge both sides when both ran the same request. Count shared fixed fees once. |

If idle machines are available, show incremental cash outlay separately and consider the opportunity cost of tying up capacity. Within one fleet size and rate tier, break-even tasks = (local fixed cost − API fixed cost) ÷ (API variable cost per task − local variable cost per task). If the denominator is zero, the result is negative or the estimate crosses a capacity step, recalculate by interval before drawing conclusions.

## 5. Work through one video example

Assume 1,500 tasks daily for 30 days, a peak of 120 tasks per hour, 1.2 attempts per task and 80% acceptance. All prices are hypothetical and in CNY. Assume equivalent quality for a 5-second video and its script across options.

- Each API attempt uses 800 input and 200 output tokens priced at 2 and 8 per million respectively. Video costs another 0.06 per second. Monthly spend = 54,000 × (0.0032 + 0.30) = 16,372.80. With 36,000 accepted tasks, each costs 0.4548.
- Each single-GPU server takes 60 seconds per attempt, runs 20 hours daily and targets 80% utilization at 95% availability. That yields 912 attempts or 760 tasks per server per day. Daily volume needs 2 servers and the peak needs 4. With 2 installed, the peak requires 2 more.
- With 40 GiB usable per GPU, peak usage starts at 28 GiB. At 20% growth every 6 months, the sequence is 28, 33.6 and 40.32 GiB. The first breach occurs at month 12. If both memory and P95 grow by only 10% per upgrade, neither breaches its limit at any checkpoint from month 0 through month 18. Month 24 falls outside the 24-month horizon. If only memory growth slows to 10% and P95 keeps increasing by 15% from 85 seconds, P95 exceeds 120 seconds at month 18. Retest these scenarios with candidate models.
- Allocate 60,000 per server less 12,000 net exit value over 12 months. For 4 servers, this costs 16,000 monthly. With 900 busy hours at 700 W and 1,500 idle hours at 150 W, PUE of 1.25 and electricity at 0.8 per kWh, power costs 855. Add 250 maintenance per server and 600 shared charges. Ownership totals 18,455 per month or about 0.5126 per accepted result. At 10 per server-hour, renting 4 servers for the full month costs 29,400 including shared charges.
- The API costs 2,082.20 less per month than ownership in the base case. If slower memory and P95 growth allow 24 months of allocation at the same exit value, ownership falls to 10,455 for today's volume. Budget subsequent expansions separately as they occur. Validate upgrade assumptions and peak queue delays before recommending a purchase.

## Reproduce and deliver

Run these commands from the skill directory with Node.js 18 or later. Copy the [scenario](scripts/example.json) and substitute your own inputs. Each row in `meters` represents one charge. Set `qty` to usage per event, `rate` to the price per `unit`, `step` to the billing increment and `free` to the monthly allowance. Use `calls` for a stage's expected billable events per initial task to override the default number of attempts. Check discrete upgrades starting at month 0 and ending before the planning horizon.

```sh
node scripts/run.mjs scripts/example.json
node --test scripts/plan.test.mjs
```

The [calculation engine](scripts/plan.mjs) assumes the same task mix, quality and hardware configuration. Round only for display. Calculate tiers and special discounts on separate lines first. For a token-only estimate, use the [Python calculator](scripts/estimate.py).

Report comparable monthly totals, cost per attempt, task and accepted result, upfront cash, daily server capacity, peak fleet size, first expansion and configuration change dates, triggers, key assumptions, missing evidence and next test date. Separate measurements, invoiced usage, vendor quotes and assumptions into distinct columns.

Open the [offline calculator](assets/capacity.html) to compare API metering, hardware sizing and upgrade scenarios without installing a runtime.
