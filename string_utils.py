"""
String utility functions for testing CI/CD workflows.
"""


def reverse_string(text: str) -> str:
    """Reverse a string."""
    return text[::-1]


def is_palindrome(text: str) -> bool:
    """Check if a string is a palindrome."""
    cleaned = "".join(c.lower() for c in text if c.isalnum())
    return cleaned == cleaned[::-1]


def count_vowels(text: str) -> int:
    """Count the number of vowels in a string."""
    vowels = "aeiouAEIOU"
    return sum(1 for char in text if char in vowels)


def title_case(text: str) -> str:
    """Convert string to title case."""
    return " ".join(word.capitalize() for word in text.split())


def truncate(text: str, max_length: int, suffix: str = "...") -> str:
    """Truncate string to max length with optional suffix."""
    if len(text) <= max_length:
        return text
    return text[: max_length - len(suffix)] + suffix
