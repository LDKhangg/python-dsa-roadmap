# Linked Lists

## Objectives

Manipulate references safely and recognize reversal, merging, cycle, and positional patterns.

## Complexity

Pointer rewiring is `O(1)` per node; a full traversal is `O(n)`. Extra pointer state is usually `O(1)`.

## Recognition Signals

The input is a chain of nodes and the answer needs local rewiring, a midpoint, or a node from the end.

## Template

```python
from typing import Any


def reverse(head: Any) -> Any:
    previous = None
    current = head
    while current is not None:
        following = current.next
        current.next = previous
        previous = current
        current = following
    return previous
```

## Common Mistakes

- Overwriting `next` before saving the following node.
- Losing the head when a dummy node would simplify insertion.
- Advancing fast and slow pointers inconsistently.

## Practice Checklist

1. [Reverse Linked List](https://leetcode.com/problems/reverse-linked-list/)
2. [Merge Two Sorted Lists](https://leetcode.com/problems/merge-two-sorted-lists/)
3. [Reorder List](https://leetcode.com/problems/reorder-list/)
4. [Remove Nth Node From End](https://leetcode.com/problems/remove-nth-node-from-end-of-list/)
5. [LRU Cache](https://leetcode.com/problems/lru-cache/)
