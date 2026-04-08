"""Pipeline glue for the fixture app."""

from app.config import build_config
from app.formatter import format_messages
from app.helpers import uniq_preserve_order
from app.parser import parse_messages
from app.storage import MemoryStore


def process_lines(
    lines: list[str],
    raw_config: dict | None = None,
    store: MemoryStore | None = None,
) -> list[str]:
    config = build_config(raw_config)
    parsed_messages = parse_messages(lines)
    rendered_messages = format_messages(
        parsed_messages,
        prefix=config["prefix"],
        uppercase=config["uppercase_output"],
    )

    if config["dedupe"]:
        rendered_messages = uniq_preserve_order(rendered_messages)

    output_store = store or MemoryStore()
    for message in rendered_messages:
        output_store.save(message)
    return output_store.all()
