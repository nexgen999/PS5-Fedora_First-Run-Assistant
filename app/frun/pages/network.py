"""Page réseau et VPN : VPN, accès distant et outils réseau."""

from __future__ import annotations

from . import base

ID = "network"
ORDER = 58
TITLE_KEY = "page.network.title"
HIDE_NAV = False

ITEM_IDS = [
    "net-protonvpn",
    "net-protonvpn-flatpak",
    "net-mullvad",
    "net-wireguard",
    "net-tailscale",
    "net-zerotier",
    "net-remmina",
    "net-rustdesk",
    "net-filezilla",
    "net-termius",
    "net-sshstudio",
    "net-sshpilot",
    "net-wireshark",
    "net-nmap",
]
DEFAULTS: list[str] = []


def build(wizard):
    return base.selection_page(
        wizard, ID, TITLE_KEY, "page.network.subtitle", ITEM_IDS, DEFAULTS
    )


def collect(wizard):
    return base.collect_selection(wizard, ID, ITEM_IDS, DEFAULTS)
