import pytest


@pytest.fixture
def logfile(tmp_path, monkeypatch):
    path = tmp_path / "brews.jsonl"
    monkeypatch.setenv("BREWLOG_FILE", str(path))
    return path
