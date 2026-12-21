"""Permet « python3 -m frun » : utilisé par le lanceur ``app/ps5-first-run``."""

from __future__ import annotations

from .app import main

if __name__ == "__main__":
    raise SystemExit(main())
