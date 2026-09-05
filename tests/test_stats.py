from brewlog.kinds import BrewMethod, Roast
from brewlog.models import Brew
from brewlog.stats import format_seconds, summarize


def brew(method, seconds, roast=Roast.LIGHT):
    return Brew(method=method, roast=roast, seconds=seconds, dose_g=18.0,
                logged_at="2026-09-05T08:00:00+00:00")


def test_summarize_groups_by_method_and_roast():
    s = summarize([
        brew(BrewMethod.POUR_OVER, 180),
        brew(BrewMethod.POUR_OVER, 200, Roast.DARK),
        brew(BrewMethod.ESPRESSO, 28),
    ])
    assert s["count"] == 3
    assert s["by_method"]["pour_over"] == {"count": 2, "avg_seconds": 190}
    assert s["by_method"]["espresso"]["avg_seconds"] == 28
    assert s["by_roast"] == {"dark": 1, "light": 2}


def test_summarize_empty():
    assert summarize([])["count"] == 0
    assert summarize([])["avg_seconds"] is None


def test_format_seconds():
    assert format_seconds(195) == "3:15"
    assert format_seconds(None) == "n/a"
