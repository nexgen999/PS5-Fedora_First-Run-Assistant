"""Terminal intégré : journal coloré et barre de progression."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import GLib, Gtk, Pango  # noqa: E402

from .i18n import T  # noqa: E402

TAG_COLORS = {
    "cmd": "#8ab4f8",
    "ok": "#8ce99a",
    "err": "#ff8787",
    "section": "#ffd43b",
    "info": "#74c0fc",
    "out": "#e8e8e8",
    "blank": "#e8e8e8",
}


class TerminalView(Gtk.Box):
    """Cadre terminal sombre, suivi d'une légende et d'une barre de progression."""

    def __init__(self) -> None:
        super().__init__(orientation=Gtk.Orientation.VERTICAL, spacing=10, vexpand=True, hexpand=True)

        frame = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, vexpand=True, hexpand=True)
        frame.add_css_class("frun-terminal-frame")
        frame.set_overflow(Gtk.Overflow.HIDDEN)

        header = Gtk.Box(orientation=Gtk.Orientation.HORIZONTAL, spacing=8)
        header.add_css_class("frun-terminal-header")
        icon = Gtk.Image.new_from_icon_name("utilities-terminal-symbolic")
        icon.set_pixel_size(14)
        header.append(icon)
        title = Gtk.Label(label="ps5-first-run — terminal", xalign=0, hexpand=True)
        title.add_css_class("frun-terminal-title")
        header.append(title)
        frame.append(header)

        scrolled = Gtk.ScrolledWindow(
            vexpand=True,
            hexpand=True,
            hscrollbar_policy=Gtk.PolicyType.NEVER,
            vscrollbar_policy=Gtk.PolicyType.AUTOMATIC,
        )
        self.textview = Gtk.TextView(
            editable=False,
            cursor_visible=False,
            wrap_mode=Gtk.WrapMode.WORD_CHAR,
            left_margin=14,
            right_margin=14,
            top_margin=12,
            bottom_margin=12,
            pixels_above_lines=1,
            pixels_below_lines=1,
        )
        self.textview.add_css_class("frun-terminal")
        self.buffer = self.textview.get_buffer()
        self._tags: dict[str, object] = {}
        for name, color in TAG_COLORS.items():
            tag = self.buffer.create_tag(name, foreground=color)
            if name == "section":
                try:
                    tag.set_property("weight", int(Pango.Weight.BOLD))
                except (TypeError, ValueError):
                    pass
            if name == "cmd":
                try:
                    tag.set_property("weight", int(Pango.Weight.SEMIBOLD))
                except (TypeError, ValueError):
                    pass
            self._tags[name] = tag
        scrolled.set_child(self.textview)
        frame.append(scrolled)
        self.append(frame)

        self.status_label = Gtk.Label(label="", xalign=0, wrap=True)
        self.status_label.add_css_class("frun-progress-label")
        self.append(self.status_label)

        self.progress = Gtk.ProgressBar(show_text=False)
        self.progress.add_css_class("frun-progress")
        self.progress.set_fraction(0.0)
        self.append(self.progress)

    # ------------------------------------------------------------------ API

    def clear(self) -> None:
        self.buffer.set_text("")
        self.set_progress(0.0)
        self.set_status("")

    def append(self, text: str, kind: str = "out") -> None:
        if kind == "blank":
            text = ""
        tag = self._tags.get(kind) or self._tags["out"]
        end = self.buffer.get_end_iter()
        if self.buffer.get_char_count() > 0:
            self.buffer.insert(end, "\n")
            end = self.buffer.get_end_iter()
        self.buffer.insert_with_tags(end, text, tag)
        mark = self.buffer.create_mark(None, self.buffer.get_end_iter(), False)
        self.buffer.delete_mark(mark)
        GLib.idle_add(self._scroll_to_end)

    def _scroll_to_end(self) -> bool:
        mark = self.buffer.get_insert()
        self.textview.scroll_mark_onscreen(mark)
        return False

    def set_progress(self, fraction: float) -> None:
        self.progress.set_fraction(max(0.0, min(1.0, fraction)))

    def set_status(self, text: str) -> None:
        self.status_label.set_text(text)

    def set_running(self, running: bool) -> None:
        if running:
            self.status_label.set_text(T("install.running"))
