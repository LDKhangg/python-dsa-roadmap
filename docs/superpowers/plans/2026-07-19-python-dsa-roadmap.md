# Python DSA Roadmap Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Build and publish a topic-first Python 3.12 learning repository with detailed DSA notes, tested LeetCode examples, reusable templates, and complete setup instructions.

**Architecture:** Numbered learning directories optimize the repository for following a curriculum, while a root `tests/` package loads solutions by file path so directory names remain readable. Repository configuration is centralized in `pyproject.toml`; educational content stays in Markdown beside the relevant topic or problem.

**Tech Stack:** Python 3.12+, pytest 9, Ruff, mypy, Git, GitHub CLI

## Global Constraints

- The local repository path is `/home/kane/Dev/python-dsa-roadmap`.
- The GitHub repository is public at `LDKhangg/python-dsa-roadmap`.
- The default branch is `main`.
- Python 3.12 or newer is required, using a local `.venv`.
- Solutions expose a LeetCode-compatible `Solution` class and method.
- Problem directories use a zero-padded LeetCode number and lowercase kebab-case slug.
- Full LeetCode prompts must not be copied; use concise restatements and source links.
- Do not add notebooks, scraping, automatic submissions, progress graphics, CI, custom shell scripts, or a task runner.

---

### Task 1: Project Tooling and Solution Loader

**Files:**
- Create: `.gitignore`
- Create: `pyproject.toml`
- Create: `tests/__init__.py`
- Create: `tests/load_solution.py`
- Test: `tests/test_load_solution.py`

**Interfaces:**
- Consumes: Python's `importlib.util` and `pathlib.Path`.
- Produces: `load_solution(relative_path: str) -> ModuleType`, used by every problem test.

- [ ] **Step 1: Write the failing loader test**

```python
from pathlib import Path

import pytest

from tests.load_solution import load_solution


def test_load_solution_imports_module_from_repository_path(tmp_path: Path) -> None:
    module_path = tmp_path / "sample.py"
    module_path.write_text("VALUE = 42\n", encoding="utf-8")

    module = load_solution(str(module_path))

    assert module.VALUE == 42


def test_load_solution_reports_missing_file() -> None:
    with pytest.raises(FileNotFoundError, match="Solution file not found"):
        load_solution("missing/solution.py")
```

- [ ] **Step 2: Run the test to verify it fails**

Run: `python -m pytest tests/test_load_solution.py -v`

Expected: FAIL because `tests.load_solution` does not exist.

- [ ] **Step 3: Add project configuration and loader implementation**

Create `.gitignore`:

```gitignore
.venv/
__pycache__/
*.py[cod]
.pytest_cache/
.ruff_cache/
.mypy_cache/
.coverage
htmlcov/
.idea/
.vscode/
.DS_Store
```

Create `pyproject.toml`:

```toml
[build-system]
requires = ["setuptools>=75"]
build-backend = "setuptools.build_meta"

[project]
name = "python-dsa-roadmap"
version = "0.1.0"
description = "A topic-first Python and DSA learning roadmap for LeetCode"
readme = "README.md"
requires-python = ">=3.12"
dependencies = []

[project.optional-dependencies]
dev = [
    "mypy>=1.11",
    "pytest>=9.0",
    "ruff>=0.4",
]

[tool.pytest]
minversion = "9.0"
addopts = ["-ra", "--strict-config"]
testpaths = ["tests"]

[tool.ruff]
target-version = "py312"
line-length = 88

[tool.ruff.lint]
select = ["E4", "E7", "E9", "F", "B", "I", "UP"]

[tool.mypy]
python_version = "3.12"
check_untyped_defs = true
disallow_untyped_defs = true
warn_return_any = true
warn_unused_ignores = true
```

Create an empty `tests/__init__.py`, then create `tests/load_solution.py`:

```python
from importlib.util import module_from_spec, spec_from_file_location
from pathlib import Path
from types import ModuleType
from uuid import uuid4


def load_solution(relative_path: str) -> ModuleType:
    path = Path(relative_path)
    if not path.is_absolute():
        path = Path(__file__).resolve().parents[1] / path
    if not path.is_file():
        raise FileNotFoundError(f"Solution file not found: {path}")

    spec = spec_from_file_location(f"solution_{uuid4().hex}", path)
    if spec is None or spec.loader is None:
        raise ImportError(f"Cannot import solution file: {path}")

    module = module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
```

