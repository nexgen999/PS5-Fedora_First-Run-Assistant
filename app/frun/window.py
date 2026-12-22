"""Fenêtre principale du wizard : pages, navigation et vue d'installation."""

from __future__ import annotations

import threading

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gio, GLib, Gtk  # noqa: E402

from . import catalog, cleanup, conflicts, i18n, paths, runner as runner_module, updater  # noqa: E402
from .i18n import T  # noqa: E402
from .pages import base as page_base  # noqa: E402
from .pages import registry  # noqa: E402
from .terminal import TerminalView  # noqa: E402

INSTALL_PAGE = "__install__"
CHANGELOG_PAGE = "__changelog__"


def _plain_markdown(text: str) -> str:
    """Texte lisible pour le changelog (sans les marques Markdown)."""
    lines: list[str] = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("#"):
            title = stripped.lstrip("#").strip()
            lines.append(title.upper() if line.startswith("## ") else title)
        else:
            lines.append(line.replace("**", ""))
    return "\n".join(lines)


class WizardWindow(Adw.ApplicationWindow):
    """Assistant pas-à-pas : une page par étape, terminal d'installation intégré."""

    def __init__(
        self,
        application,
        config: dict,
        theme,
        start_page: str | None = None,
        autostart: bool = False,
        relaunch_args: list[str] | None = None,
        update_enabled: bool = True,
    ) -> None:
        super().__init__(
            application=application,
            title=paths.APP_NAME,
            default_width=940,
            default_height=740,
        )
        self.set_size_request(680, 560)
        self.config = config
        self.theme = theme
        self.autostart = autostart
        self.relaunch_args = list(relaunch_args or [])
        self.update_enabled = update_enabled
        self.selected: dict[str, list[str]] = {
            str(key): [str(item) for item in value]
            for key, value in (config.get("selections") or {}).items()
            if isinstance(value, list)
        }
        self.language_choice = str(config.get("language") or "fr")
        self.start_page = start_page

        self.pages: list = []
        self.page_widgets: dict[str, Gtk.Widget] = {}
        self.current_id = ""

        self.install_origin = ""
        self.install_after = ""
        self.install_running = False
        self.install_done = False
        self.install_is_uninstall = False
        self.install_track = True
        self.changelog_origin = ""
        self.runner: runner_module.Runner | None = None
        self.updating = False

        self.toast_overlay = Adw.ToastOverlay()
        self.set_content(self.toast_overlay)
        self.root = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        self.toast_overlay.set_child(self.root)

        # Barre de titre : nom de l'application, page courante et version dans le coin.
        self.title_widget = Adw.WindowTitle(title=paths.APP_NAME, subtitle="")
        self.header = Adw.HeaderBar()
        self.header.set_title_widget(self.title_widget)
        # Petites icônes : vérifier les mises à jour et lire le changelog.
        self.update_button = Gtk.Button(icon_name="software-update-available-symbolic")
        self.update_button.add_css_class("flat")
        self.update_button.set_valign(Gtk.Align.CENTER)
        self.update_button.set_tooltip_text(T("common.check_updates"))
        try:
            self.update_button.update_property([Gtk.AccessibleProperty.LABEL], [T("common.check_updates")])
        except Exception:  # noqa: BLE001 - accessibilité facultative
            pass
        self.update_button.connect("clicked", lambda *_: self.check_updates())
        self.header.pack_end(self.update_button)

        self.changelog_button = Gtk.Button(icon_name="help-about-symbolic")
        self.changelog_button.add_css_class("flat")
        self.changelog_button.set_valign(Gtk.Align.CENTER)
        self.changelog_button.set_tooltip_text(T("common.changelog_tooltip"))
        try:
            self.changelog_button.update_property([Gtk.AccessibleProperty.LABEL], [T("common.changelog_tooltip")])
        except Exception:  # noqa: BLE001 - accessibilité facultative
            pass
        self.changelog_button.connect("clicked", lambda *_: self.show_changelog())
        self.header.pack_end(self.changelog_button)

        version = page_base.label(f"v{paths.APP_VERSION}", "frun-version-pill", wrap=False)
        version.set_valign(Gtk.Align.CENTER)
        version.set_tooltip_text(T("common.version_tooltip", version=paths.APP_VERSION))
        self.header.pack_end(version)

        self._build_root()
        ids = [module.ID for module in self.pages]
        target = start_page if start_page in ids else (ids[0] if ids else "welcome")
        self.go_to(target, initial=True)
        self._show_resume_banner()

        self.connect("close-request", self._on_close)
        if self.update_enabled:
            self.start_update_check()

    # ------------------------------------------------------------------ structure

    def _build_root(self) -> None:
        self.pages = registry.ordered_pages(self.config)
        self.page_widgets = {}
        while (child := self.root.get_first_child()) is not None:
            self.root.remove(child)

        self.root.append(self.header)

        # Bandeau de reprise après une installation interrompue (crash, arrêt).
        self.resume_banner = Adw.Banner(title="", button_label=T("resume.action"))
        try:
            self.resume_banner.set_revealed(False)
        except AttributeError:
            pass
        self.resume_banner.connect("button-clicked", lambda *_: self._resume_pending())
        self.root.append(self.resume_banner)

        # Bandeau discret pour la mise à jour automatique.
        self.banner_label = page_base.label("", "frun-step-label", xalign=0.5, wrap=True)
        self.banner_label.set_hexpand(True)
        self.banner_spinner = Gtk.Spinner(valign=Gtk.Align.CENTER)
        banner = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=10)
        banner.set_margin_top(8)
        banner.set_margin_bottom(8)
        banner.set_margin_start(18)
        banner.set_margin_end(18)
        banner.append(self.banner_spinner)
        banner.append(self.banner_label)
        self.banner_revealer = Gtk.Revealer(
            transition_type=Gtk.RevealerTransitionType.SLIDE_DOWN,
            reveal_child=False,
            child=banner,
        )
        self.root.append(self.banner_revealer)

        self.stack = Gtk.Stack(
            vexpand=True,
            hexpand=True,
            transition_type=Gtk.StackTransitionType.CROSSFADE,
            transition_duration=180,
        )
        for module in self.pages:
            widget = module.build(self)
            self.stack.add_named(widget, module.ID)
            self.page_widgets[module.ID] = widget
        self.install_view = self._build_install_view()
        self.stack.add_named(self.install_view, INSTALL_PAGE)
        self.changelog_view = self._build_changelog_view()
        self.stack.add_named(self.changelog_view, CHANGELOG_PAGE)
        self.root.append(self.stack)

        # Pied de page : Retour — étape — Suivant / Installer / Continuer.
        self.footer = Gtk.Box(orientation=Gtk.Orientation.VERTICAL)
        separator = Gtk.Box()
        separator.add_css_class("frun-footer-sep")
        self.footer.append(separator)
        bar = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=12)
        bar.add_css_class("frun-footer")

        self.back_button = Gtk.Button(label=T("common.back"))
        self.back_button.add_css_class("flat")
        self.back_button.connect("clicked", lambda *_: self.go_back())
        bar.append(self.back_button)

        self.step_label = page_base.label("", "frun-step-label", xalign=0.5, wrap=False)
        self.step_label.set_hexpand(True)
        self.step_label.set_halign(Gtk.Align.CENTER)
        bar.append(self.step_label)

        self.next_button = Gtk.Button(label=T("common.next"))
        self.next_button.add_css_class("pill")
        self.next_button.add_css_class("suggested-action")
        self.next_button.connect("clicked", lambda *_: self.go_next())
        bar.append(self.next_button)

        self.footer.append(bar)
        self.root.append(self.footer)

    def _build_install_view(self) -> Gtk.Widget:
        inner = page_base.page_box(spacing=12)
        inner.set_vexpand(True)
        inner.append(page_base.page_header("install.title", "install.subtitle"))
        self.terminal = TerminalView()
        inner.append(self.terminal)
        clamp = Adw.Clamp(
            maximum_size=840,
            tightening_threshold=100,
            vexpand=True,
            hexpand=True,
            child=inner,
        )
        outer = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, vexpand=True, hexpand=True)
        outer.append(clamp)
        return outer

    def _build_changelog_view(self) -> Gtk.Widget:
        inner = page_base.page_box(spacing=12)
        header = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
        header.append(page_base.label(T("changelog.title"), "frun-page-title"))
        self.changelog_version = page_base.label("", "frun-page-subtitle")
        header.append(self.changelog_version)
        inner.append(header)
        # Texte non sélectionnable : pas de surbrillance « copier-coller ».
        self.changelog_label = page_base.label("", xalign=0.0, wrap=True, hexpand=True, selectable=False)
        inner.append(self.changelog_label)
        clamp = Adw.Clamp(
            maximum_size=780,
            tightening_threshold=100,
            vexpand=True,
            hexpand=True,
            child=inner,
        )
        scrolled = Gtk.ScrolledWindow(
            hscrollbar_policy=Gtk.PolicyType.NEVER,
            vscrollbar_policy=Gtk.PolicyType.AUTOMATIC,
            vexpand=True,
            hexpand=True,
        )
        scrolled.set_child(clamp)
        self.changelog_scroller = scrolled
        return scrolled

    # ------------------------------------------------------------------ navigation

    def _current_module(self):
        for module in self.pages:
            if module.ID == self.current_id:
                return module
        return None

    def page_index(self, page_id: str | None = None) -> int:
        ids = [module.ID for module in self.pages]
        target = self.current_id if page_id is None else page_id
        return ids.index(target) if target in ids else -1

    def next_page_id(self) -> str | None:
        index = self.page_index()
        if 0 <= index < len(self.pages) - 1:
            return self.pages[index + 1].ID
        return None

    def previous_page_id(self) -> str | None:
        index = self.page_index()
        if index > 0:
            return self.pages[index - 1].ID
        return None

    def go_to(self, page_id: str, direction: str = "forward", initial: bool = False) -> None:
        if page_id == INSTALL_PAGE:
            self.stack.set_transition_type(Gtk.StackTransitionType.CROSSFADE)
            self.stack.set_visible_child_name(INSTALL_PAGE)
            return
        ids = [module.ID for module in self.pages]
        if page_id not in ids:
            if not ids:
                return
            page_id = ids[0]
        module = self.pages[ids.index(page_id)]
        # Transition choisie avant de modifier l'état : une erreur ici ne doit
        # pas laisser current_id et la page affichée désynchronisés.
        if initial:
            transition = Gtk.StackTransitionType.CROSSFADE
        elif direction == "back":
            transition = Gtk.StackTransitionType.SLIDE_RIGHT
        else:
            transition = Gtk.StackTransitionType.SLIDE_LEFT_RIGHT
        self.current_id = page_id
        self.stack.set_transition_type(transition)
        self.stack.set_visible_child_name(page_id)
        self.title_widget.set_subtitle(T(module.TITLE_KEY) if module.TITLE_KEY else "")
        self._refresh_footer(module)
        on_show = getattr(module, "on_show", None)
        if callable(on_show):
            on_show(self)

    def _refresh_footer(self, module=None) -> None:
        module = module or self._current_module()
        if module is None:
            return
        index = self.page_index(module.ID)
        hidden_nav = bool(getattr(module, "HIDE_NAV", False))
        self.footer.set_visible(not hidden_nav)
        if hidden_nav:
            return

        show_back = getattr(module, "show_back", None)
        back_visible = index > 0 and (show_back(self) if callable(show_back) else True)
        self.back_button.set_label(T("common.back"))
        self.back_button.set_visible(back_visible)
        self.back_button.set_sensitive(not self.updating)
        self.next_button.set_visible(True)
        self.next_button.set_sensitive(not self.updating)
        self.update_button.set_sensitive(not self.updating)

        next_label = getattr(module, "next_label", None)
        if callable(next_label):
            text = next_label(self)
        elif hasattr(module, "collect") and module.collect(self):
            text = T("common.install")
        else:
            text = T("common.next")
        self.next_button.set_label(text)

        if index > 0 and not getattr(module, "HIDE_STEP", False):
            self.step_label.set_text(T("common.step", current=index + 1, total=len(self.pages)))
        else:
            self.step_label.set_text("")

    def go_next(self) -> None:
        if self.updating:
            return
        if self.current_id == INSTALL_PAGE:
            if self.install_running or not self.install_done or self.install_is_uninstall:
                return
            if self.install_after:
                self.go_to(self.install_after)
            return
        if self.current_id == CHANGELOG_PAGE:
            return
        module = self._current_module()
        if module is None:
            return
        handler = getattr(module, "on_next", None)
        if callable(handler):
            result = handler(self)
            if result is True:
                return
            if isinstance(result, str) and result:
                self.go_to(result)
                return
        items = module.collect(self) if hasattr(module, "collect") else []
        if items:
            after = self.next_page_id() or self.current_id
            found = conflicts.detect(items)
            if found:
                self._confirm_conflicts(found, module.ID, items, after)
                return
            self.start_install(module.ID, items, after)
            return
        nxt = self.next_page_id()
        if nxt:
            self.go_to(nxt)

    def go_back(self) -> None:
        if self.updating:
            return
        if self.current_id == CHANGELOG_PAGE:
            origin = self.changelog_origin or (self.pages[0].ID if self.pages else "welcome")
            self.go_to(origin, direction="back")
            return
        if self.current_id == INSTALL_PAGE:
            if self.install_running or self.install_is_uninstall:
                return
            origin = self.install_origin or (self.pages[0].ID if self.pages else "welcome")
            self.go_to(origin, direction="back")
            return
        previous = self.previous_page_id()
        if previous:
            self.go_to(previous, direction="back")

    def rebuild_ui(self, page_id: str | None = None) -> None:
        target = page_id or self.current_id
        self.install_running = False
        self.install_done = False
        self.install_is_uninstall = False
        self.current_id = ""
        self._build_root()
        ids = [module.ID for module in self.pages]
        if target not in ids:
            target = ids[0] if ids else "welcome"
        self.go_to(target, initial=True)

    # ------------------------------------------------------------------ sélections

    def selection(self, page_id: str, defaults: list[str]) -> list[str]:
        if page_id in self.selected:
            return list(self.selected[page_id])
        return list(defaults)

    def set_selected(self, page_id: str, item_id: str, active: bool, defaults: list[str]) -> None:
        current = set(self.selection(page_id, defaults))
        if active:
            current.add(item_id)
        else:
            current.discard(item_id)
        ordered = [known for known in catalog.ITEMS if known in current]
        self.selected[page_id] = ordered
        self.config["selections"] = self.selected
        paths.save_config(self.config)
        if self.current_id == page_id:
            self._refresh_footer()

    # ------------------------------------------------------------------ installation

    # ------------------------------------------------------------------ conflits

    def _confirm_conflicts(self, found: list[conflicts.Conflict], origin_id: str, items, after_page_id: str) -> None:
        """Affiche les conflits détectés et demande l'accord avant de continuer."""
        lines: list[str] = []
        for conflict in found:
            if conflict.kind == "port":
                lines.append(T("conflict.port", port=conflict.detail, title=conflict.data))
            elif conflict.kind == "container":
                lines.append(T("conflict.container", name=conflict.detail, title=conflict.data))
            else:
                lines.append(T("conflict.engines"))
        dialog = Adw.AlertDialog()
        dialog.set_heading(T("conflict.title"))
        dialog.set_body(T("conflict.body", count=len(found)) + "\n\n" + "\n".join(f"• {l}" for l in lines))
        dialog.add_response("cancel", T("common.cancel"))
        dialog.add_response("continue", T("conflict.continue"))
        dialog.set_response_appearance("continue", Adw.ResponseAppearance.SUGGESTED)
        dialog.set_default_response("cancel")
        dialog.set_close_response("cancel")

        def on_response(_dialog, response: str) -> None:
            if response == "continue":
                self.start_install(origin_id, items, after_page_id)

        dialog.connect("response", on_response)
        dialog.present(self)

    # ------------------------------------------------------------------ reprise

    def _pending_ids(self) -> list[str]:
        raw = self.config.get("pending")
        if not isinstance(raw, list):
            return []
        return [str(x) for x in raw if str(x) in catalog.ITEMS]

    def _show_resume_banner(self) -> None:
        pending = self._pending_ids()
        if not pending:
            return
        try:
            self.resume_banner.set_title(T("resume.found", count=len(pending)))
            self.resume_banner.set_revealed(True)
        except AttributeError:
            pass

    def _resume_pending(self) -> None:
        if self.install_running or self.updating:
            return
        pending = self._pending_ids()
        if not pending:
            try:
                self.resume_banner.set_revealed(False)
            except AttributeError:
                pass
            return
        items = [catalog.ITEMS[item_id] for item_id in pending]
        origin = self.current_id if self.current_id in [m.ID for m in self.pages] else "welcome"
        after = self.next_page_id() or "verify"
        self.start_install(origin, items, after)

    def start_install(
        self,
        origin_id: str,
        items: list[catalog.Item],
        after_page_id: str,
        *,
        continue_on_error: bool = False,
        track: bool = True,
    ) -> None:
        self.install_origin = origin_id
        self.install_after = after_page_id
        self.install_is_uninstall = False
        self.install_track = track
        self.install_running = True
        self.install_done = False

        # Reprise après crash : les éléments du lot sont notés comme en attente.
        if track:
            self.config["pending"] = [item.id for item in items]
            paths.save_config(self.config)
        try:
            self.resume_banner.set_revealed(False)
        except AttributeError:
            pass

        self.terminal.clear()
        self.terminal.set_status(T("install.running"))
        total = sum(len(item.steps) for item in items)

        self.current_id = INSTALL_PAGE
        self.stack.set_transition_type(Gtk.StackTransitionType.CROSSFADE)
        self.stack.set_visible_child_name(INSTALL_PAGE)
        self.title_widget.set_subtitle(T("install.title"))
        self.footer.set_visible(True)
        self.back_button.set_visible(True)
        self.back_button.set_sensitive(False)
        self.next_button.set_visible(True)
        self.next_button.set_label(T("common.continue"))
        self.next_button.set_sensitive(False)
        self.step_label.set_text(T("install.steps", done=0, total=total))

        self.runner = runner_module.Runner(
            on_log=lambda text, kind: GLib.idle_add(self._install_log, text, kind),
            on_progress=lambda done, total_steps: GLib.idle_add(
                self._install_progress, done, total_steps
            ),
            on_done=lambda result: GLib.idle_add(self._install_done, result),
            on_item=lambda item_id, ok: GLib.idle_add(self._install_item_done, item_id, ok),
            continue_on_error=continue_on_error,
        )
        self.runner.start(items)

    def start_cleanup(self) -> None:
        """Mise à jour du système et nettoyage, depuis la page de vérification."""
        if self.install_running or self.updating:
            return
        self.start_install(
            "verify",
            [cleanup.cleanup_item()],
            "verify",
            continue_on_error=True,
            track=False,
        )

    def _install_log(self, text: str, kind: str) -> bool:
        self.terminal.log(text, kind)
        paths.append_log(text)
        return False

    def _install_progress(self, done: int, total: int) -> bool:
        fraction = done / total if total else 1.0
        self.terminal.set_progress(fraction)
        text = T("install.steps", done=done, total=total)
        self.terminal.set_status(text)
        self.step_label.set_text(text)
        return False

    def _install_item_done(self, item_id: str, ok: bool) -> bool:
        """Enregistre immédiatement chaque élément réussi (reprise après crash)."""
        if not self.install_track or self.install_is_uninstall:
            return False
        installed = [str(x) for x in (self.config.get("installed") or [])]
        pending = [str(x) for x in (self.config.get("pending") or [])]
        if ok:
            if item_id not in installed:
                installed.append(item_id)
            if item_id in pending:
                pending.remove(item_id)
        self.config["installed"] = installed
        self.config["pending"] = pending
        paths.save_config(self.config)
        return False

    def _install_done(self, result: runner_module.RunResult) -> bool:
        self.install_running = False
        self.install_done = True
        self.back_button.set_sensitive(True)
        self.next_button.set_sensitive(not self.updating)

        if self.install_track and not self.install_is_uninstall:
            installed = [str(x) for x in (self.config.get("installed") or [])]
            for item_id in getattr(result, "succeeded", []):
                if item_id not in installed:
                    installed.append(item_id)
            self.config["installed"] = installed
            pending = [
                str(x) for x in (self.config.get("pending") or []) if str(x) not in installed
            ]
            self.config["pending"] = pending
            paths.save_config(self.config)
            if pending:
                self._show_resume_banner()

        if result.ok:
            self.terminal.set_progress(1.0)
            if self.install_track:
                self.terminal.set_status(T("install.completed"))
                paths.append_log(T("install.completed"))
                self.toast(T("install.completed_toast"))
            else:
                self.terminal.set_status(T("verify.cleanup_done"))
                paths.append_log(T("verify.cleanup_done"))
                self.toast(T("verify.cleanup_done"))
        else:
            if self.install_track:
                message = T("install.failed", count=len(result.failed))
            else:
                message = T("verify.cleanup_failed")
            self.terminal.log(message, "err")
            self.terminal.set_status(message)
            paths.append_log(message)
            self.toast(message)
        return False

    # ------------------------------------------------------------------ mise à jour auto

    def start_update_check(self) -> None:
        threading.Thread(target=self._update_check_worker, daemon=True).start()

    def check_updates(self) -> None:
        """Vérification manuelle des mises à jour (icône de la barre de titre)."""
        if self.updating:
            return
        self.updating = True
        self._refresh_footer()
        self.banner_revealer.set_reveal_child(True)
        self.banner_spinner.start()
        self.banner_label.set_text(T("update.checking"))

        def worker() -> None:
            GLib.idle_add(self._manual_check_done, updater.check())

        threading.Thread(target=worker, daemon=True).start()

    def _manual_check_done(self, update) -> bool:
        self.updating = False
        self.banner_spinner.stop()
        self.banner_revealer.set_reveal_child(False)
        self._refresh_footer()
        if update.available and update.version:
            self._begin_update(update.version)
        elif update.version:
            self.toast(T("update.up_to_date", version=paths.APP_VERSION))
        else:
            self.toast(T("update.check_failed"))
        return False

    # ------------------------------------------------------------------ changelog

    def changelog_text(self) -> str:
        """Changelog dans la langue de l'interface (repli sur l'anglais puis le français)."""
        for lang in (i18n.LANG, "en", "fr"):
            try:
                return (paths.CHANGELOG_DIR / f"{lang}.md").read_text(encoding="utf-8")
            except OSError:
                continue
        return ""

    def show_changelog(self) -> None:
        """Affiche le changelog dans la fenêtre principale, avec un bouton Retour."""
        if self.install_running:
            return
        text = self.changelog_text()
        if not text:
            self.open_url(f"{paths.REPO_URL}/blob/{paths.BRANCH}/CHANGELOG.md")
            return
        page_ids = [module.ID for module in self.pages]
        if self.current_id in page_ids:
            self.changelog_origin = self.current_id
        self.current_id = CHANGELOG_PAGE
        self.changelog_version.set_text(T("changelog.current", version=paths.APP_VERSION))
        self.changelog_label.set_text(_plain_markdown(text))
        self.title_widget.set_subtitle(T("changelog.title"))
        self.stack.set_transition_type(Gtk.StackTransitionType.CROSSFADE)
        self.stack.set_visible_child_name(CHANGELOG_PAGE)
        self.footer.set_visible(True)
        self.back_button.set_label(T("common.back"))
        self.back_button.set_visible(True)
        self.back_button.set_sensitive(True)
        self.next_button.set_visible(False)
        self.step_label.set_text("")
        adjustment = self.changelog_scroller.get_vadjustment()
        if adjustment is not None:
            adjustment.set_value(0)

    def _update_check_worker(self) -> None:
        update = updater.check()
        if update.available and update.version:
            GLib.idle_add(self._begin_update, update.version)

    def _begin_update(self, version: str) -> bool:
        if self.install_running or self.updating:
            return False
        self.updating = True
        self._refresh_footer()
        self.banner_revealer.set_reveal_child(True)
        self.banner_spinner.start()
        self.banner_label.set_text(T("update.installing", version=version))

        def worker() -> None:
            lines: list[str] = []

            def on_log(text: str, _kind: str) -> None:
                lines.append(text)

            ok, message = updater.apply(on_log)
            GLib.idle_add(self._update_finished, ok, message)

        threading.Thread(target=worker, daemon=True).start()
        return False

    def _update_finished(self, ok: bool, message: str) -> bool:
        self.updating = False
        self.banner_spinner.stop()
        if ok:
            self.banner_label.set_text(T("update.restarting", message=message))
            paths.append_log(f"Mise à jour : {message}")
            updater.relaunch(self.relaunch_args)
            GLib.timeout_add(700, self._quit_application)
        else:
            self.banner_revealer.set_reveal_child(False)
            self._refresh_footer()
            paths.append_log(f"Mise à jour impossible : {message}")
            self.toast(T("update.failed"))
        return False

    def _quit_application(self) -> bool:
        application = self.get_application()
        if application is not None:
            application.quit()
        return False

    # ------------------------------------------------------------------ désinstallation

    def start_uninstall(self) -> None:
        module = self._current_module()
        self.install_origin = module.ID if module is not None else "finish"
        self.install_after = ""
        self.install_is_uninstall = True
        self.install_track = False
        self.install_running = True
        self.install_done = False

        self.terminal.clear()
        self.terminal.set_status(T("finish.uninstalling"))
        self.terminal.set_progress(0.2)
        self.current_id = INSTALL_PAGE
        self.stack.set_transition_type(Gtk.StackTransitionType.CROSSFADE)
        self.stack.set_visible_child_name(INSTALL_PAGE)
        self.title_widget.set_subtitle(T("finish.uninstalling"))
        self.footer.set_visible(False)

        def worker() -> None:
            ok, message = updater.uninstall_self(
                lambda text, kind: GLib.idle_add(self._install_log, text, kind)
            )
            GLib.idle_add(self._uninstall_done, ok, message)

        threading.Thread(target=worker, daemon=True).start()

    def _uninstall_done(self, ok: bool, message: str) -> bool:
        self.install_running = False
        self.install_done = True
        self.terminal.log(message, "ok" if ok else "err")
        self.terminal.set_status(message)
        self.terminal.set_progress(1.0 if ok else 0.5)
        if ok:
            self.toast(message)
            GLib.timeout_add(1400, self._quit_application)
        else:
            self.footer.set_visible(True)
            self.back_button.set_visible(True)
            self.back_button.set_sensitive(True)
            self.next_button.set_visible(False)
        return False

    # ------------------------------------------------------------------ utilitaires

    def toast(self, text: str) -> None:
        try:
            self.toast_overlay.add_toast(Adw.Toast(title=text, timeout=4))
        except AttributeError:
            pass

    def open_url(self, url: str) -> None:
        try:
            Gtk.UriLauncher.new(url).launch(self, None, None)
            return
        except (AttributeError, TypeError, GLib.Error):
            pass
        try:
            Gio.AppInfo.launch_default_for_uri(url, None)
        except (GLib.Error, TypeError):
            self.toast(url)

    def _on_close(self, *_args) -> bool:
        self.config["selections"] = self.selected
        paths.save_config(self.config)
        return False
