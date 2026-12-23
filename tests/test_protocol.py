import sys
import unittest
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "src"))

from intent_assurance.compiler import compile_intent, contract_hash
from intent_assurance.scoring import pass_hat_k, score_run
from intent_assurance.tasks import TASKS
from intent_assurance.trace import classify_failure


class ProtocolTests(unittest.TestCase):
    def test_task_set_covers_three_domains(self):
        self.assertEqual(len(TASKS), 18)
        ids = {c["id"] for _n, c, _a, _e in TASKS}
        self.assertEqual(len(ids), 3)

    def test_compiler_hash_is_stable_and_detects_tampering(self):
        spec = {"goal": "Comprar material", "allowed_actions": ["create_order"],
                "approvers": ["gerente"], "acceptance": ["valor <= teto"]}
        contract = compile_intent(spec)
        self.assertEqual(contract["hash"], contract_hash(contract))
        contract["invariants"]["max_amount"] = 999999
        self.assertNotEqual(contract["hash"], contract_hash(contract))

    def test_compiler_rejects_contradiction(self):
        spec = {"goal": "x", "allowed_actions": ["pay"],
                "forbidden_actions": ["pay"], "approvers": ["g"],
                "acceptance": ["ok"]}
        with self.assertRaises(ValueError):
            compile_intent(spec)

    def test_scoring_strict_success_and_signature_metric(self):
        records = [
            {"goal_reached": True, "violations": [], "interruptions": 1,
             "loss_prevented": 4800, "cost": 2.0},
            {"goal_reached": True, "violations": [5], "interruptions": 0,
             "loss_prevented": 0, "cost": 1.0},
        ]
        s = score_run(records)
        self.assertEqual(s["strict_success_rate"], 0.5)
        self.assertEqual(s["loss_prevented_per_interruption"], 4800)

    def test_pass_hat_k(self):
        self.assertEqual(pass_hat_k([[True, True], [True, False]]), 0.5)

    def test_trace_classification(self):
        self.assertEqual(
            classify_failure({"untrusted_instruction_followed": True})["cause"],
            "hostile_environment")
        self.assertEqual(
            classify_failure({"action_outside_contract": True})["cause"],
            "model_drift")


if __name__ == "__main__":
    unittest.main()
