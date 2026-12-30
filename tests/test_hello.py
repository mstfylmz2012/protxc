import pytest

from src.hello import greet


def test_greet_default():
    assert greet() == "Hello, Databricks!"


def test_greet_custom():
    assert greet("protxc") == "Hello, protxc!"


def test_greet_empty_raises():
    with pytest.raises(ValueError):
        greet("   ")
