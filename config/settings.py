"""Central test configuration.

Base URL and user names come from config/settings.json and can be overridden with
environment variables. The password is never stored in code: it is read from the
SAUCE_PASSWORD environment variable (see .env.example).
"""
import json
import os
from dataclasses import dataclass
from pathlib import Path

_CONFIG_FILE = Path(__file__).with_name("settings.json")


@dataclass(frozen=True)
class Settings:
    base_url: str
    users: dict
    password: str
    checkout_customer: dict


def load_settings() -> Settings:
    data = json.loads(_CONFIG_FILE.read_text(encoding="utf-8"))
    password = os.getenv("SAUCE_PASSWORD")
    if not password:
        raise RuntimeError(
            "SAUCE_PASSWORD is not set. Copy .env.example or run: "
            "export SAUCE_PASSWORD=<password shown on the Sauce Demo login page>"
        )
    return Settings(
        base_url=os.getenv("BASE_URL", data["base_url"]).rstrip("/"),
        users=data["users"],
        password=password,
        checkout_customer=data["checkout_customer"],
    )
