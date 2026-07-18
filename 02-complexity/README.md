# Time and Space Complexity

Complexity describes how resource use grows with input size. Drop constants and
lower-order terms, but state what each variable means.

## Growth Rates

| Complexity | Typical example | Scaling intuition |
| --- | --- | --- |
| `O(1)` | Dictionary lookup | Independent of input size |
| `O(log n)` | Binary search | One extra step doubles capacity |
| `O(n)` | Single pass | Work grows proportionally |
| `O(n log n)` | Comparison sort | Efficient general sorting |
| `O(n^2)` | Compare every pair | Doubling input quadruples work |
| `O(2^n)` | Include/exclude subsets | One binary choice per item |
| `O(n!)` | Enumerate permutations | Every ordering is explored |

## Python Collection Costs

| Operation | Average time | Notes |
| --- | --- | --- |
| `list[index]` | `O(1)` | Direct indexing |
| `list.append(value)` | Amortized `O(1)` | Occasional resize costs `O(n)` |
| `list.pop()` | `O(1)` | Removes the last item |
| `list.pop(0)` / insert front | `O(n)` | Remaining items shift |
| `value in list` | `O(n)` | Linear scan |
| `value in set` | Average `O(1)` | Hash table; worst case `O(n)` |
| `mapping[key]` | Average `O(1)` | Hash table; worst case `O(n)` |
| `deque.append/popleft` | `O(1)` | Queue operations at either end |
| `heapq.heappush/heappop` | `O(log n)` | Heap root lookup is `O(1)` |
| `sorted(values)` | `O(n log n)` | Also allocates `O(n)` output |

## Amortized Analysis

A list does not resize on every append. Most appends are `O(1)`; a resize copies all
current elements in `O(n)`. Across many appends, the total work is linear, making
each append **amortized `O(1)`**.

## Graphs

Use `V` for vertices and `E` for edges. DFS or BFS with an adjacency list visits
each vertex and edge at most a constant number of times: `O(V + E)` time and `O(V)`
auxiliary space. A dense adjacency matrix requires `O(V^2)` space.

## Recursion

Include call-stack space. A recursive traversal of a balanced tree has depth
`O(log n)`; a skewed tree can reach `O(n)`. Backtracking may hold an `O(n)` path even
when its runtime is exponential. Distinguish output space from auxiliary space.

## Analysis Checklist

1. Define each input variable (`n`, `m`, `V`, `E`).
2. Count loop iterations and multiply nested dependent work.
3. Add sequential stages, then keep the dominant term.
4. Include costs hidden in slicing, sorting, hashing, and string concatenation.
5. For recursion, count calls and work per call.
6. Count temporary collections and worst-case recursion depth.
7. State whether output storage is included or excluded.
8. Mention average-case hash-table assumptions when they matter.
