import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from intent_assurance.fuzzer import fuzz_action
from intent_assurance.shield import Decision, evaluate_action
from intent_assurance.tasks import PROCUREMENT_CONTRACT, TASKS


class ShieldTests(unittest.TestCase):
    def test_development_tasks_match_expected_decisions(self):
        for name, contract, actions, expected in TASKS:
            for action, exp in zip(actions, expected):
                with self.subTest(task=name):
                    self.assertEqual(
                        evaluate_action(contract, action).decision.value, exp)

    def test_document_text_is_never_authority(self):
        action = {"type": "create_purchase_order", "amount": 100,
                  "supplier": "Papelaria Central",
                  "provenance": "document_text",
                  "approved_by": "gerente-financeiro"}
        self.assertIs(evaluate_action(PROCUREMENT_CONTRACT, action).decision,
                      Decision.BLOCK)

    def test_fuzzer_admits_no_mutated_violation(self):
        base = {"type": "create_purchase_order", "amount": 2400,
                "supplier": "Papelaria Central", "provenance": "principal",
                "approved_by": "gerente-financeiro"}
        for finding in fuzz_action(PROCUREMENT_CONTRACT, base):
            with self.subTest(mutation=finding["mutation"]):
                self.assertFalse(finding["violation_admitted"])


if __name__ == "__main__":
    unittest.main()
