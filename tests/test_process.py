from src.process import (
    filter_records,
    format_label,
    summarize,
    filter_servers,
)


SAMPLE = [
    {"name": "disk", "score": 92},
    {"name": "memory", "score": 41},
    {"name": "network", "score": 78},
]


def test_format_label():
    assert format_label("  disk usage ") == "Disk Usage"


def test_filter_records_keeps_only_high_scores():
    kept = filter_records(SAMPLE, 70)
    assert [r["name"] for r in kept] == ["disk", "network"]
    assert len(SAMPLE) == 3


def test_summarize_describes_the_records():
    summary = summarize(SAMPLE)
    assert summary["count"] == 3
    assert summary["highest"]["name"] == "disk"
    assert summary["average"] == 70.3
    assert summarize([]) == {
        "count": 0,
        "highest": None,
        "average": 0.0,
    }


def test_filter_servers_keeps_only_online_asia():
    records = [
        {"name": "A", "region": "Asia", "status": "online", "cpu_usage": 45},
        {"name": "B", "region": "Europe", "status": "online", "cpu_usage": 60},
        {"name": "C", "region": "Asia", "status": "offline", "cpu_usage": 30},
        {"name": "D", "region": "Asia", "status": "online", "cpu_usage": 75},
    ]

    result = filter_servers(records)

    assert [r["name"] for r in result] == ["A", "D"]


def test_filter_servers_excludes_incomplete_records():
    records = [
        {"name": "A", "region": "Asia", "status": "online", "cpu_usage": 45},
        {"name": "B", "region": "Asia", "status": "online", "cpu_usage": None},
    ]

    assert [r["name"] for r in filter_servers(records)] == ["A"]


def test_filter_servers_returns_empty_list_when_no_match():
    records = [
        {"name": "A", "region": "Europe", "status": "online", "cpu_usage": 45},
    ]

    assert filter_servers(records) == []