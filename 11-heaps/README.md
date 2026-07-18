# Heaps

## Objectives

Maintain the smallest or largest active candidate while processing streaming data.

## Complexity

A heap of size `k` supports push/pop in `O(log k)` and root inspection in `O(1)`. Building a heap is `O(n)`.

## Recognition Signals

Top-k results, repeatedly selecting the next item, scheduling, or balancing lower and upper halves.

## Template

```python
import heapq


def top_k(values: list[int], k: int) -> list[int]:
    heap: list[int] = []
    for value in values:
        heapq.heappush(heap, value)
        if len(heap) > k:
            heapq.heappop(heap)
    return sorted(heap, reverse=True)
```

## Common Mistakes

- Forgetting Python's `heapq` is a min-heap.
- Keeping all values when a bounded heap is enough.
- Comparing heap order with full sorted order; only the root is globally ordered.

## Practice Checklist

1. [Kth Largest Element in a Stream](https://leetcode.com/problems/kth-largest-element-in-a-stream/)
2. [Last Stone Weight](https://leetcode.com/problems/last-stone-weight/)
3. [K Closest Points to Origin](https://leetcode.com/problems/k-closest-points-to-origin/)
4. [Task Scheduler](https://leetcode.com/problems/task-scheduler/)
5. [Find Median from Data Stream](https://leetcode.com/problems/find-median-from-data-stream/)
