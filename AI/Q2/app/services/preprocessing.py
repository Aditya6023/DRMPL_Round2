import re


def preprocess_text(text: str) -> str:
    text = text.strip()
    text = re.sub(r"\s+", " ", text)
    return text


def validate_input(message: str) -> bool:

    if len(message) < 10:
        return False

    spam_patterns = ["asdf", "$$$$", "test"]

    for pattern in spam_patterns:
        if pattern in message.lower():
            return False

    return True