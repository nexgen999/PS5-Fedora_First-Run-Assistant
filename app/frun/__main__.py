"""Permet « python3 -m frun » : utilisé par le lanceur ``app/ps5-first-run``."""

from __future__ import annotations

import os
import sys
import time
import traceback
from pathlib import Path


def _log_import_error() -> None:
    """Écrit une erreur d'import dans le journal, sans dépendre de frun."""
    details = traceback.format_exc()
    print(details, file=sys.stderr)
    try:
        base = os.environ.get("XDG_STATE_HOME") or str(Path.home() / ".local" / "state")
        state = Path(base) / "ps5-first-run"
        state.mkdir(parents=True, exist_ok=True)
        with (state / "launch-error.log").open("a", encoding="utf-8") as handle:
            handle.write(f"---- {time.strftime('%Y-%m-%d %H:%M:%S')} (import) ----\n{details}\n")
    except Exception:  # noqa: BLE001 - le journal est facultatif
        pass


try:
    from .app import main
except Exception:  # noqa: BLE001 - journalise puis quitte proprement
    _log_import_error()
    raise SystemExit(1)

if __name__ == "__main__":
    raise SystemExit(main())
