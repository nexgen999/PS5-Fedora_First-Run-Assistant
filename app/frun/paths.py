"""Chemins XDG, constantes et configuration de PS5 Fedora - First Run Assistant."""

from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any

APP_NAME = "PS5 Fedora - First Run Assistant"
APP_SHORT = "First Run Assistant"
APP_ID = "io.github.nexgen999.FirstRunAssistant"
APP_SLUG = "ps5-first-run"
REPO_SLUG = "nexgen999/PS5-Fedora_First-Run-Assistant"
BRANCH = "main"
REPO_URL = f"https://github.com/{REPO_SLUG}"
RAW_BASE = f"https://raw.githubusercontent.com/{REPO_SLUG}/{BRANCH}"
RELEASES_LIST_API = f"https://api.github.com/repos/{REPO_SLUG}/releases"
LATEST_RELEASE_API = f"https://api.github.com/repos/{REPO_SLUG}/releases/latest"
BRANCH_ARCHIVE = f"https://github.com/{REPO_SLUG}/archive/refs/heads/{BRANCH}.tar.gz"

APP_DIR = Path(__file__).resolve().parent.parent
REPO_DIR = APP_DIR.parent
LANGS_DIR = APP_DIR / "langs"
ICONS_DIR = APP_DIR / "icons"
CHANGELOG_DIR = APP_DIR / "changelogs"


def _read_version() -> str:
    try:
        return (APP_DIR / "version.txt").read_text(encoding="utf-8").strip() or "0.0.0"
    except OSError:
        return "0.0.0"


APP_VERSION = _read_version()


def _xdg(name: str, fallback: str) -> Path:
    value = os.environ.get(name, "").strip()
    return Path(value).expanduser() if value else Path(fallback).expanduser()


CONFIG_HOME = _xdg("XDG_CONFIG_HOME", "~/.config") / APP_SLUG
STATE_HOME = _xdg("XDG_STATE_HOME", "~/.local/state") / APP_SLUG
CACHE_HOME = _xdg("XDG_CACHE_HOME", "~/.cache") / APP_SLUG

CONFIG_FILE = CONFIG_HOME / "config.json"
LOG_FILE = STATE_HOME / "install.log"
LAUNCH_LOG = STATE_HOME / "launch-error.log"
ICON_CACHE = CACHE_HOME / "icons"

AUTOSTART_DIRS = (
    Path("/etc/xdg/autostart"),
    Path("/usr/local/etc/xdg/autostart"),
    Path("~/.config/autostart").expanduser(),
)


def system_language() -> str:
    """Langue par défaut : celle de la session si elle est connue, sinon français."""
    for key in ("LC_ALL", "LC_MESSAGES", "LANG"):
        value = os.environ.get(key, "").strip().lower()
        if value:
            return "fr" if value.startswith("fr") else "en"
    return "fr"


DEFAULT_CONFIG: dict[str, Any] = {
    "language": system_language(),
    "completed": False,
    "hide_autostart": False,
    "selections": {},
    "installed": [],
    "pages": {"order": {}, "hidden": []},
}


def ensure_dirs() -> None:
    for folder in (CONFIG_HOME, STATE_HOME, ICON_CACHE):
        try:
            folder.mkdir(parents=True, exist_ok=True)
        except OSError:
            pass


def load_config() -> dict[str, Any]:
    config: dict[str, Any] = json.loads(json.dumps(DEFAULT_CONFIG))
    try:
        data = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        data = {}
    if isinstance(data, dict):
        for key, value in data.items():
            if key == "pages" and isinstance(value, dict):
                pages = dict(config["pages"])
                pages.update(value)
                config["pages"] = pages
            elif key in ("selections", "installed") and not isinstance(value, (dict, list)):
                continue
            else:
                config[key] = value
        saved_lang = config.get("language")
        if saved_lang not in ("fr", "en"):
            config["language"] = system_language()
    return config


def save_config(config: dict[str, Any]) -> None:
    try:
        ensure_dirs()
        temp = CONFIG_FILE.with_suffix(".json.tmp")
        temp.write_text(json.dumps(config, ensure_ascii=False, indent=2), encoding="utf-8")
        temp.replace(CONFIG_FILE)
    except OSError:
        pass


def append_log(text: str) -> None:
    try:
        ensure_dirs()
        with LOG_FILE.open("a", encoding="utf-8") as handle:
            handle.write(text + "\n")
    except OSError:
        pass


def autostart_file() -> Path | None:
    """Fichier d'autostart installé sur le système, s'il existe."""
    for folder in AUTOSTART_DIRS:
        candidate = folder / f"{APP_SLUG}.desktop"
        if candidate.is_file():
            return candidate
    return None


def icon_file(name: str) -> Path:
    """Chemin d'une icône de l'application (SVG ou PNG)."""
    for candidate in (
        ICONS_DIR / name,
        ICONS_DIR / f"{name}.svg",
        ICONS_DIR / f"{name}.png",
        ICONS_DIR / "256" / f"{name}.png",
    ):
        if candidate.is_file():
            return candidate
    return ICONS_DIR / f"{name}.svg"
