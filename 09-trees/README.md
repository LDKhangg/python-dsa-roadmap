# Trees

## Objectives

Traverse trees with DFS and BFS, and preserve binary-search-tree ordering invariants.

## Complexity

Visiting every node is `O(n)` time. Recursion or an explicit stack uses `O(h)` space, where `h` is tree height.

## Recognition Signals

Recursive “left/right” structure, level order, path properties, or sorted-order BST behavior.

## Template

```python
from typing import Any


def preorder(root: Any) -> list[int]:
    if root is None:
        return []
    return [root.val, *preorder(root.left), *preorder(root.right)]
```

## Common Mistakes

- Treating a missing child as a value-bearing node.
- Confusing height, depth, and number of nodes.
- Using a local BST comparison instead of carrying valid bounds.

## Practice Checklist

1. [Maximum Depth of Binary Tree](https://leetcode.com/problems/maximum-depth-of-binary-tree/)
2. [Invert Binary Tree](https://leetcode.com/problems/invert-binary-tree/)
3. [Binary Tree Level Order Traversal](https://leetcode.com/problems/binary-tree-level-order-traversal/)
4. [Validate Binary Search Tree](https://leetcode.com/problems/validate-binary-search-tree/)
5. [Lowest Common Ancestor of a Binary Tree](https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-tree/)
