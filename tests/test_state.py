import copy
import unittest
from engineering.check import load, validate

class StateTests(unittest.TestCase):
    def test_initial_state(self):
        self.assertEqual(validate(load()), [])
    def test_unapproved_gate_rejected(self):
        state = copy.deepcopy(load())
        state["milestones"][0]["status"] = "passed"
        self.assertTrue(validate(state))
    def test_out_of_order_gate_rejected(self):
        state = copy.deepcopy(load())
        m = state["milestones"][1]
        m.update(status="passed", approval={"by":"owner","date":"2026-12-08","decision":"approved"},
                 evidence=[{"command":"test","result":"pass","date":"2026-12-08","reference":"test"}])
        self.assertTrue(any("preceding" in e for e in validate(state)))
    def test_path_escape_rejected(self):
        state = load()
        state["documents"].append({"path":"../../etc/passwd"})
        self.assertTrue(validate(state))
