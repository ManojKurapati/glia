import unittest
from src.guardrails.confidence_thresholds import ConfidenceGuardrail
from src.guardrails.risk_detection import RiskDetector
from src.guardrails.policy_enforcer import PolicyEnforcer

class TestGuardrails(unittest.TestCase):
    
    def setUp(self):
        self.confidence_guardrail = ConfidenceGuardrail(threshold=0.85)
        self.risk_detector = RiskDetector()

    def test_confidence_threshold_pass(self):
        result = {"Confidence_Score": 0.90}
        self.assertFalse(self.confidence_guardrail.evaluate(result))

    def test_confidence_threshold_fail(self):
        result = {"Confidence_Score": 0.80}
        self.assertTrue(self.confidence_guardrail.evaluate(result))
        
    def test_confidence_threshold_missing(self):
        result = {}
        self.assertTrue(self.confidence_guardrail.evaluate(result))

    def test_risk_detection_unlimited_liability(self):
        clause = "The supplier shall have unlimited liability for any damages."
        escalate, reason = self.risk_detector.assess_risk(clause)
        self.assertTrue(escalate)
        self.assertIn("unlimited\\s+liability", reason.lower())

    def test_risk_detection_non_compete_california(self):
        clause = "The employee agrees to a non-solicitation agreement."
        escalate, reason = self.risk_detector.assess_risk(clause, jurisdiction="California")
        self.assertTrue(escalate)
        self.assertIn("non-solicit", reason.lower())

    def test_risk_detection_low_risk(self):
        clause = "The governing law shall be the laws of New York."
        escalate, reason = self.risk_detector.assess_risk(clause)
        self.assertFalse(escalate)
        self.assertEqual(reason, "Low Risk")
        
    def test_policy_enforcer_agent_terminal_action(self):
        action_allowed = PolicyEnforcer.can_execute_action("WRITE_ERP", "autonomous_agent", {})
        self.assertFalse(action_allowed)
        
    def test_policy_enforcer_human_terminal_action(self):
        action_allowed = PolicyEnforcer.can_execute_action("WRITE_ERP", "legal_counsel", {})
        self.assertTrue(action_allowed)
        
    def test_policy_enforcer_agent_non_terminal_action(self):
        action_allowed = PolicyEnforcer.can_execute_action("DRAFT_DOCUMENT", "autonomous_agent", {})
        self.assertTrue(action_allowed)

if __name__ == '__main__':
    unittest.main()
