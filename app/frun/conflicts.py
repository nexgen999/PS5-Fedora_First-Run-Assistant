"""Détection des conflits avant de lancer une installation.

Trois contrôles :
- port déjà utilisé par un autre programme ;
- conteneur Docker/Podman qui existe déjà (et que le script ne recrée pas) ;
- Docker et Podman installés ensemble.
"""

from __future__ import annotations

import re
import shutil
import subprocess
from dataclasses import dataclass

from .catalog import Item

# Ports web courants : on ne signale un port que s'il est cité par l'élément.
_PORT_PATTERNS = (
    re.compile(r"(?:^|\s)(?:-p|--publish)[ =](\d{2,5})(?::\d+)?/"),
    re.compile(r"(?:^|\s)(?:-p|--publish)[ =](\d{2,5})(?::\d+)?(?:\s|$)"),
    re.compile(r"(?:localhost|127\.0\.0\.1):(\d{2,5})"),
    re.compile(r"\bport\s+(\d{2,5})\b", re.IGNORECASE),
    re.compile(r"--port[= ](\d{2,5})"),
)
_NAME_RE = re.compile(r"\b(?:docker|podman)\s+run\b[^\n]*?--name[= ]([A-Za-z0-9_.-]+)")


@dataclass(frozen=True)
class Conflict:
    kind: str  # "port", "container" ou "engines"
    detail: str
    data: str = ""


def item_ports(item: Item) -> list[int]:
    """Ports explicitement déclarés par l'élément, puis lus dans ses commandes."""
    ports: set[int] = set(getattr(item, "ports", ()) or ())
    for step in item.steps:
        text = step.shell or ""
        if step.cmd:
            text += " " + " ".join(step.cmd)
        for pattern in _PORT_PATTERNS:
            for match in pattern.finditer(text):
                port = int(match.group(1))
                if 1024 <= port <= 65535:
                    ports.add(port)
    return sorted(ports)


def item_containers(item: Item) -> list[str]:
    """Noms de conteneurs créés par l'élément (``docker run --name`` / ``podman``)."""
    names: list[str] = []
    for step in item.steps:
        text = step.shell or ""
        if step.cmd:
            text += " " + " ".join(step.cmd)
        for match in _NAME_RE.finditer(text):
            name = match.group(1)
            if name in names:
                continue
            # Un script qui supprime le conteneur avant de le recréer n'entre
            # pas en conflit : il remplace l'ancien conteneur.
            remainder = text[match.end():]
            if re.search(rf"rm\s+-f\s+{re.escape(name)}\b", text[: match.start()] + remainder):
                continue
            names.append(name)
    return names


def listening_ports() -> set[int] | None:
    """Ports TCP en écoute sur la machine, ou ``None`` si non vérifiable."""
    if not shutil.which("ss"):
        return None
    try:
        result = subprocess.run(
            ["ss", "-ltnH"], capture_output=True, text=True, timeout=4, check=False
        )
    except (OSError, subprocess.SubprocessError):
        return None
    ports: set[int] = set()
    for line in result.stdout.splitlines():
        fields = line.split()
        if len(fields) < 4:
            continue
        local = fields[3]
        match = re.search(r":(\d+)$", local)
        if match:
            ports.add(int(match.group(1)))
    return ports


def existing_containers() -> set[str]:
    """Noms des conteneurs Docker et Podman présents sur la machine."""
    names: set[str] = set()
    for engine in ("podman", "docker"):
        if not shutil.which(engine):
            continue
        try:
            result = subprocess.run(
                [engine, "ps", "-a", "--format", "{{.Names}}"],
                capture_output=True,
                text=True,
                timeout=4,
                check=False,
            )
        except (OSError, subprocess.SubprocessError):
            continue
        for line in result.stdout.splitlines():
            line = line.strip()
            if line:
                names.add(line)
    return names


def engines_installed() -> tuple[bool, bool]:
    return bool(shutil.which("docker")), bool(shutil.which("podman"))


def detect(items: list[Item]) -> list[Conflict]:
    """Liste les conflits probables pour les éléments choisis."""
    conflicts: list[Conflict] = []
    busy = listening_ports()
    if busy is not None:
        seen_ports: set[int] = set()
        for item in items:
            for port in item_ports(item):
                if port in busy and port not in seen_ports:
                    seen_ports.add(port)
                    conflicts.append(Conflict("port", str(port), item.display_title()))
    containers = existing_containers()
    if containers:
        seen_names: set[str] = set()
        for item in items:
            for name in item_containers(item):
                if name in containers and name not in seen_names:
                    seen_names.add(name)
                    conflicts.append(Conflict("container", name, item.display_title()))
    docker, podman = engines_installed()
    if docker and podman:
        conflicts.append(Conflict("engines", ""))
    return conflicts
