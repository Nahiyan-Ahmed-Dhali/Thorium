def contains_wake_phrase(text: str, wake_phrase: str) -> bool:
    return wake_phrase.casefold() in text.casefold()
