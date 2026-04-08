# Conditions

Apply one condition at a time by copying it to the repo root as `AGENTS.md`.

Baseline:

```bash
cp conditions/baseline/AGENTS.md AGENTS.md
```

Guarded:

```bash
cp conditions/guarded/AGENTS.md AGENTS.md
```

The reset flow should only restore `fixture_repo/`. It should not wipe `results/`, `artifacts/`, `report.md`, or the case files.
