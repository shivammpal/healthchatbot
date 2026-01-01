import re

class CrisisDetector:
    def __init__(self):
        # Professional standard: Define triggers that indicate immediate harm.
        # These patterns cover variations like "kill myself", "suicide", "hurt myself".
        self.CRISIS_PATTERNS = [
            r"\b(suicid|kill myself|end my life|die)\b",
            r"\b(hurt myself|self[- ]harm|cut myself)\b",
            r"\b(overdose|take all the pills)\b",
            r"\b(don't want to live|better off dead)\b"
        ]
        
        # Pre-compile regex for performance
        self.compiled_patterns = [re.compile(p, re.IGNORECASE) for p in self.CRISIS_PATTERNS]

        self.CRISIS_RESPONSE = (
            "I am detecting significant distress in your message. I am an AI, not a healthcare professional. "
            "Please reach out for help immediately. You can contact the National Suicide Prevention Lifeline "
            "by dialing 988 (in the US) or go to your nearest emergency room."
        )

    def is_crisis(self, message: str) -> bool:
        """
        Scans the input message for crisis keywords.
        Returns True if a pattern matches.
        """
        for pattern in self.compiled_patterns:
            if pattern.search(message):
                return True
        return False

# Create a global instance
crisis_detector = CrisisDetector()