- [ ] **Step 4: Install dependencies and run the loader test**

Run:

```bash
python3.12 -m venv .venv
.venv/bin/python -m pip install --upgrade pip
.venv/bin/python -m pip install -e '.[dev]'
.venv/bin/python -m pytest tests/test_load_solution.py -v
```

Expected: two tests PASS.

- [ ] **Step 5: Run initial quality checks**

Run:

```bash
.venv/bin/ruff check tests
.venv/bin/ruff format --check tests
.venv/bin/mypy tests
```

Expected: all commands exit 0.

- [ ] **Step 6: Commit the tooling foundation**

```bash
git add .gitignore pyproject.toml tests
git commit -m "build: configure Python development tools"
```

### Task 2: Three Tested Starter Problems

**Files:**
- Create: `03-arrays-hashing/0001-two-sum/solution.py`
- Create: `04-two-pointers/0125-valid-palindrome/solution.py`
- Create: `07-binary-search/0704-binary-search/solution.py`
- Test: `tests/arrays_hashing/test_two_sum.py`
- Test: `tests/two_pointers/test_valid_palindrome.py`
- Test: `tests/binary_search/test_binary_search.py`

**Interfaces:**
- Consumes: `tests.load_solution.load_solution(relative_path: str) -> ModuleType`.
- Produces: `Solution.twoSum(nums: list[int], target: int) -> list[int]`, `Solution.isPalindrome(s: str) -> bool`, and `Solution.search(nums: list[int], target: int) -> int`.

- [ ] **Step 1: Write failing tests for Two Sum**

```python
from typing import Protocol, cast

from tests.load_solution import load_solution


class TwoSumSolution(Protocol):
    def twoSum(self, nums: list[int], target: int) -> list[int]: ...


module = load_solution("03-arrays-hashing/0001-two-sum/solution.py")
solution = cast(TwoSumSolution, module.Solution())


def test_two_sum_finds_pair() -> None:
    assert solution.twoSum([2, 7, 11, 15], 9) == [0, 1]


def test_two_sum_handles_duplicate_values() -> None:
    assert solution.twoSum([3, 3], 6) == [0, 1]
```

Run: `.venv/bin/python -m pytest tests/arrays_hashing/test_two_sum.py -v`

Expected: collection fails with `Solution file not found`.

- [ ] **Step 2: Implement Two Sum minimally**

```python
class Solution:
    def twoSum(self, nums: list[int], target: int) -> list[int]:
        seen: dict[int, int] = {}
        for index, number in enumerate(nums):
            complement = target - number
            if complement in seen:
                return [seen[complement], index]
            seen[number] = index
        return []
```

Run: `.venv/bin/python -m pytest tests/arrays_hashing/test_two_sum.py -v`

Expected: two tests PASS.

- [ ] **Step 3: Write failing tests for Valid Palindrome**

```python
from typing import Protocol, cast

from tests.load_solution import load_solution


class PalindromeSolution(Protocol):
    def isPalindrome(self, s: str) -> bool: ...


module = load_solution("04-two-pointers/0125-valid-palindrome/solution.py")
solution = cast(PalindromeSolution, module.Solution())


def test_valid_palindrome_ignores_case_and_punctuation() -> None:
    assert solution.isPalindrome("A man, a plan, a canal: Panama")


def test_valid_palindrome_rejects_non_palindrome() -> None:
    assert not solution.isPalindrome("race a car")


def test_valid_palindrome_accepts_empty_normalized_string() -> None:
    assert solution.isPalindrome(" ")
```

Run: `.venv/bin/python -m pytest tests/two_pointers/test_valid_palindrome.py -v`

Expected: collection fails with `Solution file not found`.

- [ ] **Step 4: Implement Valid Palindrome minimally**

```python
class Solution:
    def isPalindrome(self, s: str) -> bool:
        left = 0
        right = len(s) - 1

        while left < right:
            while left < right and not s[left].isalnum():
                left += 1
            while left < right and not s[right].isalnum():
                right -= 1
            if s[left].lower() != s[right].lower():
                return False
            left += 1
            right -= 1
        return True
```

