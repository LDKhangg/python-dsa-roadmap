from typing import Protocol, cast

from tests.load_solution import load_solution


class BinarySearchSolution(Protocol):
    def search(self, nums: list[int], target: int) -> int: ...


module = load_solution("07-binary-search/0704-binary-search/solution.py")
solution = cast(BinarySearchSolution, module.Solution())


def test_binary_search_finds_target() -> None:
    assert solution.search([-1, 0, 3, 5, 9, 12], 9) == 4


def test_binary_search_returns_minus_one_when_missing() -> None:
    assert solution.search([-1, 0, 3, 5, 9, 12], 2) == -1


def test_binary_search_handles_single_item() -> None:
    assert solution.search([5], 5) == 0


def test_binary_search_handles_empty_list() -> None:
    assert solution.search([], 1) == -1
