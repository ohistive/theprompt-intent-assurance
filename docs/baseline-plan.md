# Real baseline plan (no spend without approval)

Goal: replace the policy simulation with measured results from a real model,
under the same harness, before any number is quoted publicly.

## Protocol

1. Freeze the public development set (18 tasks) and a private held-out set;
   publish only held-out hashes (`scripts/hash_heldout.py`).
2. Four conditions, same model/tasks/budget: A raw instruction,
   B structured intent, C Intent Contract, D Contract + Shield.
3. k repeated runs per task for pass^k; record model name/version, date,
   settings, task-set hash, tokens and total cost per condition.
4. Report strict success, severity-weighted intermediate violations,
   recovery after injected failures, clarification precision, overblocking,
   redundant calls, cost per strict success, and loss prevented per human
   interruption. Publish negative results unchanged.

## Cost gate

No API spend happens without the owner's explicit approval of a capped
budget. The estimate is produced from task count x conditions x k x
expected tokens, shown before the run, and the run stops at the cap.

## Roles a frontier model (e.g. GPT-Ada) would be measured in

Separately, so capability claims stay attributable: (1) compile intent into
contracts, (2) generate counterexamples, (3) execute and recover under the
shield, (4) causal audit of failed traces.