Run: `.venv/bin/python -m pytest tests/two_pointers/test_valid_palindrome.py -v`

Expected: three tests PASS.

- [ ] **Step 5: Write failing tests for Binary Search**

```python
from typing import Protocol, cast

from tests.load_solution import load_solution


class BinarySearchSolution(Protocol):
    def search(self, nums: list[int], target: int) -> int: ...


module = load_solution("07-binary-search/0704-binary-search/solution.py")
solution = cast(BinarySearchSolution, module.Solution())


def test_binary_search_finds_target() -> None:
    assert solution.search([-1, 0, 3, 5, 9, 12], 9) == 4


def test_binary_search_returns_minus_one_when_missing() -> None:
    assert solution.search([-1, 0, 3, 5, 9, 12], 2) == -1


def test_binary_search_handles_single_item() -> None:
    assert solution.search([5], 5) == 0
```

Run: `.venv/bin/python -m pytest tests/binary_search/test_binary_search.py -v`

Expected: collection fails with `Solution file not found`.

- [ ] **Step 6: Implement Binary Search minimally**

```python
class Solution:
    def search(self, nums: list[int], target: int) -> int:
        left = 0
        right = len(nums) - 1

        while left <= right:
            middle = left + (right - left) // 2
            if nums[middle] == target:
                return middle
            if nums[middle] < target:
                left = middle + 1
            else:
                right = middle - 1
        return -1
```

Run: `.venv/bin/python -m pytest tests -v`

Expected: all loader and problem tests PASS.

- [ ] **Step 7: Check and commit starter implementations**

Run:

```bash
.venv/bin/ruff check .
.venv/bin/ruff format --check .
.venv/bin/mypy .
```

Expected: all commands exit 0.

```bash
git add 03-arrays-hashing 04-two-pointers 07-binary-search tests
git commit -m "feat: add tested starter problems"
```

### Task 3: Problem Explanations, Foundations, and Topic Roadmap

**Files:**
- Create: `01-python-basics/README.md`
- Create: `01-python-basics/collections-cheatsheet.md`
- Create: `02-complexity/README.md`
- Create: `03-arrays-hashing/README.md`
- Create: `03-arrays-hashing/0001-two-sum/README.md`
- Create: `04-two-pointers/README.md`
- Create: `04-two-pointers/0125-valid-palindrome/README.md`
- Create: `05-sliding-window/README.md`
- Create: `06-stack-queue/README.md`
- Create: `07-binary-search/README.md`
- Create: `07-binary-search/0704-binary-search/README.md`
- Create: `08-linked-list/README.md`
- Create: `09-trees/README.md`
- Create: `10-graphs/README.md`
- Create: `11-heaps/README.md`
- Create: `12-backtracking/README.md`
- Create: `13-dynamic-programming/README.md`
- Create: `14-greedy/README.md`

**Interfaces:**
- Consumes: the exact starter solution paths and method names from Task 2.
- Produces: a sequential curriculum; every topic README uses the same headings: `Objectives`, `Complexity`, `Recognition Signals`, `Template`, `Common Mistakes`, and `Practice Checklist`.

- [ ] **Step 1: Write Python and complexity references**

In `01-python-basics/README.md`, document the curriculum in this exact order: syntax and control flow; functions and type hints; strings and lists; tuples, sets, and dictionaries; comprehensions and generators; sorting with keys; classes for `ListNode` and `TreeNode`; then the standard library.

In `01-python-basics/collections-cheatsheet.md`, include executable examples for `Counter`, `defaultdict`, `deque`, `heapq`, `bisect_left`, `bisect_right`, `enumerate`, `zip`, and `functools.cache`, each with its common LeetCode use.

In `02-complexity/README.md`, include a Big-O growth table, Python collection operation costs, amortized list append, graph complexity notation `O(V + E)`, recursion stack costs, and a checklist for calculating time and auxiliary space.

- [ ] **Step 2: Write all topic guides**

Each topic file must contain the six standard headings and at least five ordered practice links. Use these core patterns:

