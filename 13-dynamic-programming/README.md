# Dynamic Programming

## Objectives

Turn overlapping subproblems into explicit state, transition, base case, and evaluation order.

## Complexity

Time is usually the number of states times transition cost; space is the number of retained states. Rolling arrays can reduce space.

## Recognition Signals

Choices repeat the same suffix/prefix state, and the question asks for an optimum, count, or feasibility result.

## Template

```python
def climbing_stairs(steps: int) -> int:
    if steps <= 1:
        return 1
    previous, current = 1, 1
    for _ in range(2, steps + 1):
        previous, current = current, previous + current
    return current
```

## Common Mistakes

- Defining a state that omits information needed by future choices.
- Using the wrong iteration direction for 0/1 versus unbounded choices.
- Confusing an empty input base case with an impossible state.

## Practice Checklist

1. [Climbing Stairs](https://leetcode.com/problems/climbing-stairs/)
2. [House Robber](https://leetcode.com/problems/house-robber/)
3. [Coin Change](https://leetcode.com/problems/coin-change/)
4. [Longest Increasing Subsequence](https://leetcode.com/problems/longest-increasing-subsequence/)
5. [Edit Distance](https://leetcode.com/problems/edit-distance/)
