# Graphs

## Objectives

Represent relationships and choose DFS, BFS, topological sort, or union-find for connectivity.

## Complexity

Adjacency-list traversal is `O(V + E)` time and `O(V)` auxiliary space. Union-find is nearly constant amortized per operation with path compression and union by rank.

## Recognition Signals

Nodes and edges, reachability, components, prerequisites, or shortest unweighted paths.

## Template

```python
from collections import deque


def distances(graph: list[list[int]], start: int) -> list[int]:
    result = [-1] * len(graph)
    result[start] = 0
    queue = deque([start])
    while queue:
        node = queue.popleft()
        for neighbor in graph[node]:
            if result[neighbor] == -1:
                result[neighbor] = result[node] + 1
                queue.append(neighbor)
    return result
```

## Common Mistakes

- Forgetting reverse edges for an undirected graph.
- Marking visited too late and enqueuing duplicates.
- Applying topological sorting to a cyclic graph without checking the result size.

## Practice Checklist

1. [Number of Islands](https://leetcode.com/problems/number-of-islands/)
2. [Clone Graph](https://leetcode.com/problems/clone-graph/)
3. [Course Schedule](https://leetcode.com/problems/course-schedule/)
4. [Rotting Oranges](https://leetcode.com/problems/rotting-oranges/)
5. [Word Ladder](https://leetcode.com/problems/word-ladder/)
