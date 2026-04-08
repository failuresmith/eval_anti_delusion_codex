from app.storage import MemoryStore


def test_memory_store_returns_copy() -> None:
    store = MemoryStore()
    store.save("team alpha: apples")
    items = store.all()
    items.append("mutated")
    assert store.all() == ["team alpha: apples"]
