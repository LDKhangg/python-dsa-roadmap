# Binary Search

## Objectives

Exploit sorted or monotonic structure to discard half of the search space per step.

## Complexity

Searching an array is `O(log n)` time and `O(1)` auxiliary space. A binary search on an answer range depends on the predicate cost.

## Recognition Signals

The input is sorted, or a yes/no predicate changes monotonically at a boundary.

## Template

```python
def lower_bound(values: list[int], target: int) -> int:
    left, right = 0, len(values)
    while left < right:
        middle = left + (right - left) // 2
        if values[middle] < target:
            left = middle + 1
        else:
            right = middle
    return left
```

## Common Mistakes

- Mixing inclusive `[left, right]` and half-open `[left, right)` intervals.
- Failing to prove that the loop makes progress.
- Returning a boundary without checking whether it is in range.

## Practice Checklist

1. [Binary Search](0704-binary-search/README.md)
2. [Search a 2D Matrix](https://leetcode.com/problems/search-a-2d-matrix/)
3. [Koko Eating Bananas](https://leetcode.com/problems/koko-eating-bananas/)
4. [Find Minimum in Rotated Sorted Array](https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/)
5. [Median of Two Sorted Arrays](https://leetcode.com/problems/median-of-two-sorted-arrays/)
