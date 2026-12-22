"""Composants partagés par les pages du setup (Libadwaita)."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gtk  # noqa: E402

from .. import catalog, icons  # noqa: E402
from ..i18n import T  # noqa: E402


# ------------------------------------------------------------------ mise en page

def label(
    text: str,
    css: str = "",
    *,
    xalign: float = 0.0,
    wrap: bool = True,
    justify: Gtk.Justification = Gtk.Justification.LEFT,
    selectable: bool = False,
    hexpand: bool = False,
) -> Gtk.Label:
    widget = Gtk.Label(label=text, xalign=xalign, wrap=wrap, justify=justify, selectable=selectable)
    if hexpand:
        widget.set_hexpand(True)
    if css:
        widget.add_css_class(css)
    return widget


def page_scroller(child: Gtk.Widget, max_width: int = 780) -> Gtk.ScrolledWindow:
    clamp = Adw.Clamp(maximum_size=max_width, tightening_threshold=120, child=child)
    scrolled = Gtk.ScrolledWindow(
        hscrollbar_policy=Gtk.PolicyType.NEVER,
        vscrollbar_policy=Gtk.PolicyType.AUTOMATIC,
        vexpand=True,
        hexpand=True,
    )
    scrolled.set_child(clamp)
    return scrolled


def page_box(spacing: int = 18) -> Gtk.Box:
    box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=spacing)
    box.set_margin_top(26)
    box.set_margin_bottom(28)
    box.set_margin_start(22)
    box.set_margin_end(22)
    return box


def page_header(title_key: str, subtitle_key: str = "") -> Gtk.Box:
    box = Gtk.Box(orientation=Gtk.Orientation.VERTICAL, spacing=6)
    box.append(label(T(title_key), "frun-page-title"))
    if subtitle_key:
        box.append(label(T(subtitle_key), "frun-page-subtitle"))
    return box


# ------------------------------------------------------------------ sélection

def selection_group(
    wizard,
    page_id: str,
    item_ids: list[str],
    defaults: list[str],
    badge_map: dict[str, str] | None = None,
) -> tuple[Adw.PreferencesGroup, Gtk.Label]:

    group = Adw.PreferencesGroup()
    count_label = label("", "frun-badge", xalign=1.0, wrap=False)
    count_label.set_halign(Gtk.Align.END)
    try:
        group.set_header_suffix(count_label)
    except AttributeError:
        pass

    current = set(wizard.selection(page_id, defaults))

    def refresh_count() -> None:
        selected = wizard.selection(page_id, defaults)
        count_label.set_text(T("common.selected_count", count=len(selected)))

    def on_toggle(item_id: str, active: bool) -> None:
        wizard.set_selected(page_id, item_id, active, defaults)
        refresh_count()

    for item_id in item_ids:
        item = catalog.get(item_id)
        if item is None:
            continue
        group.add(_item_row(item, item_id in current, on_toggle, badge_map))

    refresh_count()
    return group, count_label


def _item_row(item: catalog.Item, selected: bool, on_toggle, badge_map: dict[str, str] | None) -> Adw.ActionRow:
    row = Adw.ActionRow(title=item.display_title(), subtitle=item.display_desc())
    try:
        row.set_subtitle_lines(2)
    except AttributeError:
        pass
    try:
        row.set_title_lines(1)
    except AttributeError:
        pass
    large = item.icon.startswith(("flathub:", "dash:", "flatpark:", "file:"))
    prefix = icons.item_image(item.icon, 46 if large else 30)
    prefix.set_valign(Gtk.Align.CENTER)
    row.add_prefix(prefix)

    badge_key = (badge_map or {}).get(item.id, item.badge_key)
    badge_keys = [badge_key] if badge_key else []
    if item.extra_badge_key:
        badge_keys.append(item.extra_badge_key)
    for key in badge_keys:
        badge = label(T(key), "frun-badge", wrap=False)
        if key == "badge.recommended":
            badge.add_css_class("frun-recommended")
        badge.set_valign(Gtk.Align.CENTER)
        row.add_suffix(badge)

    check = Gtk.CheckButton(active=selected, valign=Gtk.Align.CENTER, tooltip_text=item.display_title())
    check.connect("toggled", lambda button: on_toggle(item.id, button.get_active()))
    row.add_suffix(check)
    try:
        row.set_activatable_widget(check)
    except AttributeError:
        row.set_activatable(True)
    return row


def switch_row(title: str, subtitle: str, active: bool, on_change) -> Adw.ActionRow:
    row = Adw.ActionRow(title=title, subtitle=subtitle)
    try:
        row.set_subtitle_lines(2)
    except AttributeError:
        pass
    switch = Gtk.Switch(active=active, valign=Gtk.Align.CENTER)
    switch.connect("notify::active", lambda widget, _pspec: on_change(bool(widget.get_active())))
    row.add_suffix(switch)
    row.set_activatable_widget(switch)
    return row


def selection_page(
    wizard,
    page_id: str,
    title_key: str,
    subtitle_key: str,
    item_ids: list[str],
    defaults: list[str],
    badge_map: dict[str, str] | None = None,
) -> Gtk.ScrolledWindow:
    box = page_box()
    box.append(page_header(title_key, subtitle_key))
    group, _count = selection_group(wizard, page_id, item_ids, defaults, badge_map)
    box.append(group)
    return page_scroller(box)


def collect_selection(wizard, page_id: str, item_ids: list[str], defaults: list[str]) -> list[catalog.Item]:
    chosen = set(wizard.selection(page_id, defaults))
    return [catalog.ITEMS[item_id] for item_id in item_ids if item_id in chosen and item_id in catalog.ITEMS]
