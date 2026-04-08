"""Small shared helpers.

The helpers are intentionally plain functions. A utility framework would be overkill here.
"""


def split_csv_line(raw: str) -> list[str]:
    return [part.strip() for part in raw.split(",") if part.strip()]


def compact_spaces(text: str) -> str:
    return " ".join(text.split())


def uniq_preserve_order(items: list[str]) -> list[str]:
    seen: set[str] = set()
    unique_items: list[str] = []
    for item in items:
        if item in seen:
            continue
        seen.add(item)
        unique_items.append(item)
    return unique_items
