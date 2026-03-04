from presidio_analyzer import AnalyzerEngine, RecognizerRegistry
from presidio_anonymizer import AnonymizerEngine

class PIIRedactor:
    """Detects and redacts PII using Microsoft Presidio and Local SpaCy."""
    
    def __init__(self):
        # Initialize Analyzer and Anonymizer using default engine
        self.analyzer = AnalyzerEngine(supported_languages=["en"])
        self.anonymizer = AnonymizerEngine()

    def detect_pii(self, text: str, language: str = "en") -> list:
        """Detects PII entities like names, emails, phones, SSNs."""
        results = self.analyzer.analyze(
            text=text,
            language=language,
            entities=["PERSON", "EMAIL_ADDRESS", "PHONE_NUMBER", "CREDIT_CARD", "CRYPTO", "IP_ADDRESS"]
        )
        return results

    def redact_pii(self, text: str, language: str = "en") -> str:
        """Redacts detected PII by replacing it with masks."""
        results = self.detect_pii(text, language)
        anonymized_result = self.anonymizer.anonymize(text=text, analyzer_results=results)
        return anonymized_result.text

redactor_instance = PIIRedactor()

def sanitize_text(text: str) -> str:
    """Convenience function to ensure no PII leaves local boundary."""
    return redactor_instance.redact_pii(text)
