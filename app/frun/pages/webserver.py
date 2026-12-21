"""Page serveur web : bases, PHP, Apache, Nginx, reverse proxy et interfaces web."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gtk  # noqa: E402

from .. import catalog, paths  # noqa: E402
from ..i18n import T  # noqa: E402
from . import base  # noqa: E402

ID = "webserver"
ORDER = 34
TITLE_KEY = "page.webserver.title"
HIDE_NAV = False

ITEM_IDS = [
    "sys-apache",
    "sys-nginx",
    "sys-lamp",
    "sys-mariadb",
    "sys-mysql",
    "sys-php",
    "sys-phpmyadmin",
    "sys-npm",
    "sys-caddy",
    "sys-cockpit",
    "sys-webmin",
    "sys-forgejo",
]
DEFAULTS: list[str] = []


def _values(wizard) -> dict[str, str]:
    return catalog.web_config(wizard.config.get("webserver"))


def _save(wizard, values: dict[str, str]) -> None:
    wizard.config["webserver"] = catalog.web_config(values)
    paths.save_config(wizard.config)


def _entry_row(title: str, hint: str, value: str, on_change) -> Adw.EntryRow:
    row = Adw.EntryRow(title=title)
    row.set_text(value)
    row.set_tooltip_text(hint)
    row.connect("changed", lambda entry: on_change(entry.get_text()))
    return row


def build(wizard) -> Gtk.Widget:
    values = _values(wizard)
    box = base.page_box()
    box.append(base.page_header(TITLE_KEY, "page.webserver.subtitle"))

    # Micro-assistant : ces valeurs servent à générer une configuration propre
    # (vhost Apache ou Nginx, racine, email, reverse proxy sous /app/).
    config_group = Adw.PreferencesGroup(title=T("webserver.config_title"))
    try:
        config_group.set_description(T("webserver.config_desc"))
    except AttributeError:
        pass

    current = dict(values)

    def update(key: str):
        def handler(text: str) -> None:
            current[key] = text
            _save(wizard, current)

        return handler

    config_group.add(
        _entry_row(
            T("webserver.config_domain"),
            T("webserver.config_domain_hint"),
            values["domain"],
            update("domain"),
        )
    )
    config_group.add(
        _entry_row(
            T("webserver.config_admin"),
            T("webserver.config_admin_hint"),
            values["admin"],
            update("admin"),
        )
    )
    config_group.add(
        _entry_row(
            T("webserver.config_root"),
            T("webserver.config_root_hint"),
            values["root"],
            update("root"),
        )
    )
    config_group.add(
        _entry_row(
            T("webserver.config_proxy"),
            T("webserver.config_proxy_hint"),
            values["proxy"],
            update("proxy"),
        )
    )
    box.append(config_group)

    group, _count = base.selection_group(wizard, ID, ITEM_IDS, DEFAULTS)
    box.append(group)
    return base.page_scroller(box)


def collect(wizard) -> list[catalog.Item]:
    values = _values(wizard)
    chosen = base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
    return [catalog.configured_item(item.id, values) for item in chosen]
