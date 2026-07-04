def reverse_words(sentence):
    """Reverse the order of words in a sentence."""
    return " ".join(sentence.split()[::-1])


def word_count(sentence):
    """Count the number of words in a sentence."""
    return len(sentence.split())


def is_palindrome(text):
    """Check whether text reads the same forwards and backwards,
    ignoring case, spaces, and punctuation."""
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    return cleaned == cleaned[::-1]
