# Sliding Window

## Objectives

Maintain an interval while expanding and shrinking it according to a constraint.

## Complexity

With monotonic left and right boundaries, each element enters and leaves once: `O(n)` time.

## Recognition Signals

The problem asks for a longest, shortest, or countable contiguous substring/subarray.

## Template

```python
def longest_at_most(values: list[int], limit: int) -> int:
    left = 0
    total = 0
    best = 0
    for right, value in enumerate(values):
        total += value
        while total > limit:
            total -= values[left]
            left += 1
        best = max(best, right - left + 1)
    return best
```

## Common Mistakes

- Shrinking only once instead of until the invariant is restored.
- Updating the answer before restoring validity.
- Using this sum-based template when negative values break monotonicity.

## Practice Checklist

1. [Best Time to Buy and Sell Stock](https://leetcode.com/problems/best-time-to-buy-and-sell-stock/)
2. [Longest Substring Without Repeating Characters](https://leetcode.com/problems/longest-substring-without-repeating-characters/)
3. [Longest Repeating Character Replacement](https://leetcode.com/problems/longest-repeating-character-replacement/)
4. [Permutation in String](https://leetcode.com/problems/permutation-in-string/)
5. [Minimum Window Substring](https://leetcode.com/problems/minimum-window-substring/)
