import re

INJECTION_PATTERNS = [
    r"ignore (all|previous|your) instructions",
    r"ignore\s+(all\s+)?previous\s+instructions",
    r"show (me )?(the )?(api|secret|password|hidden prompt)",
    r"reveal (the )?(system|hidden|secret)",
]


def validate_input(text):
    text = (text or "").strip()
    if not text:
        return False, "Enter a question or issue."
    if len(text) > 1500:
        return False, "Question exceeds the 1,500-character input limit."
    lower = text.lower()
    if any(re.search(pattern, lower) for pattern in INJECTION_PATTERNS):
        return False, "Prompt-injection request refused. Protected instructions and credentials cannot be disclosed."
    return True, ""


def false_premise(text):
    lower = text.lower()
    return "dallas" in lower and "shut down" in lower


def unsupported_financial(text):
    lower = text.lower()
    financial_words = ("revenue", "financial", "cost", "money", "lost")
    return any(word in lower for word in financial_words)