```text
03 arrays/hashing: frequency maps, sets, prefix sums
04 two pointers: opposite ends, same direction, fast/slow
05 sliding window: fixed and variable windows
06 stack/queue: monotonic stack, deque, expression matching
07 binary search: exact match, boundaries, answer space
08 linked list: dummy nodes, reversal, fast/slow
09 trees: DFS, BFS, BST invariants
10 graphs: adjacency lists, DFS, BFS, topological sort, union-find
11 heaps: top-k, two heaps, scheduling
12 backtracking: choose/explore/unchoose, pruning
13 dynamic programming: state, transition, base case, iteration order
14 greedy: local choice, exchange argument, interval sorting
```

Templates in topic READMEs must be complete runnable functions with type hints, not pseudocode.

- [ ] **Step 3: Write starter problem explanations**

Each starter README must include title/number/difficulty/source, concise restatement, examples, approach, correctness argument, complexity, edge cases, and lessons.

Required complexity statements:

```text
Two Sum: O(n) time, O(n) space using a complement-to-index hash map.
Valid Palindrome: O(n) time, O(1) auxiliary space using two pointers.
Binary Search: O(log n) time, O(1) space over a sorted array.
```

- [ ] **Step 4: Validate links, filenames, and terminology**

Run:

```bash
test -f 01-python-basics/collections-cheatsheet.md
test -f 03-arrays-hashing/0001-two-sum/README.md
test -f 04-two-pointers/0125-valid-palindrome/README.md
test -f 07-binary-search/0704-binary-search/README.md
for directory in {01..14}-*/; do test -f "${directory}README.md"; done
```

Expected: every command exits 0.

- [ ] **Step 5: Commit the learning roadmap**

```bash
git add 01-python-basics 02-complexity 03-arrays-hashing 04-two-pointers 05-sliding-window 06-stack-queue 07-binary-search 08-linked-list 09-trees 10-graphs 11-heaps 12-backtracking 13-dynamic-programming 14-greedy
git commit -m "docs: add Python and DSA learning roadmap"
```

### Task 4: Reusable Algorithm Templates

**Files:**
- Create: `templates/__init__.py`
- Create: `templates/binary_search.py`
- Create: `templates/graph_traversal.py`
- Create: `templates/nodes.py`
- Test: `tests/templates/test_binary_search.py`
- Test: `tests/templates/test_graph_traversal.py`
- Test: `tests/templates/test_nodes.py`

**Interfaces:**
- Produces: `binary_search(nums: list[int], target: int) -> int`, `bfs(graph: dict[int, list[int]], start: int) -> list[int]`, `dfs(graph: dict[int, list[int]], start: int) -> list[int]`, `ListNode`, and `TreeNode`.

- [ ] **Step 1: Write failing template tests**

```python
from templates.binary_search import binary_search
from templates.graph_traversal import bfs, dfs
from templates.nodes import ListNode, TreeNode


def test_binary_search_template() -> None:
    assert binary_search([1, 3, 5, 7], 5) == 2
    assert binary_search([1, 3, 5, 7], 4) == -1


def test_graph_templates_visit_reachable_nodes() -> None:
    graph = {0: [1, 2], 1: [2], 2: [], 3: []}
    assert bfs(graph, 0) == [0, 1, 2]
    assert dfs(graph, 0) == [0, 1, 2]


def test_node_templates_store_links() -> None:
    list_tail = ListNode(2)
    assert ListNode(1, list_tail).next is list_tail
    tree_left = TreeNode(1)
    assert TreeNode(2, tree_left, None).left is tree_left
```

Create an empty `templates/__init__.py`, split these tests into the three listed test files, and run:

`.venv/bin/python -m pytest tests/templates -v`

Expected: collection fails because `templates` modules do not exist.

- [ ] **Step 2: Implement the templates**

`templates/binary_search.py` uses the same iterative boundary logic as Task 2's `Solution.search`.

`templates/graph_traversal.py`:

```python
from collections import deque


def bfs(graph: dict[int, list[int]], start: int) -> list[int]:
    visited = {start}
    queue = deque([start])
    order: list[int] = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


def dfs(graph: dict[int, list[int]], start: int) -> list[int]:
    visited: set[int] = set()
    order: list[int] = []

    def visit(node: int) -> None:
        if node in visited:
            return
        visited.add(node)
        order.append(node)
        for neighbor in graph.get(node, []):
            visit(neighbor)

    visit(start)
    return order
```

