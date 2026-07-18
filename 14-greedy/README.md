# Greedy Algorithms

## Objectives

Make a locally optimal choice only when an invariant or exchange argument proves it can lead to a global optimum.

## Complexity

Many greedy solutions sort once for `O(n log n)` time and scan in `O(n)`; auxiliary state is often `O(1)` after sorting.

## Recognition Signals

Intervals, deadlines, resource allocation, or a choice that dominates alternatives after a suitable ordering.

## Template

```python
def erase_overlaps(intervals: list[list[int]]) -> int:
    intervals.sort(key=lambda interval: interval[1])
    kept_end = float("-inf")
    kept = 0
    for start, end in intervals:
        if start >= kept_end:
            kept += 1
            kept_end = end
    return len(intervals) - kept
```

## Common Mistakes

- Choosing the earliest start when earliest finish is the useful invariant.
- Calling a heuristic greedy without a proof or counterexample search.
- Sorting by the wrong endpoint or using unstable tie assumptions.

## Practice Checklist

1. [Maximum Subarray](https://leetcode.com/problems/maximum-subarray/)
2. [Jump Game](https://leetcode.com/problems/jump-game/)
3. [Gas Station](https://leetcode.com/problems/gas-station/)
4. [Non-overlapping Intervals](https://leetcode.com/problems/non-overlapping-intervals/)
5. [Partition Labels](https://leetcode.com/problems/partition-labels/)
