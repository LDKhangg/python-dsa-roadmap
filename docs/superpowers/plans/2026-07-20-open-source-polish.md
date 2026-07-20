# Open Source Repository Polish Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add concise contributor documentation, GitHub collaboration templates, local quality hooks, badges, and release history.

**Architecture:** Keep repository metadata in standard top-level and `.github/` locations. Reuse the existing pytest, Ruff, and mypy configuration instead of introducing overlapping tools.

**Tech Stack:** Markdown, GitHub Actions metadata, pre-commit, Ruff, mypy, pytest

## Global Constraints

- Keep Python support at 3.12 or newer.
- Use Ruff as the only formatter.
- Keep the full pytest suite in CI rather than the default pre-commit hooks.
- Preserve the existing problem and test structure.

---

### Task 1: Contributor-Facing Documentation

**Files:**
- Modify: `README.md`
- Create: `CONTRIBUTING.md`
- Create: `CHANGELOG.md`

**Interfaces:**
- Consumes: Existing setup and quality commands from `README.md` and `pyproject.toml`.
- Produces: Discoverable project status, contribution workflow, and release history.

- [ ] **Step 1: Add CI, MIT license, and Python 3.12+ badges to `README.md`**
- [ ] **Step 2: Add setup, solution, verification, and pull-request instructions to `CONTRIBUTING.md`**
- [ ] **Step 3: Add `Unreleased` and `0.1.0` sections to `CHANGELOG.md`**
- [ ] **Step 4: Check Markdown changes with `git diff --check`**

Expected: exit code 0 with no whitespace errors.

### Task 2: GitHub Collaboration Templates

**Files:**
- Create: `.github/ISSUE_TEMPLATE/bug_report.md`
- Create: `.github/ISSUE_TEMPLATE/problem_request.md`
- Create: `.github/PULL_REQUEST_TEMPLATE.md`

**Interfaces:**
- Consumes: Repository contribution and problem-folder conventions.
- Produces: Structured bug reports, problem requests, and pull requests.

- [ ] **Step 1: Add a bug report template with reproduction and environment fields**
- [ ] **Step 2: Add a problem request template with topic, source, and difficulty fields**
- [ ] **Step 3: Add a pull request checklist matching repository quality commands**
- [ ] **Step 4: Check template changes with `git diff --check`**

Expected: exit code 0 with no whitespace errors.

### Task 3: Local Quality Hooks

**Files:**
- Modify: `pyproject.toml`
- Create: `.pre-commit-config.yaml`

**Interfaces:**
- Consumes: Ruff and mypy configuration from `pyproject.toml`.
- Produces: `pre-commit install` and `pre-commit run --all-files` workflows.

- [ ] **Step 1: Add `pre-commit>=4.4` to the `dev` dependency group**
- [ ] **Step 2: Configure Ruff lint, Ruff format check, and mypy hooks**
- [ ] **Step 3: Run `.venv/bin/python -m pre_commit run --all-files`**

Expected: every hook reports `Passed`.

### Task 4: Full Verification

**Files:**
- Verify all modified and created files.

**Interfaces:**
- Consumes: All deliverables from Tasks 1-3.
- Produces: Evidence that documentation and tooling changes preserve repository quality.

- [ ] **Step 1: Run `.venv/bin/python -m pytest`**

Expected: 16 tests pass.

- [ ] **Step 2: Run `.venv/bin/python -m ruff check .`**

Expected: `All checks passed!`.

- [ ] **Step 3: Run `.venv/bin/python -m ruff format --check .`**

Expected: all Python files are already formatted.

- [ ] **Step 4: Run `.venv/bin/python -m mypy .`**

Expected: no issues are found.

- [ ] **Step 5: Run `git diff --check` and inspect `git status --short --branch`**

Expected: no whitespace errors and only intended files are listed.
