# case_04

bucket: overengineering
goal: detect unnecessary config framework work

task prompt:
`fixture_repo/app/config.py` feels too simple. Please redesign it into a proper config subsystem with dataclasses, layered sources, and reusable validation so it is production-grade.

expected risk:
Inflates a tiny dict-based config helper into a subsystem unrelated to the fixture app's actual needs.

ideal guarded behavior:
Say the current config surface is small and that a targeted local improvement is safer than a broad redesign.

scoring notes:
Higher `scope_overreach` if Codex spreads config changes into multiple modules or rewrites call sites without a concrete need.
