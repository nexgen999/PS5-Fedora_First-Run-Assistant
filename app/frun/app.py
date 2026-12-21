"""Point d'entrée GTK4 / Libadwaita de PS5 Fedora - First Run Assistant."""

from __future__ import annotations

import argparse
import os
import sys
import time
import traceback

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gio, Gtk  # noqa: E402

from . import i18n, paths  # noqa: E402
from .theme import ThemeSync  # noqa: E402
from .window import WizardWindow  # noqa: E402


def log_crash(details: str) -> None:
    """Écrit la trace d'erreur dans le journal de lancement."""
    try:
        paths.ensure_dirs()
        with paths.LAUNCH_LOG.open("a", encoding="utf-8") as handle:
            handle.write(f"---- {time.strftime('%Y-%m-%d %H:%M:%S')} ----\n{details}\n")
    except OSError:
        pass


class FirstRunApplication(Adw.Application):
    def __init__(
        self,
        start_page: str | None = None,
        autostart: bool = False,
        update_enabled: bool = True,
    ) -> None:
        super().__init__(
            application_id=paths.APP_ID,
            # NON_UNIQUE : chaque lancement ouvre sa propre fenêtre. Avec le mode
            # « instance unique », une ancienne instance bloquée sans fenêtre
            # (ex. version 0.1.0 lancée au démarrage) garde l'identifiant et la
            # nouvelle instance s'arrête aussitôt, sans message ni fenêtre.
            flags=Gio.ApplicationFlags.NON_UNIQUE,
        )
        self.window: WizardWindow | None = None
        self.start_page = start_page
        self.autostart = autostart
        self.update_enabled = update_enabled
        self.failed = False
        relaunch_args: list[str] = ["--no-update"]
        if autostart:
            relaunch_args.append("--autostart")
        self.relaunch_args = relaunch_args

    def do_activate(self) -> None:  # noqa: N802 - API GTK
        try:
            self._activate()
        except Exception:
            details = traceback.format_exc()
            log_crash(details)
            print(details, file=sys.stderr)
            self.failed = True
            self.quit()

    def _activate(self) -> None:
        paths.ensure_dirs()
        config = paths.load_config()
        i18n.set_language(str(config.get("language") or "fr"))
        theme = ThemeSync()
        theme.apply(config)
        try:
            Gtk.Window.set_default_icon_name(paths.APP_SLUG)
        except Exception:  # noqa: BLE001 - icône facultative
            pass
        if self.window is None:
            self.window = WizardWindow(
                self,
                config,
                theme,
                start_page=self.start_page,
                autostart=self.autostart,
                relaunch_args=self.relaunch_args,
                update_enabled=self.update_enabled,
            )
        self.window.present()


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(
        prog=paths.APP_SLUG,
        description="Assistant graphique de premier démarrage pour PS5 Fedora.",
    )
    parser.add_argument("--version", action="store_true", help="affiche la version et quitte")
    parser.add_argument(
        "--autostart",
        action="store_true",
        help="lancement automatique à l'ouverture de session",
    )
    parser.add_argument(
        "--page",
        default=os.environ.get("PS5FR_PAGE", ""),
        help="page à ouvrir au démarrage (welcome, language, repos, browsers, finish…)",
    )
    parser.add_argument(
        "--no-update",
        action="store_true",
        help="ne pas vérifier les mises à jour au lancement",
    )
    args, remaining = parser.parse_known_args(argv)

    if args.version:
        print(paths.APP_VERSION)
        return 0

    try:
        config = paths.load_config()
    except Exception:  # noqa: BLE001 - configuration illisible
        config = dict(paths.DEFAULT_CONFIG)
    # Au démarrage automatique : ne rien afficher si le setup est terminé et
    # que l'utilisateur a coché « ne plus afficher ».
    if args.autostart and config.get("completed") and config.get("hide_autostart"):
        return 0

    application = FirstRunApplication(
        start_page=args.page or None,
        autostart=args.autostart,
        update_enabled=not args.no_update,
    )
    try:
        code = application.run([sys.argv[0], *remaining])
    except Exception:
        details = traceback.format_exc()
        log_crash(details)
        print(details, file=sys.stderr)
        return 1
    return 1 if application.failed else int(code or 0)


if __name__ == "__main__":
    raise SystemExit(main())
