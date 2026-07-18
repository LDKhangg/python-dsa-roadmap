class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:  # noqa: N802
        seen: dict[int, int] = {}
        for index, number in enumerate(nums):
            complement = target - number
            if complement in seen:
                return [seen[complement], index]
            seen[number] = index
        return []
