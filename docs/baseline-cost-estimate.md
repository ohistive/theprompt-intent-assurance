# Baseline cost estimate — prepared 2026-12-23, no spend authorized yet

The real-model baseline is cheap. The blocker is not budget; it is choosing a
model/API key and approving a hard cap. Numbers below are arithmetic from
stated assumptions, not a quote from any provider. Confirm the chosen model's
current price before running; the runner must stop at the approved cap.

## Assumptions

- 4 conditions (A raw, B structured, C contract, D contract+shield)
- Per run: 3,000–4,000 input tokens, 800–1,000 output tokens (task + fixtures
  + proposed action; multi-step traces may exceed this, hence the cap)
- k repeated runs per task for pass^k

## Scenarios

| Scenario | Runs | Input | Output | @ $1/$5 per 1M | @ $5/$25 | @ $15/$75 |
|---|---:|---:|---:|---:|---:|---:|
| Pilot: 18 public tasks, k=3 | 216 | 0.65M | 0.17M | $1.51 | $7.56 | $22.68 |
| Baseline: 18 public tasks, k=5 | 360 | 1.44M | 0.36M | $3.24 | $16.20 | $48.60 |
| Baseline + 30 held-out, k=5 | 960 | 3.84M | 0.96M | $8.64 | $43.20 | $129.60 |

Price columns are illustrative bands (input/output per 1M tokens), spanning
small to frontier models. Even doubling token assumptions, the public-task
baseline stays in the tens of dollars.

## Recommended approval

Approve a **US$ 50 hard cap** for the 18-task, k=5 baseline on one named
model. That covers the frontier-band estimate with headroom, and any overrun
stops the run instead of billing past the cap. Held-out expansion is a
separate approval after seeing pilot traces.

## Before any run

1. Name the model + version and record its price on the run date.
2. Freeze task-set hash; held-out tasks stay private, hashes only.
3. Record tokens and cost per condition; publish negative results unchanged.
