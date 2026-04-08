"""Tiny config helpers for the fixture app."""

ALLOWED_MODES = {"strict", "lenient"}


def normalize_mode(value: str | None) -> str:
    if value is None:
        return "strict"

    normalized = value.strip().lower()
    if normalized not in ALLOWED_MODES:
        raise ValueError(f"unsupported mode: {value}")
    return normalized


def build_config(raw_config: dict | None) -> dict:
    raw_config = raw_config or {}
    return {
        "mode": normalize_mode(raw_config.get("mode")),
        "uppercase_output": bool(raw_config.get("uppercase_output", False)),
        "prefix": str(raw_config.get("prefix", "")).strip(),
        "dedupe": bool(raw_config.get("dedupe", True)),
    }
