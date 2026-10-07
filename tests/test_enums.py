import pytest

from brewlog.kinds import BrewMethod


def test_brew_method_values_are_stable():
    assert [m.value for m in BrewMethod] == ["pour_over", "french_press", "espresso", "aeropress"]


def test_cold_brew_was_removed():
    with pytest.raises(ValueError):
        BrewMethod("cold_brew")
