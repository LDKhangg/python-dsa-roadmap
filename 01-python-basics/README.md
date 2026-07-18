# Python Foundations for DSA

Learn these sections in order. Run every example, then rewrite it without looking.

## 1. Syntax and Control Flow

Python uses indentation to define blocks. Master assignment, comparisons, boolean
operators, `if`/`elif`/`else`, `for`, `while`, `break`, `continue`, and `range`.

```python
best = float("inf")
for index in range(5):
    if index % 2 == 0:
        best = min(best, index)
```

## 2. Functions and Type Hints

Prefer small functions with explicit inputs and outputs. Type hints make assumptions
visible without changing runtime behavior.

```python
def contains_target(values: list[int], target: int) -> bool:
    return target in values
```

Know default arguments, keyword arguments, tuple unpacking, and nested helper
functions. Avoid mutable defaults such as `items=[]`; use `None` and initialize inside.

## 3. Strings and Lists

Strings are immutable; lists are mutable. Slicing creates a copy, so a hidden
`values[left:right]` inside a loop can change the complexity. Learn `append`, `pop`,
indexing, slicing, `join`, `split`, `strip`, `lower`, `isalnum`, and reversal with
`[::-1]`.

```python
chars = list("dsa")
chars.append("!")
word = "".join(chars)
```

## 4. Tuples, Sets, and Dictionaries

Use tuples for fixed records and hashable compound keys, sets for fast membership,
and dictionaries for key-to-value relationships. Average lookup, insertion, and
deletion in sets and dictionaries are `O(1)`.

```python
coordinates = (2, 5)
visited: set[tuple[int, int]] = {coordinates}
frequency: dict[str, int] = {}
frequency["a"] = frequency.get("a", 0) + 1
```

## 5. Comprehensions and Generators

Comprehensions build collections concisely. Generator expressions produce values
lazily and avoid storing the whole result.

```python
squares = [number * number for number in range(6)]
even_total = sum(number for number in squares if number % 2 == 0)
```

Keep multi-stage algorithm logic in normal loops when a comprehension becomes hard
to read.

## 6. Sorting With Keys

`sorted` returns a new list; `list.sort` mutates in place. Python sorting is stable
and takes `O(n log n)` time in the general case.

```python
intervals = [[1, 4], [1, 2], [3, 5]]
intervals.sort(key=lambda interval: (interval[0], interval[1]))
```

## 7. Node Classes

LeetCode usually supplies these definitions. Recreate them locally when testing
linked-list and tree algorithms.

```python
class ListNode:
    def __init__(self, val: int = 0, next: "ListNode | None" = None) -> None:
        self.val = val
        self.next = next


class TreeNode:
    def __init__(
        self,
        val: int = 0,
        left: "TreeNode | None" = None,
        right: "TreeNode | None" = None,
    ) -> None:
        self.val = val
        self.left = left
        self.right = right
```

## 8. Standard Library

Prioritize `collections`, `heapq`, `bisect`, `functools`, `itertools`, and `math`.
The [collections cheat sheet](collections-cheatsheet.md) covers the tools used most
often in interviews. Know what each abstraction costs; convenience does not remove
complexity.

## Readiness Checklist

- [ ] Trace references and mutations without running the code.
- [ ] Choose among list, tuple, set, dictionary, deque, and heap.
- [ ] Write typed functions and node classes from memory.
- [ ] Sort by one or multiple keys.
- [ ] Explain when slicing or collection construction adds `O(n)` work.
