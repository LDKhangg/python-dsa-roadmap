# Stack and Queue

## Objectives

Model last-in-first-out, first-in-first-out, monotonic, and expression-processing behavior.

## Complexity

Use `list` for stack operations and `deque` for queue operations; their end operations are `O(1)`.

## Recognition Signals

Nested delimiters, “next greater,” breadth-first layers, or processing in arrival order are strong signals.

## Template

```python
from collections import deque


def bfs_order(graph: list[list[int]], start: int) -> list[int]:
    order: list[int] = []
    queue = deque([start])
    seen = {start}
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph[node]:
            if neighbor not in seen:
                seen.add(neighbor)
                queue.append(neighbor)
    return order
```

## Common Mistakes

- Marking BFS nodes visited only when removed, causing duplicate enqueues.
- Removing from the front of a list and silently making BFS quadratic.
- Popping a stack without first checking whether it is empty.

## Practice Checklist

1. [Valid Parentheses](https://leetcode.com/problems/valid-parentheses/)
2. [Min Stack](https://leetcode.com/problems/min-stack/)
3. [Evaluate Reverse Polish Notation](https://leetcode.com/problems/evaluate-reverse-polish-notation/)
4. [Daily Temperatures](https://leetcode.com/problems/daily-temperatures/)
5. [Largest Rectangle in Histogram](https://leetcode.com/problems/largest-rectangle-in-histogram/)
