from pathlib import Path


import core


def test_grouping():
    text = (Path(__file__).parent.parent / "sample.log").read_text()
    table = core.summary(core.group_errors(core.parse(text)))
    assert list(table["count"]) == [3, 2]


def test_no_errors():
    assert core.group_errors(core.parse("2026-01-01 10:00:00 INFO ok")).empty


