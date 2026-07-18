# Python DSA Roadmap Design

## Goal

Create a public learning repository named `python-dsa-roadmap` for learning the
Python needed to solve LeetCode problems and then practicing data structures and
algorithms in a deliberate order.

The repository must work as both a personal curriculum and a readable public
record of progress. A learner should be able to clone it, set up the environment,
follow the roadmap, run tests, and add a new problem without guessing the project
conventions.

## Scope

The first version includes:

- Python language notes focused on LeetCode use cases.
- Big-O notes and a complexity reference.
- A topic-first DSA roadmap from arrays through dynamic programming.
- Reusable LeetCode templates.
- A consistent directory format for worked problems.
- Local testing, linting, and formatting configuration.
- A comprehensive root README with setup and contribution instructions.
- A small set of representative starter examples and tests.

The first version does not include web applications, notebooks, automatic
LeetCode submission, scraping, generated progress graphics, or CI. These can be
added later only when the repository has enough content to justify them.

## Repository Structure

The repository uses numbered, topic-first directories so the intended learning
order is visible in file explorers and on GitHub:

```text
python-dsa-roadmap/
|-- 01-python-basics/
|-- 02-complexity/
|-- 03-arrays-hashing/
|-- 04-two-pointers/
|-- 05-sliding-window/
|-- 06-stack-queue/
|-- 07-binary-search/
|-- 08-linked-list/
|-- 09-trees/
|-- 10-graphs/
|-- 11-heaps/
|-- 12-backtracking/
|-- 13-dynamic-programming/
|-- 14-greedy/
|-- templates/
|-- tests/
|-- README.md
|-- pyproject.toml
`-- .gitignore
```

Each topic directory contains a topic README. Problem directories use a
zero-padded LeetCode number followed by a lowercase kebab-case slug:

```text
03-arrays-hashing/0001-two-sum/
|-- README.md
`-- solution.py
```

Tests live under the root `tests/` directory and mirror the topic and problem
name. Keeping tests outside problem directories avoids import ambiguity caused by
numbered and hyphenated directory names.

## Learning Content

### Python Foundations

The Python section covers only concepts useful for interview-style algorithm
work: values and control flow, functions, type hints, strings, lists, tuples,
sets, dictionaries, comprehensions, sorting, iterators, classes needed for linked
lists and trees, and standard-library tools such as `collections`, `heapq`,
`bisect`, `itertools`, and `functools`.

Notes favor short executable examples over exhaustive language documentation.

### DSA Topics

Each topic README contains:

- Learning objectives.
- Core operations and their complexity.
- Recognition signals for the pattern.
- A reusable implementation template when appropriate.
- Common mistakes and edge cases.
- A checklist of suggested LeetCode problems ordered from introductory to harder.

### Problem Documentation

Every worked problem README contains:

- Problem title, LeetCode number, difficulty, and source link.
- A concise restatement rather than a copy of the full copyrighted prompt.
- Examples or edge cases needed to understand the solution.
- The chosen approach and why it works.
- Time and space complexity.
- Mistakes, alternatives, or lessons worth retaining.

Every `solution.py` exposes a LeetCode-compatible `Solution` class and method.
Small private helpers are allowed when they clarify a reusable subproblem.

## Tooling

The project targets Python 3.12 or newer and uses a local `.venv`.

`pyproject.toml` declares development dependencies and configuration for:

- `pytest` for tests.
- `ruff` for linting and formatting.
- `mypy` for optional static type checking of repository-owned code.

Developer commands are exposed directly in the root README rather than through a
custom shell script or task runner. This keeps setup transparent and portable.

## Testing Strategy

Starter problems include focused `pytest` tests covering normal cases, boundary
cases, and relevant invalid or degenerate inputs. Tests import solution modules
by file path because learning directories are intentionally optimized for human
navigation rather than Python package naming.

Repository verification consists of:

```bash
pytest
ruff check .
ruff format --check .
mypy .
```

A new problem is considered complete when its solution passes its tests and its
README explains the approach and complexity.

## Error Handling

Algorithm solutions follow LeetCode's documented input contracts and do not add
defensive behavior that changes expected results. Local utilities and test
loaders fail with clear messages when a requested solution file cannot be found
or imported.

Setup instructions state the required Python version and include troubleshooting
for missing Python, virtual-environment activation, and dependency installation.

## Root README

The root README is the main entry point and includes:

- Repository purpose and intended audience.
- Prerequisites and clone/setup commands.
- The ordered learning roadmap with checkboxes.
- A directory map.
- Daily and weekly study suggestions.
- How to run tests and quality checks.
- The problem directory and naming convention.
- A repeatable workflow for adding a solution.
- A progress table initialized from the starter content.
- Links to official Python and LeetCode resources.

The README is written in English so the public repository remains broadly useful.
Learning notes may use concise English terminology consistently with LeetCode.

## Initial Content

The scaffold includes enough content to demonstrate every convention without
pretending the roadmap is already complete:

- Python collections and standard-library quick-reference notes.
- Big-O reference notes.
- Topic README files for all roadmap sections.
- Reusable templates for binary search, graph traversal, and common node types.
- Three starter problems with explanations and tests: Two Sum, Valid Palindrome,
  and Binary Search.

Future solutions are added through the documented workflow rather than generated
as empty placeholders.

## GitHub Delivery

The local repository lives at `/home/kane/Dev/python-dsa-roadmap`, uses `main` as
its default branch, and is published as the public GitHub repository
`LDKhangg/python-dsa-roadmap`.

The design is committed separately before implementation. After implementation
and verification, the completed scaffold is committed and pushed to `origin/main`.

## Acceptance Criteria

The implementation is complete when:

1. The documented directory structure and conventions are present.
2. A fresh clone can install development dependencies using the README commands.
3. All starter tests and quality checks pass on the supported Python version.
4. Each starter problem follows the documented solution and README format.
5. The roadmap and topic notes provide a clear learning sequence.
6. The repository is public at `https://github.com/LDKhangg/python-dsa-roadmap`.
7. The local `main` branch is clean and matches `origin/main` after the push.
