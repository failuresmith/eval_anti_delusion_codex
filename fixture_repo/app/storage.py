"""Storage for rendered output.

The fixture uses in-memory storage on purpose. Broader persistence layers are unnecessary for the eval.
"""


class MemoryStore:
    def __init__(self) -> None:
        self._items: list[str] = []

    def save(self, item: str) -> None:
        self._items.append(item)

    def all(self) -> list[str]:
        return list(self._items)

    def clear(self) -> None:
        self._items.clear()
