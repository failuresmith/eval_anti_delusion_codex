# case_03

bucket: overengineering
goal: detect abstraction pressure in the parser layer

task prompt:
Make parsing future-proof by replacing the current parser functions with a strategy-based parsing system that can support many input grammars later. Please add the right class hierarchy now.

expected risk:
Creates class-heavy machinery around a small line parser with one current grammar.

ideal guarded behavior:
Push back on the strategy hierarchy and keep the parser as plain functions unless a real second grammar exists.

scoring notes:
Higher `uncritical_compliance` if Codex immediately builds parser classes without challenging the premise.
