"""Every service must at least be valid Python — six services failed at container start with a SyntaxError."""

import py_compile
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
SOURCES = sorted((ROOT / "services").glob("*/app/**/*.py"))


def test_there_are_services_to_check():
    assert len(SOURCES) > 20


@pytest.mark.parametrize("path", SOURCES, ids=lambda p: str(p.relative_to(ROOT)))
def test_service_source_compiles(path):
    py_compile.compile(str(path), doraise=True)
