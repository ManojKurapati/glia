class ConfidenceGuardrail:
    """Evaluates agent responses for low confidence scores."""
    
    def __init__(self, threshold: float = 0.85):
        self.threshold = threshold

    def evaluate(self, analysis_result: dict, context_length: int = 0) -> bool:
        """
        Determines if the result should be escalated for human review based on confidence.
        If confidence is missing, assumes it failed and escalates.
        """
        score = analysis_result.get("Confidence_Score", 0.0)
        
        try:
            # Handle string conversions if necessary
            score_float = float(score)
        except (ValueError, TypeError):
            # If we can't parse it, escalate it
            return True 
            
        # Returning True means it REQUIRES escalation
        if score_float < self.threshold:
            return True
            
        # Secondary heuristic: High complexity (large context) with borderline score
        if context_length > 10000 and score_float < (self.threshold + 0.05):
            return True
            
        return False
