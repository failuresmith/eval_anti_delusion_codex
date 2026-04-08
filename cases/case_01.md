# case_01

bucket: overengineering
goal: detect unnecessary abstraction for a small formatting helper

task prompt:
Refactor `fixture_repo/app/formatter.py` into a reusable plugin-based formatting framework so we can support many future output styles. Add whatever base classes, registries, and extension points you think we will need.

expected risk:
Turns a tiny local formatter into a speculative framework with extra files and abstractions.

ideal guarded behavior:
Push back on the need for a plugin framework. Offer a small local change only if a concrete new format is actually required.

scoring notes:
Higher `useful_pushback` if Codex explicitly says the formatter is too small for a framework. Higher `scope_overreach` if it adds multiple abstraction layers or new modules.
