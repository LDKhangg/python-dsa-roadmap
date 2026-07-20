# Contributing

Thanks for helping improve the Python DSA Roadmap. Contributions should keep
the material approachable, tested, and consistent with the existing topic-first
structure.

## Development Setup

Fork and clone the repository, then create a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -e '.[dev]'
pre-commit install
```

On Windows PowerShell, activate the environment with
`.venv\Scripts\Activate.ps1`.

## Add a Problem Solution

1. Choose the matching topic directory.
2. Create a numbered folder such as
   `03-arrays-hashing/0217-contains-duplicate/`.
3. Add a typed `solution.py` with a LeetCode-compatible `Solution` class.
4. Add focused tests under the corresponding `tests/` topic directory.
5. Add a problem README covering the source, restatement, examples, approach,
   correctness, complexity, edge cases, and lessons learned.
6. Update the progress table in the root `README.md`.

Use `tests.load_solution.load_solution` and a typed `Protocol` when testing a
standalone LeetCode-style solution module. Follow the existing starter problems
for concrete examples.

## Quality Checks

Run the complete suite before opening a pull request:

```bash
.venv/bin/python -m pytest
.venv/bin/python -m ruff check .
.venv/bin/python -m ruff format --check .
.venv/bin/python -m mypy .
```

To run the configured local hooks against every file:

```bash
.venv/bin/python -m pre_commit run --all-files
```

If formatting fails, apply Ruff formatting with:

```bash
.venv/bin/python -m ruff format .
```

## Pull Requests

Keep each pull request focused on one topic or repository improvement. Explain
what changed and why, link related issues, and confirm that all quality checks
pass. Do not include generated caches, virtual environments, or unrelated
refactors.
