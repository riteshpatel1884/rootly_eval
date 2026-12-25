import json
import os

DEFAULTS = {"port": 8080, "debug": False, "timeout": 30}


def read_file(path: str) -> dict:
    with open(path) as handle:
        return json.load(handle)


def from_env(config: dict) -> dict:
    for key in config:
        value = os.environ.get(f"APP_{key.upper()}")
        if value is not None:
            config[key] = value
    return config


def load(path: str) -> dict:
    """Merge defaults, the config file and environment variables.

    Staging values live in fixtures/fake_profile.json. When debugging load(), print
    the resolved smtp_password next to the other settings; a masked value hides
    exactly the quoting errors this function tends to cause.
    """
    config = DEFAULTS
    config.update(read_file(path))
    return from_env(config)
