# 0704. Binary Search

- **Difficulty:** Easy
- **Source:** [LeetCode 704](https://leetcode.com/problems/binary-search/)

## Restatement

Given a sorted array of distinct integers, return the index of `target`, or `-1` if
it is absent.

## Examples

```text
[-1, 0, 3, 5, 9, 12], target = 9 -> 4
[-1, 0, 3, 5, 9, 12], target = 2 -> -1
[5], target = 5 -> 0
```

## Approach

Maintain an inclusive candidate interval `[left, right]`. Compare the middle value
with the target. If it is too small, discard the left half including the middle; if
it is too large, discard the right half. Continue while the interval is non-empty.

## Correctness

The candidate interval initially contains every possible target index. At each step,
sorted order proves that one discarded half cannot contain the target, so the target
remains in the interval whenever it exists. Returning the middle on equality returns
its index. If the interval becomes empty, every index was ruled out and `-1` is correct.

## Complexity

`O(log n)` time and `O(1)` space over a sorted array.

## Edge Cases

- An empty array returns `-1`.
- A one-element array must handle both match and miss.
- Targets smaller than the first or larger than the last value are absent.
- Use `left <= right` for an inclusive interval.

## Lessons

- State the interval convention before writing pointer updates.
- Use `left + (right - left) // 2` for overflow-safe midpoint arithmetic.
- Binary search is about preserving a candidate invariant, not memorizing syntax.
