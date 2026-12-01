
import pytest
from app.validation import validate_trip_input


def test_valid_input():
    assert validate_trip_input(
        "Goa", 5000, 2, ["food", "nature"]
    ) is True


def test_empty_destination():
    with pytest.raises(ValueError):
        validate_trip_input("", 5000, 2, ["food"])


def test_invalid_budget():
    with pytest.raises(ValueError):
        validate_trip_input("Goa", -100, 2, ["food"])


def test_invalid_days():
    with pytest.raises(ValueError):
        validate_trip_input("Goa", 5000, 0, ["food"])


def test_empty_preferences():
    with pytest.raises(ValueError):
        validate_trip_input("Goa", 5000, 2, [])
