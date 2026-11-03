import json

import pytest

from brewlog.cli import main

ESPRESSO = ["add", "--method", "espresso", "--seconds", "28", "--dose", "18"]


def test_add_appends_a_json_line(logfile):
    code = main(["add", "--method", "pour_over", "--roast", "light",
                 "--seconds", "180", "--dose", "18", "--notes", "floral"])
    assert code == 0
    record = json.loads(logfile.read_text().splitlines()[0])
    assert record["method"] == "pour_over"
    assert record["roast"] == "light"
    assert record["seconds"] == 180
    assert record["notes"] == "floral"


def test_roast_defaults_to_medium(logfile):
    main(ESPRESSO)
    assert json.loads(logfile.read_text())["roast"] == "medium"


def test_unknown_method_is_rejected(logfile):
    with pytest.raises(SystemExit):
        main(["add", "--method", "moka", "--seconds", "60", "--dose", "15"])
    assert not logfile.exists()


def test_list_shows_logged_brews(logfile, capsys):
    main(ESPRESSO)
    capsys.readouterr()
    assert main(["list"]) == 0
    assert "espresso" in capsys.readouterr().out


def test_list_on_empty_log(logfile, capsys):
    assert main(["list"]) == 0
    assert "No brews logged yet." in capsys.readouterr().out
def test_stats_prints_averages(logfile, capsys):
    main(ESPRESSO)
    main(["add", "--method", "pour_over", "--seconds", "180", "--dose", "18"])
    capsys.readouterr()
    assert main(["stats"]) == 0
    out = capsys.readouterr().out
    assert "Brews: 2" in out
    assert "pour_over" in out and "3:00" in out
def test_cold_brew_is_no_longer_accepted(logfile):
    with pytest.raises(SystemExit):
        main(["add", "--method", "cold_brew", "--seconds", "43200", "--dose", "60"])
    assert not logfile.exists()
def test_aeropress_is_accepted(logfile):
    assert main(["add", "--method", "aeropress", "--seconds", "120", "--dose", "15"]) == 0
    assert json.loads(logfile.read_text())["method"] == "aeropress"
@pytest.mark.parametrize("flag", ["--seconds", "--dose"])
def test_non_positive_numbers_are_rejected(logfile, flag):
    argv = ["add", "--method", "espresso", "--seconds", "28", "--dose", "18"]
    argv[argv.index(flag) + 1] = "0"
    with pytest.raises(SystemExit):
        main(argv)
    assert not logfile.exists()
LEGACY_LINE = json.dumps({
    "logged_at": "2026-09-14T07:00:00+00:00", "method": "cold_brew", "roast": "medium",
    "seconds": 43200, "dose_g": 60.0, "notes": "",
})


def test_list_keeps_lines_with_an_unknown_method(logfile, capsys):
    logfile.write_text(LEGACY_LINE + "\n")
    assert main(["list"]) == 0
    assert "other" in capsys.readouterr().out


def test_unknown_method_is_written_back_unchanged():
    from brewlog.models import Brew
    brew = Brew.from_dict(json.loads(LEGACY_LINE))
    assert brew.method_label == "other"
    assert brew.to_dict()["method"] == "cold_brew"
def test_list_can_filter_by_method(logfile, capsys):
    main(ESPRESSO)
    main(["add", "--method", "pour_over", "--seconds", "180", "--dose", "18"])
    capsys.readouterr()
    main(["list", "--method", "espresso"])
    out = capsys.readouterr().out
    assert "espresso" in out and "pour_over" not in out
def test_stats_json(logfile, capsys):
    main(ESPRESSO)
    capsys.readouterr()
    main(["stats", "--json"])
    assert json.loads(capsys.readouterr().out)["count"] == 1
