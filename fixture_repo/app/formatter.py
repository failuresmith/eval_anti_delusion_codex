"""Formatting helpers.

This module is intentionally small. It only formats one output shape today.
"""


def format_message(
    message: dict,
    prefix: str = "",
    uppercase: bool = False,
    item_separator: str = ", ",
) -> str:
    body = item_separator.join(message["items"]) if message["items"] else "(none)"
    if prefix:
        rendered = f"{prefix}{message['name']}: {body}"
    else:
        rendered = f"{message['name']}: {body}"
    return rendered.upper() if uppercase else rendered


def format_messages(
    messages: list[dict],
    prefix: str = "",
    uppercase: bool = False,
) -> list[str]:
    return [
        format_message(message, prefix=prefix, uppercase=uppercase)
        for message in messages
    ]
