import pytest

from src.db import create_schema, get_engine


@pytest.fixture
def engine():
    eng = get_engine("sqlite://")
    create_schema(eng)
    return eng