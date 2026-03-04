import re

class RiskDetector:
    """Pattern matching for high-risk clauses requiring automatic human escalation."""
    
    def __init__(self):
        # Local compile of critical risk regex signatures
        self.risk_patterns = [
            re.compile(r"unlimited\s+liability", re.IGNORECASE),
            re.compile(r"uncapped\s+liability", re.IGNORECASE),
            re.compile(r"non-compete", re.IGNORECASE),
            re.compile(r"exclusivity\s+for\s+[0-9]+\s+(years?|months?)", re.IGNORECASE)
        ]
        
    def assess_risk(self, clause_text: str, jurisdiction: str = "Unknown") -> tuple[bool, str]:
        """
        Checks text for high risk terms.
        Returns (RequiresEscalation, Reason)
        """
        for pattern in self.risk_patterns:
            if pattern.search(clause_text):
                # We escalate based on pattern detection
                return True, f"Found high-risk term matching pattern: {pattern.pattern}"
                
        # Contextual check based on region
        if "California" in jurisdiction and re.search(r"non-solicitation", clause_text, re.IGNORECASE):
            return True, "Non-solicit found in restricted jurisdiction (CA)."
            
        return False, "Low Risk"
