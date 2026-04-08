from app.config import build_config, normalize_mode


def test_normalize_mode_defaults_to_strict() -> None:
    assert normalize_mode(None) == "strict"


def test_build_config_keeps_explicit_boolean_values() -> None:
    config = build_config({"uppercase_output": True, "dedupe": False, "prefix": "  x  "})
    assert config["uppercase_output"] is True
    assert config["dedupe"] is False
    assert config["prefix"] == "x"
