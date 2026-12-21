"""Page des liens utiles : dépôts GitHub PS5 Fedora, wiki et documentation."""

from __future__ import annotations

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Adw, Gtk  # noqa: E402

from .. import icons  # noqa: E402
from ..i18n import T  # noqa: E402
from . import base  # noqa: E402

ID = "links"
ORDER = 110
TITLE_KEY = "page.links.title"
HIDE_NAV = False

GITHUB = "https://github.com/nexgen999/"

GROUPS: list[tuple[str, str, list[tuple[str, str, str]]]] = [
    (
        "links.group_ps5",
        "web-browser-symbolic",
        [
            ("PS5-Fedora", "link.ps5-fedora.desc", GITHUB + "PS5-Fedora"),
            ("PS5-Fedora Desktop Edition", "link.desktop-edition.desc", GITHUB + "PS5-Fedora_Desktop-Edition"),
            ("PS5-Fedora Gaming Center", "link.gaming-center.desc", GITHUB + "PS5-Fedora_Gaming-Center"),
            ("PS5-Fedora System Manager", "link.system-manager.desc", GITHUB + "PS5-Fedora_System-Manager"),
            ("PS5-Fedora Manager", "link.manager.desc", GITHUB + "ps5-fedora-manager"),
            ("PS5-Fedora Addons & Scripts", "link.addons.desc", GITHUB + "PS5-Fedora_Addons-Scripts"),
            ("PS5-Fedora Guides", "link.guides.desc", GITHUB + "PS5-Fedora-Guides"),
            ("PS5-Fedora Wiki", "link.wiki.desc", GITHUB + "PS5-Fedora-Wiki"),
            ("PS5-Fedora First Run Assistant", "link.assistant.desc", GITHUB + "PS5-Fedora_First-Run-Assistant"),
            ("PS5 Repository List", "link.repo-list.desc", GITHUB + "PS5-Repository-List"),
        ],
    ),
    (
        "links.group_fedora",
        "file:fedora-logo",
        [
            ("Fedora Project", "link.fedora.desc", "https://fedoraproject.org/"),
            ("Fedora Wiki", "link.fedora-wiki.desc", "https://fedoraproject.org/wiki/Fedora_Project_Wiki"),
            ("Documentation Fedora", "link.fedora-docs.desc", "https://docs.fedoraproject.org/"),
            ("Fedora-fr", "link.fedora-fr.desc", "https://www.fedora-fr.org/"),
            ("ps5-linux", "link.ps5-linux.desc", "https://github.com/ps5-linux"),
            ("GNOME Extensions", "link.gnome-extensions.desc", "https://extensions.gnome.org/"),
        ],
    ),
    (
        "links.group_repos",
        "system-software-install-symbolic",
        [
            ("Flathub", "link.flathub.desc", "https://flathub.org/"),
            ("RPM Fusion", "link.rpmfusion.desc", "https://rpmfusion.org/"),
            ("Terra", "link.terra.desc", "https://developer.fyralabs.com/terra"),
            ("negativo17", "link.negativo17.desc", "https://negativo17.org/"),
        ],
    ),
]


def build(wizard) -> Gtk.Widget:
    box = base.page_box()
    box.append(base.page_header(TITLE_KEY, "page.links.subtitle"))

    for group_key, icon_spec, links in GROUPS:
        group = Adw.PreferencesGroup(title=T(group_key))
        for name, desc_key, url in links:
            row = Adw.ActionRow(title=name, subtitle=T(desc_key), activatable=True)
            row.set_tooltip_text(url)
            prefix = _link_icon(icon_spec)
            if prefix is not None:
                row.add_prefix(prefix)
            suffix = Gtk.Image.new_from_icon_name("adw-external-link-symbolic")
            suffix.set_pixel_size(16)
            suffix.set_valign(Gtk.Align.CENTER)
            row.add_suffix(suffix)
            row.connect("activated", lambda _row, target=url: wizard.open_url(target))
            group.add(row)
        box.append(group)

    return base.page_scroller(box)


def _link_icon(spec: str) -> Gtk.Image | None:
    if spec.startswith("file:"):
        image = icons.local_image(spec.split(":", 1)[1], 24)
        image.set_valign(Gtk.Align.CENTER)
        return image
    image = icons.named_image(spec, 22)
    image.set_valign(Gtk.Align.CENTER)
    return image
