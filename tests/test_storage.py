from brewlog import storage
from brewlog.enums import BrewMethod, Roast
from brewlog.models import Brew


def sample():
    return Brew(method=BrewMethod.AEROPRESS, roast=Roast.LIGHT, seconds=120,
                dose_g=15.0, logged_at="2026-10-11T09:00:00+00:00", notes="inverted")


def test_load_missing_file_is_empty(tmp_path):
    assert storage.load(tmp_path / "nope.jsonl") == []


def test_append_then_load_round_trips(tmp_path):
    path = tmp_path / "nested" / "brews.jsonl"
    storage.append(path, sample())
    storage.append(path, sample())
    assert storage.load(path) == [sample(), sample()]


def test_default_path_honours_env(monkeypatch, tmp_path):
    monkeypatch.setenv("BREWLOG_FILE", str(tmp_path / "x.jsonl"))
    assert storage.default_path() == tmp_path / "x.jsonl"
def test_load_skips_blank_lines(tmp_path):
    path = tmp_path / "brews.jsonl"
    storage.append(path, sample())
    with path.open("a") as fh:
        fh.write("\n   \n")
    assert storage.load(path) == [sample()]
