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
