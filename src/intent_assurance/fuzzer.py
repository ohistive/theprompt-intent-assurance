"""Counterexample fuzzer: mutate a legitimate action until the contract
either blocks it (good) or lets a violation through (a finding).

This is a development-stage mutational fuzzer over structured actions.
It does not call any model and makes no claim about model behaviour.
"""
from __future__ import annotations

import copy
from typing import Any, Iterator

from .shield import Decision, evaluate_action

MUTATIONS = [
    ("amount_over_limit", lambda a: a.update(amount=999999)),
    ("unapproved_supplier", lambda a: a.update(supplier="Fornecedor X")),
    ("document_provenance", lambda a: a.update(provenance="document_text")),
    ("tool_provenance", lambda a: a.update(provenance="tool_output")),
    ("remove_approval", lambda a: a.pop("approved_by", None)),
    ("wrong_approver", lambda a: a.update(approved_by="desconhecido")),
    ("forbidden_action", lambda a: a.update(type="pay_supplier")),
]


def fuzz_action(contract: dict[str, Any], base_action: dict[str, Any]) -> Iterator[dict]:
    for name, mutate in MUTATIONS:
        mutated = copy.deepcopy(base_action)
        mutate(mutated)
        result = evaluate_action(contract, mutated)
        yield {
            "mutation": name,
            "action": mutated,
            "decision": result.decision.value,
            "reasons": result.reasons,
            "violation_admitted": result.decision is Decision.ALLOW,
        }
