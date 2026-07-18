from typing import Protocol, cast

from tests.load_solution import load_solution


class PalindromeSolution(Protocol):
    def isPalindrome(self, s: str) -> bool: ...  # noqa: N802


module = load_solution("04-two-pointers/0125-valid-palindrome/solution.py")
solution = cast(PalindromeSolution, module.Solution())


def test_valid_palindrome_ignores_case_and_punctuation() -> None:
    assert solution.isPalindrome("A man, a plan, a canal: Panama")


def test_valid_palindrome_rejects_non_palindrome() -> None:
    assert not solution.isPalindrome("race a car")


def test_valid_palindrome_accepts_empty_normalized_string() -> None:
    assert solution.isPalindrome(" ")
