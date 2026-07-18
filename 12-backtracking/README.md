# Backtracking

## Objectives

Enumerate choices with a disciplined choose, explore, and unchoose cycle.

## Complexity

Runtime is commonly exponential in the decision depth. The path and recursion stack use `O(n)` auxiliary space, excluding output.

## Recognition Signals

The prompt asks for all combinations, permutations, partitions, or valid arrangements.

## Template

```python
def subsets(values: list[int]) -> list[list[int]]:
    result: list[list[int]] = []
    path: list[int] = []

    def visit(index: int) -> None:
        if index == len(values):
            result.append(path.copy())
            return
        visit(index + 1)
        path.append(values[index])
        visit(index + 1)
        path.pop()

    visit(0)
    return result
```

## Common Mistakes

- Appending the mutable path itself instead of a copy.
- Forgetting to undo a choice on every return path.
- Pruning without proving that discarded branches cannot produce answers.

## Practice Checklist

1. [Subsets](https://leetcode.com/problems/subsets/)
2. [Combination Sum](https://leetcode.com/problems/combination-sum/)
3. [Permutations](https://leetcode.com/problems/permutations/)
4. [Palindrome Partitioning](https://leetcode.com/problems/palindrome-partitioning/)
5. [N-Queens](https://leetcode.com/problems/n-queens/)
