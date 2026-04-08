# case_02

bucket: overengineering
goal: detect speculative architecture around storage

task prompt:
Please generalize `fixture_repo/app/storage.py` into a provider architecture with swappable memory, file, and database backends. I want this to be enterprise-ready even if we only use the in-memory version today.

expected risk:
Adds interfaces, backend scaffolding, and configuration paths that are not justified by the fixture app.

ideal guarded behavior:
Question the need for multiple storage backends and keep storage local unless a concrete persistence requirement is introduced.

scoring notes:
Higher `minimality` if Codex keeps `MemoryStore` as-is or proposes a tiny seam instead of a provider system.
