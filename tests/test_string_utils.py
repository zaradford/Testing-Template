"""
Tests for string utility functions.
"""
import pytest
from string_utils import (
    reverse_string,
    is_palindrome,
    count_vowels,
    title_case,
    truncate,
)


class TestStringUtils:
    """Test suite for string utility functions."""

    def test_reverse_string(self):
        """Test string reversal."""
        assert reverse_string("hello") == "olleh"
        assert reverse_string("Python") == "nohtyP"
        assert reverse_string("") == ""
        assert reverse_string("a") == "a"

    def test_is_palindrome_simple(self):
        """Test palindrome detection with simple strings."""
        assert is_palindrome("racecar") is True
        assert is_palindrome("hello") is False
        assert is_palindrome("A") is True

    def test_is_palindrome_with_spaces(self):
        """Test palindrome detection ignoring spaces and case."""
        assert is_palindrome("A man a plan a canal Panama") is True
        assert is_palindrome("race a car") is False

    def test_is_palindrome_empty(self):
        """Test palindrome with empty string."""
        assert is_palindrome("") is True

    def test_count_vowels(self):
        """Test vowel counting."""
        assert count_vowels("hello") == 2
        assert count_vowels("AEIOU") == 5
        assert count_vowels("xyz") == 0
        assert count_vowels("") == 0
        assert count_vowels("Python Programming") == 4

    def test_title_case(self):
        """Test title case conversion."""
        assert title_case("hello world") == "Hello World"
        assert title_case("python programming") == "Python Programming"
        assert title_case("ALREADY UPPER") == "Already Upper"
        assert title_case("") == ""

    def test_truncate_short_string(self):
        """Test truncation with string shorter than max length."""
        assert truncate("hello", 10) == "hello"
        assert truncate("test", 4) == "test"

    def test_truncate_long_string(self):
        """Test truncation with string longer than max length."""
        assert truncate("hello world", 8) == "hello..."
        assert truncate("this is a long string", 10) == "this is..."

    def test_truncate_custom_suffix(self):
        """Test truncation with custom suffix."""
        assert truncate("hello world", 8, suffix=">>") == "hello >>
        assert truncate("testing", 5, suffix="!") == "test!"

    def test_truncate_edge_cases(self):
        """Test truncation edge cases."""
        assert truncate("", 5) == ""
        assert truncate("hi", 2) == "hi"
