"""Styles de l'application : couleurs Fedora, cartes, terminal et pastilles."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gdk, Gtk  # noqa: E402

FEDORA_BLUE = "#51a2da"
FEDORA_DARK = "#294172"
FEDORA_MID = "#3c6eb4"

APP_CSS = """
@define-color accent_bg_color #3584e4;
@define-color accent_color #3584e4;
@define-color accent_fg_color #ffffff;

.frun-hero-logo {
    margin-bottom: 6px;
}
.frun-hero-title {
    font-size: 2em;
    font-weight: 800;
    letter-spacing: -0.02em;
}
.frun-hero-subtitle {
    font-size: 1.05em;
    color: alpha(@window_fg_color, 0.68);
}
.frun-page-title {
    font-size: 1.65em;
    font-weight: 800;
    letter-spacing: -0.02em;
}
.frun-page-subtitle {
    font-size: 1em;
    color: alpha(@window_fg_color, 0.65);
}
.frun-version-pill {
    border-radius: 999px;
    padding: 3px 12px;
    font-size: 0.82em;
    font-weight: 700;
    background-color: alpha(#51a2da, 0.20);
    color: #1c71d8;
}
.frun-step-label {
    font-size: 0.88em;
    color: alpha(@window_fg_color, 0.55);
    font-weight: 600;
}
.frun-card {
    border-radius: 16px;
    background-color: alpha(@window_fg_color, 0.045);
    border: 1px solid alpha(@window_fg_color, 0.09);
}
.frun-badge {
    border-radius: 999px;
    padding: 1px 9px;
    font-size: 0.78em;
    font-weight: 700;
    background-color: alpha(#51a2da, 0.18);
    color: #1c71d8;
}
.frun-recommended {
    background-color: alpha(@success_color, 0.18);
    color: @success_color;
}
.frun-status-ok {
    color: @success_color;
}
.frun-status-warn {
    color: #c64600;
}
.frun-dev-avatar {
    border: 3px solid alpha(@accent_bg_color, 0.35);
    box-shadow: 0 6px 18px alpha(@window_fg_color, 0.16);
}
.frun-list {
    background-color: transparent;
}
.frun-list row {
    padding: 10px 14px;
}
.frun-terminal-frame {
    border-radius: 14px;
    background-color: #16181d;
    border: 1px solid alpha(@window_fg_color, 0.18);
}
.frun-terminal-header {
    padding: 8px 14px;
    border-bottom: 1px solid rgba(255, 255, 255, 0.08);
}
.frun-terminal-dots {
    min-width: 10px;
    min-height: 10px;
    border-radius: 999px;
}
.frun-terminal-title {
    color: rgba(255, 255, 255, 0.66);
    font-size: 0.86em;
    font-weight: 700;
    font-family: monospace;
}
.frun-terminal textview {
    font-family: monospace;
    font-size: 0.92em;
    background-color: transparent;
    color: #e8e8e8;
}
.frun-terminal textview text {
    background-color: transparent;
    color: #e8e8e8;
}
.frun-terminal-progress {
    padding: 4px 2px 0 2px;
}
.frun-progress-label {
    font-size: 0.9em;
    font-weight: 600;
    color: alpha(@window_fg_color, 0.68);
}
.frun-link-icon {
    border-radius: 10px;
}
.frun-footer {
    padding: 14px 22px 18px 22px;
}
.frun-footer-sep {
    background-color: alpha(@window_fg_color, 0.10);
    min-height: 1px;
}
.frun-done-icon {
    color: @success_color;
}
.frun-installed-list label {
    font-size: 0.92em;
}
"""


class ThemeSync:
    """Applique la feuille de style de l'application."""

    def __init__(self) -> None:
        self.style_manager = Adw.StyleManager.get_default()
        self._provider: Gtk.CssProvider | None = None

    def apply(self, config: dict | None = None) -> None:
        self._provider = self._load(self._provider, APP_CSS)

    @staticmethod
    def _load(provider: Gtk.CssProvider | None, css: str) -> Gtk.CssProvider:
        display = Gdk.Display.get_default()
        if provider is None:
            provider = Gtk.CssProvider()
            try:
                provider.load_from_string(css)
            except AttributeError:  # GTK < 4.12
                provider.load_from_data(css.encode("utf-8"))
            if display is not None:
                Gtk.StyleContext.add_provider_for_display(
                    display, provider, Gtk.STYLE_PROVIDER_PRIORITY_APPLICATION
                )
            return provider
        try:
            provider.load_from_string(css)
        except AttributeError:
            provider.load_from_data(css.encode("utf-8"))
        return provider
