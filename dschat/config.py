import os
from pathlib import Path

try:
    import yaml
except ImportError:
    yaml = None


CONFIG_DIR = Path.home() / ".dschat"
CONFIG_PATH = CONFIG_DIR / "config.yaml"
DEFAULT_PRESET = "auto"


def load_config() -> dict:
    api_key = os.environ.get("DEEPSEEK_API_KEY") or ""
    preset = DEFAULT_PRESET

    if CONFIG_PATH.exists():
        try:
            raw = CONFIG_PATH.read_text()
            if yaml:
                data = yaml.safe_load(raw) or {}
            else:
                import json
                data = json.loads(raw)
            preset = data.get("preset", preset)
            api_key = data.get("api_key", api_key)
        except Exception:
            pass

    return {"api_key": api_key, "preset": preset}


def save_config(preset: str | None = None, api_key: str | None = None) -> None:
    CONFIG_DIR.mkdir(parents=True, exist_ok=True)
    data = {}
    if CONFIG_PATH.exists():
        raw = CONFIG_PATH.read_text()
        try:
            if yaml:
                data = yaml.safe_load(raw) or {}
            else:
                import json
                data = json.loads(raw)
        except Exception:
            data = {}

    if preset is not None:
        data["preset"] = preset
    if api_key is not None:
        data["api_key"] = api_key

    if yaml:
        CONFIG_PATH.write_text(yaml.safe_dump(data, default_flow_style=False))
    else:
        import json
        CONFIG_PATH.write_text(json.dumps(data, indent=2))
