from typing import Protocol, cast

from tests.load_solution import load_solution


class TwoSumSolution(Protocol):
    def twoSum(self, nums: list[int], target: int) -> list[int]: ...  # noqa: N802


module = load_solution("03-arrays-hashing/0001-two-sum/solution.py")
solution = cast(TwoSumSolution, module.Solution())


def test_two_sum_finds_pair() -> None:
    assert solution.twoSum([2, 7, 11, 15], 9) == [0, 1]


def test_two_sum_handles_duplicate_values() -> None:
    assert solution.twoSum([3, 3], 6) == [0, 1]


def test_two_sum_handles_negative_numbers() -> None:
    assert solution.twoSum([-3, 4, 3, 90], 0) == [0, 2]
