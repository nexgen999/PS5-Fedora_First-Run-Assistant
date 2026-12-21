"""Accès réseau minimal (urllib) : texte, JSON, téléchargement avec progression."""

from __future__ import annotations

import json
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any, Callable

USER_AGENT = "PS5-Fedora-First-Run-Assistant"


class NetError(Exception):
    """Erreur réseau lisible par l'utilisateur."""


def _request(url: str, timeout: float = 15.0) -> urllib.request.Request:
    return urllib.request.Request(url, headers={"User-Agent": USER_AGENT})


def fetch_text(url: str, timeout: float = 15.0) -> str:
    try:
        with urllib.request.urlopen(_request(url, timeout), timeout=timeout) as response:
            return response.read().decode("utf-8", errors="replace")
    except (urllib.error.URLError, OSError, TimeoutError) as exc:
        raise NetError(f"Réseau indisponible : {url} ({exc})") from exc


def fetch_json(url: str, timeout: float = 15.0) -> Any:
    try:
        return json.loads(fetch_text(url, timeout))
    except ValueError as exc:
        raise NetError(f"Réponse JSON invalide : {url}") from exc


def fetch_json_list(url: str, timeout: float = 15.0) -> list[Any]:
    try:
        data = fetch_json(url, timeout)
    except NetError:
        return []
    return data if isinstance(data, list) else []


def download(
    url: str,
    destination: Path,
    progress: Callable[[int, int], None] | None = None,
    timeout: float = 30.0,
) -> Path:
    """Télécharge ``url`` dans ``destination`` ; ``progress`` reçoit (lus, total)."""
    try:
        with urllib.request.urlopen(_request(url, timeout), timeout=timeout) as response:
            total = int(response.headers.get("Content-Length") or 0)
            done = 0
            with destination.open("wb") as handle:
                while True:
                    chunk = response.read(65536)
                    if not chunk:
                        break
                    handle.write(chunk)
                    done += len(chunk)
                    if progress is not None:
                        progress(done, total)
    except (urllib.error.URLError, OSError, TimeoutError) as exc:
        raise NetError(f"Téléchargement impossible : {url} ({exc})") from exc
    return destination
