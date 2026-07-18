# Two Pointers

## Objectives

Use coordinated indices to eliminate redundant scans in strings and arrays.

## Complexity

When each pointer moves only forward, the usual cost is `O(n)` time and `O(1)` auxiliary space.

## Recognition Signals

Look for sorted input, opposite-end comparisons, in-place edits, or a fast/slow relationship.

## Template

```python
def has_pair_sum(values: list[int], target: int) -> bool:
    left, right = 0, len(values) - 1
    while left < right:
        total = values[left] + values[right]
        if total == target:
            return True
        if total < target:
            left += 1
        else:
            right -= 1
    return False
```

## Common Mistakes

- Moving the wrong pointer because the sorted invariant was not stated.
- Skipping duplicates without checking whether duplicates are meaningful.
- Forgetting that fast/slow pointers can meet on an empty input.

## Practice Checklist

1. [Valid Palindrome](0125-valid-palindrome/README.md)
2. [Two Sum II](https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/)
3. [3Sum](https://leetcode.com/problems/3sum/)
4. [Container With Most Water](https://leetcode.com/problems/container-with-most-water/)
5. [Linked List Cycle](https://leetcode.com/problems/linked-list-cycle/)
