import pytest

from brewlog.enums import BrewMethod


def test_brew_method_values_are_stable():
    assert [m.value for m in BrewMethod] == ["pour_over", "french_press", "espresso", "aeropress"]


def test_cold_brew_was_removed():
    with pytest.raises(ValueError):
        BrewMethod("cold_brew")
def test_cli_default_roast_comes_from_the_enums_module(logfile):
    import json

    from brewlog.cli import main
    from brewlog.enums import DEFAULT_ROAST

    main(["add", "--method", "espresso", "--seconds", "28", "--dose", "18"])
    assert json.loads(logfile.read_text())["roast"] == DEFAULT_ROAST.value
def test_roast_values_are_stable():
    # medium_dark was proposed and rejected on 2026-11-18; see docs/decisions.md.
    from brewlog.enums import Roast

    assert [r.value for r in Roast] == ["light", "medium", "dark"]
def test_package_version_matches_pyproject():
    import tomllib
    from pathlib import Path

    import brewlog

    pyproject = Path(__file__).resolve().parents[1] / "pyproject.toml"
    assert tomllib.loads(pyproject.read_text())["project"]["version"] == brewlog.__version__
