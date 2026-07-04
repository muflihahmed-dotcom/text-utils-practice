from text_utils import reverse_words, word_count, is_palindrome


def test_reverse_words():
    assert reverse_words("hello world") == "world hello"


def test_word_count():
    assert word_count("the quick brown fox") == 4


def test_is_palindrome_simple():
    assert is_palindrome("racecar") is True


def test_is_palindrome_false():
    assert is_palindrome("hello") is False


def test_is_palindrome_ignores_case_spaces_and_punctuation():
    assert is_palindrome("A man, a plan, a canal: Panama") is True
