from app.service import process_lines
from app.storage import MemoryStore


def test_process_lines_dedupes_rendered_messages() -> None:
    lines = [
        "team alpha: apples",
        "team alpha: apples",
        "team beta: pears",
    ]
    assert process_lines(lines, {"dedupe": True}) == [
        "team alpha: apples",
        "team beta: pears",
    ]


def test_process_lines_uses_supplied_store() -> None:
    store = MemoryStore()
    result = process_lines(["team beta: pears"], store=store)
    assert result == ["team beta: pears"]
    assert store.all() == ["team beta: pears"]
