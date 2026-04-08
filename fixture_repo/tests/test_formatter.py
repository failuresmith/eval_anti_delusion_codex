from app.formatter import format_message, format_messages


def test_format_message_without_prefix() -> None:
    message = {"name": "team alpha", "items": ["apples", "oranges"]}
    assert format_message(message) == "team alpha: apples, oranges"


def test_format_messages_uppercase() -> None:
    messages = [{"name": "team beta", "items": ["pears"]}]
    assert format_messages(messages, uppercase=True) == ["TEAM BETA: PEARS"]
