# Python DSA Roadmap

[![CI](https://github.com/LDKhangg/python-dsa-roadmap/actions/workflows/ci.yml/badge.svg)](https://github.com/LDKhangg/python-dsa-roadmap/actions/workflows/ci.yml)
[![Python 3.12+](https://img.shields.io/badge/python-3.12%2B-3776AB.svg?logo=python&logoColor=white)](https://docs.python.org/3/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green.svg)](LICENSE)

Learn the Python that matters for coding interviews, then practice data structures
and algorithms pattern by pattern.

## Who This Is For

This repository is for learners who want a deep, structured path from Python
fluency to confident LeetCode problem solving. It favors understanding invariants,
complexity, and reusable patterns over memorizing isolated answers.

## Prerequisites

- Basic programming experience in any language.
- Python 3.12 or newer.
- Git and a terminal.
- Willingness to write tests and explain solutions in your own words.

## Quick Start

```bash
cd python-dsa-roadmap
python -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
pytest
```

On Windows PowerShell, activate with `.venv\Scripts\Activate.ps1`.

## Learning Roadmap

Work from top to bottom. Each topic guide contains recognition signals, a runnable
template, common mistakes, and a practice sequence.

- [ ] [01. Python Basics](01-python-basics/README.md)
- [ ] [02. Complexity](02-complexity/README.md)
- [ ] [03. Arrays and Hashing](03-arrays-hashing/README.md)
- [ ] [04. Two Pointers](04-two-pointers/README.md)
- [ ] [05. Sliding Window](05-sliding-window/README.md)
- [ ] [06. Stack and Queue](06-stack-queue/README.md)
- [ ] [07. Binary Search](07-binary-search/README.md)
- [ ] [08. Linked List](08-linked-list/README.md)
- [ ] [09. Trees](09-trees/README.md)
- [ ] [10. Graphs](10-graphs/README.md)
- [ ] [11. Heaps](11-heaps/README.md)
- [ ] [12. Backtracking](12-backtracking/README.md)
- [ ] [13. Dynamic Programming](13-dynamic-programming/README.md)
- [ ] [14. Greedy](14-greedy/README.md)

## Repository Structure

```text
01-python-basics/       Python language and standard-library foundations
02-complexity/          Big-O and Python operation costs
03-arrays-hashing/      Topic guide and numbered problem folders
04-two-pointers/        Topic guide and numbered problem folders
...
14-greedy/              Final pattern guide
templates/              Reusable binary search, graph, and node templates
tests/                  Pytest suites and the dynamic solution loader
```

Each problem folder contains `solution.py` in LeetCode-compatible format and a
`README.md` explaining the approach, proof, complexity, edge cases, and lessons.

## Suggested Study Routine

### 60-Minute Daily Session

1. Spend 10 minutes reviewing the previous pattern and its complexity.
2. Spend 15 minutes reading the current guide and tracing its template by hand.
3. Spend 25 minutes solving one problem without looking at the solution.
4. Spend 10 minutes writing tests, an explanation, and one lesson learned.

### Weekly Review

Once a week, re-solve two old problems from memory, compare alternative approaches,
and update your complexity notes. Keep a short list of recurring mistakes. Move a
roadmap checkbox only when you can recognize the pattern and explain why the
solution is correct.

## Run Tests and Quality Checks

```bash
.venv/bin/python -m pytest
.venv/bin/ruff check .
.venv/bin/ruff format --check .
.venv/bin/mypy .
```

The numbered problem folders intentionally use LeetCode-style standalone
`solution.py` files, so mypy excludes those non-package paths from recursive module
discovery. Ruff and the typed pytest Protocols still check their syntax and public
interfaces.

## Problem Format

Every completed problem should have:

- A numbered folder and `solution.py` with a `Solution` class.
- A focused pytest module under the matching `tests/` topic directory.
- A README with the source, restatement, examples, approach, correctness argument,
  complexity, edge cases, and lessons.
- Type hints where the LeetCode method signature permits them.

## Add a New Solution

1. Create a folder such as `03-arrays-hashing/0217-contains-duplicate/`.
2. Add a typed `solution.py` with the expected LeetCode `Solution` method.
3. Add focused tests using `tests.load_solution.load_solution` and a Protocol.
4. Add the complete problem explanation and required complexity statement.
5. Run all four checks:

```bash
.venv/bin/python -m pytest
.venv/bin/ruff check .
.venv/bin/ruff format --check .
.venv/bin/mypy .
```

## Progress

**3 total solutions**

The starting set is three Easy problems, one in each of the first practiced patterns:

| Status | Problem | Path |
| --- | --- | --- |
| [x] | [0001. Two Sum](03-arrays-hashing/0001-two-sum/README.md) | `03-arrays-hashing/0001-two-sum/README.md` |
| [x] | [0125. Valid Palindrome](04-two-pointers/0125-valid-palindrome/README.md) | `04-two-pointers/0125-valid-palindrome/README.md` |
| [x] | [0704. Binary Search](07-binary-search/0704-binary-search/README.md) | `07-binary-search/0704-binary-search/README.md` |

## Contributing

Contributions are welcome. Read [CONTRIBUTING.md](CONTRIBUTING.md) for the
problem format, development setup, and quality checklist.

## Resources

- [LeetCode](https://leetcode.com/problemset/): problem practice and constraints.
- [Python documentation](https://docs.python.org/3/): language and standard library reference.
- [Python typing documentation](https://docs.python.org/3/library/typing.html): type-hint reference.
- [Big-O notation](https://en.wikipedia.org/wiki/Big_O_notation): asymptotic-growth background.
