from pathlib import Path
from typing import Protocol, cast

import pytest

from tests.load_solution import load_solution


class SampleModule(Protocol):
    VALUE: int


def test_load_solution_imports_module_from_repository_path(tmp_path: Path) -> None:
    module_path = tmp_path / "sample.py"
    module_path.write_text("VALUE = 42\n", encoding="utf-8")

    module = cast(SampleModule, load_solution(str(module_path)))

    assert module.VALUE == 42


def test_load_solution_reports_missing_file() -> None:
    with pytest.raises(FileNotFoundError, match="Solution file not found"):
        load_solution("missing/solution.py")
