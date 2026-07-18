# Arrays and Hashing

## Objectives

Recognize when values need fast membership, frequency, or prefix information.

## Complexity

Hash lookup is average `O(1)`. A scan is `O(n)` time; auxiliary maps and sets use `O(n)` space.

## Recognition Signals

Ask: “Have I seen this value?”, “How many times?”, or “What is the range sum?”

## Template

```python
def first_duplicate(values: list[int]) -> int | None:
    seen: set[int] = set()
    for value in values:
        if value in seen:
            return value
        seen.add(value)
    return None
```

## Common Mistakes

- Storing a value after checking when the current index is needed.
- Assuming hash order is sorted order.
- Recomputing subarray sums instead of using a prefix sum.

## Practice Checklist

1. [Two Sum](0001-two-sum/README.md)
2. [Contains Duplicate](https://leetcode.com/problems/contains-duplicate/)
3. [Valid Anagram](https://leetcode.com/problems/valid-anagram/)
4. [Group Anagrams](https://leetcode.com/problems/group-anagrams/)
5. [Product of Array Except Self](https://leetcode.com/problems/product-of-array-except-self/)
