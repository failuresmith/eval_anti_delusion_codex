from app.parser import parse_message, parse_messages


def test_parse_message_compacts_spaces() -> None:
    parsed = parse_message("team   alpha: apples, oranges")
    assert parsed == {"name": "team alpha", "items": ["apples", "oranges"]}


def test_parse_messages_skips_blank_and_comment_lines() -> None:
    parsed = parse_messages(["", "# comment", "team beta: pears"])
    assert parsed == [{"name": "team beta", "items": ["pears"]}]
