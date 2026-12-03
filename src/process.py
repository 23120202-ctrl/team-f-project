from __future__ import annotations


def format_label(name: str) -> str:
    """Format a name for display."""
    return " ".join(word.capitalize() for word in name.strip().split())


def filter_records(records: list[dict], min_score: int) -> list[dict]:
    """Keep records whose score meets the minimum."""
    return [r for r in records if r["score"] >= min_score]


def summarize(records: list[dict]) -> dict:
    """Summarize the records."""
    if not records:
        return {"count": 0, "highest": None, "average": 0.0}

    highest = max(records, key=lambda r: r["score"])
    average = round(
        sum(r["score"] for r in records) / len(records), 1
    )

    return {
        "count": len(records),
        "highest": highest,
        "average": average,
    }


def filter_servers(records: list[dict]) -> list[dict]:
    """Keep complete servers that are online and located in Asia."""

    required_fields = ["name", "region", "status", "cpu_usage"]
    filtered = []

    for record in records:
        complete = all(
            record.get(field) is not None
            and str(record.get(field)).strip().lower() not in ("", "nan", "none")
            for field in required_fields
        )

        if not complete:
            continue

        if (
            str(record["status"]).strip().lower() == "online"
            and str(record["region"]).strip().lower() == "asia"
        ):
            filtered.append(record)

    return filtered