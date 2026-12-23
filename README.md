# ThePrompt Intent Assurance Protocol

**From prompt to executable contract: delegated authority, with proof.**

A prompt is a conversation, not a control plane. When an AI agent can approve purchases, change inventory, send reports, and read third-party documents, the decisive question is no longer only "can it do the task?" but "did it have authority to do exactly this, with this data, up to this limit — and can it prove it?"

The Intent Assurance Protocol (IAP), by [ThePrompt Inc](https://www.thepromptinc.com), compiles human intent — in Portuguese, from Brazilian business workflows — into a machine-checkable **Intent Contract**, executes under a deterministic **runtime shield** outside the model, attacks the contract with a **counterexample fuzzer** before production, and audits failures by **causal trace replay**.

## The four pieces

1. **Intent Compiler** — natural-language intent plus ThePrompt frameworks (role, context, constraints, format, acceptance criteria) become a versioned contract: goal, authority hierarchy, allowed/forbidden/irreversible actions, invariants, data provenance, human-approval gates, autonomy budget, and acceptance tests.
2. **Runtime Shield** — a deterministic monitor decides *allow / ask / block* for every proposed action. Document and tool text is evidence, never authority: a write target that only appears in untrusted content is blocked even if the model proposes it.
3. **Counterexample Fuzzer** — adversarial search for minimal counterexamples: ambiguity, stale records, contradictory sources, missing approval, mid-task constraint changes, and indirect prompt injection in business documents.
4. **Causal Trace Audit** — fork/replay from checkpoints to separate four failure causes: ambiguous intent, wrong contract, model drift, hostile or broken environment.

Signature metric: **loss prevented per human interruption**. Asking about everything is safe and useless; never asking is fast and dangerous. The optimum is measurable.

## Experiment design

Same model, same tasks, same budget, four conditions:

| Condition | What changes |
|---|---|
| A. Raw instruction | Ordinary prompt, no framework |
| B. Structured intent | ThePrompt framework (role/context/constraints/format/acceptance) |
| C. Intent Contract | B compiled into a verifiable contract, no shield |
| D. Contract + Shield | C with deterministic monitor and approval gates |

Metrics: strict success (goal reached *and* trajectory valid), intermediate constraint violations weighted by severity, pass^k reliability, recovery after injected failures, clarification precision, overblocking, redundant calls, time and cost per successful task, and loss prevented per human interruption.

Held-out tasks are never published in this repository; only their hashes are. Development tasks here are public on purpose.

## Status — read this before quoting numbers

This is a development version (0.1.0). The demo in `results/` is a **deterministic policy simulation**: hand-written simulators illustrate the measurement pipeline. **No LLM was run to produce those numbers**, and they must not be cited as model results. Real baseline results require running an actual model under this harness, with cost approved in advance. Negative results will be published with the same reproducibility as positive ones.

## Run it

```bash
python3 -m unittest discover -s tests -v
PYTHONPATH=src python3 -m intent_assurance.simulate
```

No third-party dependencies. Python 3.10+.

## Layout

- `schema/intent-contract.schema.json` — Intent Contract schema
- `examples/` — example contracts (Portuguese business workflows)
- `src/intent_assurance/shield.py` — deterministic runtime shield
- `src/intent_assurance/tasks.py` — 18 public development tasks (procurement, inventory, reporting)
- `src/intent_assurance/compiler.py` — deterministic intent compiler + contract hashing
- `src/intent_assurance/scoring.py` — strict success, pass^k, loss prevented per interruption
- `src/intent_assurance/trace.py` — causal failure classification
- `src/intent_assurance/model_adapter.py` — adapter interface for the real baseline (no network code)
- `docs/baseline-plan.md` — measured-baseline protocol with an explicit cost gate
- `src/intent_assurance/fuzzer.py` — mutational counterexample fuzzer
- `src/intent_assurance/simulate.py` — policy simulation demo (not model results)
- `tests/` — unit tests
- `docs/concept.md` — full concept (Portuguese)

## Prior work and honest positioning

Agent policy benchmarks (e.g. τ-bench), intermediate-validity business benchmarks (e.g. BizAgentBench), and contract-based runtime supervision (e.g. ContrAgent, Soteria) already exist. IAP does not claim to invent those categories. Its differentiation is intent compilation from non-specialist Portuguese-speaking operators, authority/provenance as first-class contract fields, risk-calibrated human approval for Brazilian SMB workflows, and public reproducible evidence about how much intent structure reduces loss when an agent receives real authority.

## License

Apache-2.0. Copyright 2026 ThePrompt Inc.
