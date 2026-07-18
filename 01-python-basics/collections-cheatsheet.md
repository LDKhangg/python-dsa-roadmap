# Python Collections Cheat Sheet

All examples are executable with Python 3.12+.

## Counter

Count frequencies for anagrams, majority elements, and bucket grouping.

```python
from collections import Counter

counts = Counter("banana")
assert counts["a"] == 3
assert counts.most_common(1) == [("a", 3)]
```

## defaultdict

Build adjacency lists or group values without a separate key-existence branch.

```python
from collections import defaultdict

graph: defaultdict[int, list[int]] = defaultdict(list)
for source, destination in [(0, 1), (0, 2)]:
    graph[source].append(destination)
assert graph[0] == [1, 2]
```

## deque

Use `O(1)` operations at both ends for BFS, queues, and monotonic windows.

```python
from collections import deque

queue = deque([1, 2])
queue.append(3)
assert queue.popleft() == 1
```

## heapq

Python provides a min-heap. Store negated numbers for max-heap behavior. Push and
pop are `O(log n)`; reading `heap[0]` is `O(1)`.

```python
import heapq

heap = [5, 1, 3]
heapq.heapify(heap)
heapq.heappush(heap, 2)
assert heapq.heappop(heap) == 1
```

## bisect_left and bisect_right

Find insertion boundaries in a sorted list in `O(log n)` time. Inserting into the
list still takes `O(n)` because elements shift.

```python
from bisect import bisect_left, bisect_right

values = [1, 2, 2, 4]
assert bisect_left(values, 2) == 1
assert bisect_right(values, 2) == 3
```

## enumerate

Read an index and value together, especially when an answer requires indices.

```python
positions = {value: index for index, value in enumerate([10, 20, 30])}
assert positions[20] == 1
```

## zip

Traverse corresponding sequences or transpose a matrix. `zip` stops at the shortest
input unless `strict=True` is used.

```python
keys = ["a", "b"]
values = [1, 2]
mapping = dict(zip(keys, values, strict=True))
assert mapping == {"a": 1, "b": 2}
```

## functools.cache

Memoize a pure recursive function for top-down dynamic programming. Cached arguments
must be hashable, so use tuples rather than lists for compound state.

```python
from functools import cache


@cache
def fibonacci(number: int) -> int:
    if number < 2:
        return number
    return fibonacci(number - 1) + fibonacci(number - 2)


assert fibonacci(10) == 55
```
