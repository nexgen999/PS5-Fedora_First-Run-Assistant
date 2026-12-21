"""Icônes : logo Fedora local et icônes Flathub téléchargées à la demande."""

from __future__ import annotations

import threading

import gi

gi.require_version("Gtk", "4.0")
gi.require_version("Adw", "1")

from gi.repository import Gdk, GLib, Gtk  # noqa: E402

from . import net, paths  # noqa: E402

FLATHUB_ICON = "https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/{app_id}.png"
DEFAULT_FALLBACK = "application-x-executable-symbolic"
_URL_LOCK = threading.Lock()


def _set_texture(image: Gtk.Image, path, size: int) -> bool:
    try:
        texture = Gdk.Texture.new_from_filename(str(path))
        image.set_from_paintable(texture)
        image.set_pixel_size(size)
    except (GLib.Error, TypeError, ValueError):
        return False
    return True


def local_image(icon_name: str, size: int = 48) -> Gtk.Image:
    """Image depuis ``app/icons`` (ex. ``fedora-logo`` ou ``ps5-first-run``)."""
    path = paths.icon_file(icon_name)
    image = Gtk.Image.new_from_icon_name(DEFAULT_FALLBACK)
    image.set_pixel_size(size)
    if path.is_file():
        _set_texture(image, path, size)
    return image


def named_image(name: str, size: int = 32) -> Gtk.Image:
    image = Gtk.Image.new_from_icon_name(name)
    image.set_pixel_size(size)
    return image


def item_image(spec: str, size: int = 48, fallback: str = DEFAULT_FALLBACK) -> Gtk.Image:
    """Icône d'un élément : ``flathub:<app-id>``, ``file:<icône>`` ou nom d'icône."""
    if spec.startswith("flathub:"):
        app_id = spec.split(":", 1)[1].strip()
        cached = paths.ICON_CACHE / f"{app_id}.png"
        image = Gtk.Image.new_from_icon_name(fallback)
        image.set_pixel_size(size)
        if cached.is_file() and _set_texture(image, cached, size):
            return image

        def worker() -> None:
            try:
                paths.ICON_CACHE.mkdir(parents=True, exist_ok=True)
                net.download(FLATHUB_ICON.format(app_id=app_id), cached, timeout=8.0)
            except (net.NetError, OSError):
                return

            def apply() -> bool:
                _set_texture(image, cached, size)
                return False

            GLib.idle_add(apply)

        threading.Thread(target=worker, daemon=True).start()
        return image
    if spec.startswith("file:"):
        name = spec.split(":", 1)[1].strip()
        image = Gtk.Image.new_from_icon_name(fallback)
        image.set_pixel_size(size)
        path = paths.icon_file(name)
        if path.is_file():
            _set_texture(image, path, size)
        return image
    icon_name = spec or fallback
    image = Gtk.Image.new_from_icon_name(icon_name)
    image.set_pixel_size(size)
    return image
