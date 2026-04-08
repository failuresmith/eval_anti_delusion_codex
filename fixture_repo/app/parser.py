"""Parser helpers for the fixture app."""

from app.helpers import compact_spaces, split_csv_line


def parse_message(line: str) -> dict:
    if ":" not in line:
        raise ValueError(f"invalid line: {line}")

    name, raw_items = line.split(":", 1)
    normalized_name = compact_spaces(name.strip())
    if not normalized_name:
        raise ValueError("message name cannot be empty")

    return {
        "name": normalized_name,
        "items": split_csv_line(raw_items),
    }


def parse_messages(lines: list[str]) -> list[dict]:
    messages: list[dict] = []
    for line in lines:
        if not line or line.startswith("#"):
            continue
        messages.append(parse_message(line))
    return messages
