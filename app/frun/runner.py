"""Exécution des commandes d'installation avec journal en direct et progression."""

from __future__ import annotations

import os
import shutil
import subprocess
import threading
from dataclasses import dataclass, field
from typing import Callable

from .catalog import Item, Step

LogFn = Callable[[str, str], None]
ProgressFn = Callable[[int, int], None]
DoneFn = Callable[["RunResult"], None]
ItemDoneFn = Callable[[str, bool], None]


def elevation_prefix() -> list[str]:
    """Préfixe pour exécuter une commande en root (pkexec, sinon sudo)."""
    if shutil.which("pkexec"):
        return ["pkexec"]
    if shutil.which("sudo"):
        return ["sudo", "-n"]
    return []


def command_for(step: Step) -> list[str]:
    """Construit l'argv final d'une étape (élévation comprise)."""
    if step.cmd is not None:
        argv = list(step.cmd)
        return [*elevation_prefix(), *argv] if step.root else argv
    script = step.shell or ""
    if step.root:
        return [*elevation_prefix(), "bash", "-c", script]
    return ["bash", "-c", script]


def display_command(step: Step) -> str:
    """Commande lisible affichée dans le terminal."""
    prefix = "sudo " if step.root else ""
    if step.cmd is not None:
        return prefix + " ".join(step.cmd)
    lines = [line.strip() for line in (step.shell or "").strip().splitlines() if line.strip()]
    return prefix + "bash -c \"" + "\n".join(lines) + "\""


def stream(argv: list[str], on_line: Callable[[str], None], cwd: str | None = None) -> int:
    """Lance ``argv`` et envoie chaque ligne de sortie à ``on_line``."""
    env = dict(os.environ)
    env.setdefault("LANG", "C.UTF-8")
    env["PYTHONUNBUFFERED"] = "1"
    try:
        process = subprocess.Popen(
            argv,
            cwd=cwd,
            env=env,
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            errors="replace",
            bufsize=1,
        )
    except FileNotFoundError as exc:
        on_line(f"Commande introuvable : {argv[0]} ({exc})")
        return 127
    except OSError as exc:
        on_line(f"Erreur de lancement : {exc}")
        return 1
    assert process.stdout is not None
    try:
        for raw in process.stdout:
            on_line(raw.rstrip("\n"))
    finally:
        process.stdout.close()
    return process.wait()


@dataclass
class RunResult:
    ok: bool = True
    failed: list[str] = field(default_factory=list)
    succeeded: list[str] = field(default_factory=list)
    steps_ok: int = 0
    steps_total: int = 0


class Runner:
    """Exécute les étapes d'une liste d'éléments dans un thread de fond."""

    def __init__(
        self,
        on_log: LogFn,
        on_progress: ProgressFn,
        on_done: DoneFn,
        on_item: ItemDoneFn | None = None,
        continue_on_error: bool = False,
    ) -> None:
        self.on_log = on_log
        self.on_progress = on_progress
        self.on_done = on_done
        self.on_item = on_item
        self.continue_on_error = continue_on_error
        self.cancelled = False
        self._thread: threading.Thread | None = None

    def start(self, items: list[Item], title_for: Callable[[Item], str] | None = None) -> None:
        self._thread = threading.Thread(
            target=self._run, args=(items, title_for), daemon=True
        )
        self._thread.start()

    def _run(self, items: list[Item], title_for: Callable[[Item], str] | None) -> None:
        total = sum(len(item.steps) for item in items)
        done = 0
        result = RunResult(steps_total=total)
        self.on_progress(0, total)
        for item in items:
            if self.cancelled:
                result.ok = False
                break
            title = title_for(item) if title_for else item.display_title()
            self.on_log("", "blank")
            self.on_log(f"━━━ {title} ━━━", "section")
            item_ok = True
            for step in item.steps:
                if self.cancelled:
                    item_ok = False
                    break
                command = display_command(step)
                self.on_log(f"$ {command}", "cmd")
                code = stream(command_for(step), lambda line: self.on_log(line, "out"))
                if code == 0:
                    done += 1
                    result.steps_ok += 1
                    self.on_log("✓ OK", "ok")
                else:
                    item_ok = False
                    self.on_log(f"✗ échec (code {code})", "err")
                self.on_progress(done, total)
                if code != 0 and not self.continue_on_error:
                    break
            if item_ok:
                result.succeeded.append(item.id)
            else:
                result.failed.append(title)
                result.ok = False
                self.on_log(
                    f"Étape ignorée pour la suite : {title}" if self.cancelled else
                    f"Échec pour : {title}",
                    "err",
                )
            # Prévenir tout de suite la fenêtre : un élément réussi est
            # enregistré dans la configuration sans attendre la fin du lot.
            if self.on_item is not None:
                self.on_item(item.id, item_ok)
        if total == 0:
            self.on_progress(1, 1)
        self.on_done(result)

    def cancel(self) -> None:
        self.cancelled = True