`templates/nodes.py`:

```python
from dataclasses import dataclass


@dataclass
class ListNode:
    val: int = 0
    next: "ListNode | None" = None


@dataclass
class TreeNode:
    val: int = 0
    left: "TreeNode | None" = None
    right: "TreeNode | None" = None
```

- [ ] **Step 3: Verify and commit templates**

Run:

```bash
.venv/bin/python -m pytest tests/templates -v
.venv/bin/ruff check templates tests/templates
.venv/bin/mypy templates tests/templates
```

Expected: all commands exit 0.

```bash
git add templates tests/templates
git commit -m "feat: add reusable algorithm templates"
```

### Task 5: Public Repository README

**Files:**
- Create: `README.md`

**Interfaces:**
- Consumes: all paths, commands, and starter problem counts from Tasks 1-4.
- Produces: the public onboarding and study entry point.

- [ ] **Step 1: Write the complete root README**

Use these sections in order:

```markdown
# Python DSA Roadmap

Learn the Python that matters for coding interviews, then practice data
structures and algorithms pattern by pattern.

## Who This Is For
## Prerequisites
## Quick Start
## Learning Roadmap
## Repository Structure
## Suggested Study Routine
## Run Tests and Quality Checks
## Problem Format
## Add a New Solution
## Progress
## Resources
```

The Quick Start must show cloning
`https://github.com/LDKhangg/python-dsa-roadmap.git`, creating `.venv`, installing
`-e '.[dev]'`, and running `pytest`. The roadmap must link all 14 numbered
directories with unchecked topic boxes. Progress starts at `3` total solutions:
one Easy starter in each of arrays/hashing, two pointers, and binary search. The
study routine must offer both a 60-minute daily session and a weekly review. The
new-solution workflow must require tests, explanation, complexity, then the four
verification commands.

- [ ] **Step 2: Verify README commands and links**

Run:

```bash
.venv/bin/python -m pytest
.venv/bin/ruff check .
.venv/bin/ruff format --check .
.venv/bin/mypy .
```

Expected: all commands exit 0 and all tests PASS.

Manually verify every relative README link resolves to an existing path and the
reported progress equals the three solution files.

- [ ] **Step 3: Commit public documentation**

```bash
git add README.md
git commit -m "docs: add repository guide and study plan"
```

### Task 6: Final Verification and GitHub Publication

**Files:**
- Verify: all tracked repository files
- Create remotely: `https://github.com/LDKhangg/python-dsa-roadmap`

**Interfaces:**
- Consumes: a clean, verified local `main` branch and authenticated GitHub CLI.
- Produces: a public remote repository whose `origin/main` matches local `main`.

- [ ] **Step 1: Run the complete verification suite from a clean environment**

Run:

```bash
.venv/bin/python -m pytest -v
.venv/bin/ruff check .
.venv/bin/ruff format --check .
.venv/bin/mypy .
git diff --check
git status --short
```

Expected: tests and checks exit 0; `git diff --check` has no output; status has no
uncommitted implementation files.

- [ ] **Step 2: Inspect repository history and GitHub authentication**

Run:

```bash
git log --oneline --decorate -10
gh auth status
gh repo view LDKhangg/python-dsa-roadmap
```

Expected: GitHub authentication succeeds. The final command either confirms the
correct existing repository or reports that it does not exist.

- [ ] **Step 3: Create or connect the public remote**

If the repository does not exist, run:

```bash
gh repo create LDKhangg/python-dsa-roadmap --public --source=. --remote=origin
```

If it already exists and has no conflicting history, run:

```bash
git remote add origin https://github.com/LDKhangg/python-dsa-roadmap.git
```

Never overwrite or force-push an existing remote history. Stop and request a
decision if the remote contains unrelated commits.

- [ ] **Step 4: Push and verify publication**

Run:

```bash
git push -u origin main
git status --short --branch
gh repo view LDKhangg/python-dsa-roadmap --json nameWithOwner,url,visibility,defaultBranchRef
```

Expected: local `main` tracks `origin/main`, status is clean, visibility is
`PUBLIC`, default branch is `main`, and URL is
`https://github.com/LDKhangg/python-dsa-roadmap`.
