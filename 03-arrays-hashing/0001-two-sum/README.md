# 0001. Two Sum

- **Difficulty:** Easy
- **Source:** [LeetCode 1](https://leetcode.com/problems/two-sum/)

## Restatement

Given an array of integers and a target, return the indices of two distinct values
whose sum is the target. Exactly one answer exists.

## Examples

```text
nums = [2, 7, 11, 15], target = 9 -> [0, 1]
nums = [3, 3], target = 6 -> [0, 1]
```

## Approach

Scan left to right. For the current number `x`, the needed partner is `target - x`.
If that partner is already in a dictionary, return its stored index and the current
index. Otherwise store `x` with its index. Checking before storing prevents using the
same element twice and naturally handles duplicates.

## Correctness

Before processing an index, the dictionary contains every earlier number and its
index. If the complement is present, those two values sum to the target and use
distinct indices. If it is absent, no earlier value pairs with the current number,
so storing the current value preserves the invariant for the next index. Since an
answer is guaranteed, the returned pair is valid.

## Complexity

`O(n)` time and `O(n)` space using a complement-to-index hash map.

## Edge Cases

- The matching pair can occur at the first two positions.
- Duplicate values must use two different indices.
- Negative values and a zero target work without special cases.
- The method returns `[]` if the guarantee is relaxed and no pair exists.

## Lessons

- Convert a pair search into a one-pass complement lookup.
- Store indices, not only values, when the output asks for positions.
- Check before insertion to protect the distinct-index constraint.
