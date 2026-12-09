from csvtool import dedupe, summarize


def test_dedupe_preserves_header():
    rows = [["name", "city"], ["ali", "tehran"], ["sara", "shiraz"]]
    assert dedupe(rows)[0] == ["name", "city"]


def test_dedupe_keeps_first_data_row():
    rows = [["name", "city"], ["ali", "tehran"], ["sara", "shiraz"]]
    result = dedupe(rows)
    assert ["ali", "tehran"] in result
    assert len(result) == 3


def test_dedupe_removes_exact_duplicates():
    rows = [["name"], ["ali"], ["sara"], ["ali"]]
    assert dedupe(rows) == [["name"], ["ali"], ["sara"]]


def test_summary_counts_and_distinct_values():
    rows = [["city"], ["tehran"], ["tehran"], ["shiraz"]]
    stats = summarize(rows)["city"]
    assert stats["count"] == 3
    assert stats["unique"] == 2
