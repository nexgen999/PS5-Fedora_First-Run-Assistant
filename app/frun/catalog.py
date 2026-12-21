"""Catalogue des éléments installables : source unique de vérité.

Chaque page du setup choisit parmi les éléments déclarés ici. Ajouter une
application revient à ajouter un ``Item`` dans ``ITEMS`` puis à l'inscrire dans
la page voulue (voir ``frun/pages``). Changer l'ordre des pages se fait dans
``frun/pages/registry.py`` ou dans la configuration utilisateur.
"""

from __future__ import annotations

from dataclasses import dataclass

from .i18n import T

FLATHUB_URL = "https://flathub.org/repo/flathub.flatpakrepo"


@dataclass(frozen=True)
class Step:
    """Une commande du terminal. ``cmd`` (argv) ou ``shell`` (script bash)."""

    cmd: tuple[str, ...] | None = None
    shell: str | None = None
    root: bool = True
    label: str = ""


@dataclass(frozen=True)
class Item:
    id: str
    title: str
    icon: str
    steps: tuple[Step, ...]
    title_key: str = ""
    desc_key: str = ""
    badge_key: str = ""
    flathub: str = ""

    def display_title(self) -> str:
        return T(self.title_key) if self.title_key else self.title

    def display_desc(self) -> str:
        return T(self.desc_key) if self.desc_key else ""


def _flatpak(app_id: str) -> Step:
    return Step(
        cmd=(
            "flatpak",
            "install",
            "-y",
            "--system",
            "--noninteractive",
            "--or-update",
            "flathub",
            app_id,
        ),
        root=True,
    )


def _dnf(*packages: str) -> Step:
    return Step(cmd=("dnf", "install", "-y", "--skip-unavailable", *packages), root=True)


def _item(
    item_id: str,
    title: str,
    icon: str,
    steps: tuple[Step, ...],
    *,
    title_key: str = "",
    desc_key: str = "",
    badge_key: str = "",
    flathub: str = "",
) -> Item:
    return Item(
        id=item_id,
        title=title,
        icon=icon,
        steps=steps,
        title_key=title_key,
        desc_key=desc_key or f"item.{item_id}.desc",
        badge_key=badge_key,
        flathub=flathub,
    )


def _flatpak_item(
    item_id: str,
    title: str,
    app_id: str,
    *,
    desc_key: str = "",
    badge_key: str = "",
) -> Item:
    return _item(
        item_id,
        title,
        f"flathub:{app_id}",
        (_flatpak(app_id),),
        desc_key=desc_key,
        badge_key=badge_key,
        flathub=app_id,
    )


# Script d'installation d'Apache OpenOffice : dernière version publiée sur
# downloads.apache.org, paquets RPM officiels, lanceurs ajoutés au menu.
OPENOFFICE_SCRIPT = r"""
set -e
BASE="https://downloads.apache.org/openoffice"
VER="$(curl -fsSL "$BASE/" | grep -oE 'href="[0-9]+(\.[0-9]+)+/"' | grep -oE '[0-9]+(\.[0-9]+)+' | sort -V | tail -n 1)"
[ -n "$VER" ] || { echo "Version OpenOffice introuvable"; exit 1; }
echo "Apache OpenOffice $VER"
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
curl -fsSL "$BASE/$VER/binaries/en-US/Apache_OpenOffice_${VER}_Linux_x86-64_install-rpm_en-US.tar.gz" -o "$TMP/oo.tar.gz"
tar -xzf "$TMP/oo.tar.gz" -C "$TMP"
dnf install -y "$TMP"/en-US/RPMS/*.rpm
for f in /opt/openoffice4/share/applications/*.desktop; do
    [ -f "$f" ] && install -m 0644 "$f" /usr/share/applications/
done
update-desktop-database /usr/share/applications >/dev/null 2>&1 || true
"""

CODECS_SCRIPT = (
    "dnf install -y --allowerasing --skip-unavailable "
    "ffmpeg libavcodec-freeworld gstreamer1-plugins-bad-freeworld "
    "gstreamer1-plugins-ugly gstreamer1-plugins-bad-free-extras gstreamer1-plugin-openh264"
)

# Script d'installation d'une AppImage depuis la dernière release GitHub :
# télécharge l'AppImage x86_64, l'installe dans /opt/appimages, crée le
# lanceur /usr/local/bin/<nom> et l'entrée du menu avec l'icône Flathub.
APPIMAGE_SCRIPT = r"""
set -e
REPO="__REPO__"
NAME="__NAME__"
TITLE="__TITLE__"
ICON_ID="__ICON_ID__"
DESKTOP_ID="__DESKTOP_ID__"
URL="$(curl -fsSL "https://api.github.com/repos/$REPO/releases/latest" | python3 -c '
import json, sys
data = json.load(sys.stdin)
for asset in data.get("assets") or []:
    name = str(asset.get("name") or "")
    if "x86_64" in name and name.endswith(".AppImage"):
        print(asset.get("browser_download_url") or "")
        break
')"
[ -n "$URL" ] || { echo "AppImage introuvable pour $REPO"; exit 1; }
echo "Téléchargement de $URL"
dnf install -y fuse-libs >/dev/null 2>&1 || true
install -d -m 0755 /opt/appimages
curl -fsSL "$URL" -o "/opt/appimages/$NAME.AppImage"
chmod 0755 "/opt/appimages/$NAME.AppImage"
ln -sfn "/opt/appimages/$NAME.AppImage" "/usr/local/bin/$NAME"
curl -fsSL "https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/$ICON_ID.png" -o "/opt/appimages/$NAME.png" || true
cat > "/usr/share/applications/$DESKTOP_ID.desktop" <<EOF
[Desktop Entry]
Type=Application
Name=$TITLE
Exec=/opt/appimages/$NAME.AppImage %U
Icon=/opt/appimages/$NAME.png
Categories=Game;
Terminal=false
EOF
update-desktop-database /usr/share/applications >/dev/null 2>&1 || true
"""


def _appimage_item(
    item_id: str,
    title: str,
    repo: str,
    name: str,
    icon_app_id: str,
) -> Item:
    script = (
        APPIMAGE_SCRIPT.replace("__REPO__", repo)
        .replace("__NAME__", name)
        .replace("__TITLE__", title)
        .replace("__ICON_ID__", icon_app_id)
        .replace("__DESKTOP_ID__", name)
    )
    return _item(item_id, title, f"flathub:{icon_app_id}", (Step(shell=script, root=True),))

# Script PS5 Essentiel : ps5-linux-tools (wiki PS5 Fedora, section fan-boost) :
# dépendances, compilation, install.sh (ps5fan.service + ps5boost.service),
# service ps5-performance.service (ventilateur + boost au démarrage) et
# activation immédiate du ventilateur et du boost.
ESSENTIAL_TOOLS_SCRIPT = r"""
set -e
dnf install -y git make gcc zlib-devel
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
git clone --depth=1 https://github.com/ps5-linux/ps5-linux-tools "$TMP/tools"
cd "$TMP/tools"
make
./install.sh
cat > /etc/systemd/system/ps5-performance.service <<'EOF'
[Unit]
Description=PS5 Fan Control and Boost Mode
After=multi-user.target

[Service]
Type=oneshot
ExecStart=/usr/local/sbin/ps5_control --fan on
ExecStartPost=/usr/local/sbin/ps5_control --boost on
RemainAfterExit=yes

[Install]
WantedBy=multi-user.target
EOF
systemctl daemon-reload
systemctl enable --now ps5fan.service ps5boost.service
systemctl enable --now ps5-performance.service
/usr/local/sbin/ps5_control --fan on
/usr/local/sbin/ps5_control --boost on
"""

# Script PS5 Hardware Control (wiki PS5 Fedora, section hardware-control) : le
# script officiel refuse de tourner en root et appelle sudo. Depuis pkexec
# (déjà root), on simule le compte normal pour « id » et on exécute « sudo »
# directement, puis on installe avec --passwordless (sans mot de passe).
ESSENTIAL_HWCON_SCRIPT = r"""
set -e
REAL_USER="$(getent passwd "${PKEXEC_UID:-0}" | cut -d: -f1)"
if [ -z "$REAL_USER" ] || [ "$REAL_USER" = "root" ]; then
    REAL_USER="${SUDO_USER:-$(logname 2>/dev/null || echo root)}"
fi
REAL_UID="$(/usr/bin/id -u "$REAL_USER" 2>/dev/null || echo 1000)"
REAL_HOME="$(getent passwd "$REAL_USER" | cut -d: -f6)"
SHIM="$(mktemp -d)"
trap 'rm -rf "$SHIM"' EXIT
mkdir -p "$SHIM/bin"
cat > "$SHIM/bin/id" <<SHIMEOF
#!/bin/bash
if [ "\$1" = "-u" ]; then echo $REAL_UID; exit 0; fi
if [ "\$1" = "-un" ] || [ "\$1" = "-nu" ]; then echo $REAL_USER; exit 0; fi
exec /usr/bin/id "\$@"
SHIMEOF
cat > "$SHIM/bin/sudo" <<'SHIMEOF'
#!/bin/bash
while [ $# -gt 0 ]; do
    case "$1" in
        -n|-E) shift ;;
        *) break ;;
    esac
done
exec "$@"
SHIMEOF
chmod 0755 "$SHIM/bin/id" "$SHIM/bin/sudo"
curl -fsSL https://raw.githubusercontent.com/NotHavocc/ps5-hwcon-gui/main/install.sh -o "$SHIM/install.sh"
env HOME="$REAL_HOME" USER="$REAL_USER" LOGNAME="$REAL_USER" XDG_CONFIG_HOME="$REAL_HOME/.config" \
    PATH="$SHIM/bin:$PATH" bash "$SHIM/install.sh" --passwordless
if [ -f "$REAL_HOME/.config/autostart/ps5-hwcon-gui.desktop" ]; then
    chown "$REAL_USER:" "$REAL_HOME/.config/autostart/ps5-hwcon-gui.desktop" 2>/dev/null || true
fi
"""

# PS5 Fedora Manager : archive de main + install.sh (GTK4 / Libadwaita).
MANAGER_SCRIPT = r"""
set -e
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
curl -fsSL https://github.com/nexgen999/ps5-fedora-manager/archive/refs/heads/main.tar.gz -o "$TMP/manager.tar.gz"
tar -xzf "$TMP/manager.tar.gz" -C "$TMP"
SCRIPT="$(find "$TMP" -maxdepth 3 -type f -name install.sh | head -n 1)"
[ -n "$SCRIPT" ] || { echo "install.sh introuvable dans l'archive PS5 Fedora Manager"; exit 1; }
bash "$SCRIPT"
"""

# PS5 Fedora Gaming Center : archive de main + app/install.sh.
GAMING_CENTER_SCRIPT = r"""
set -e
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
curl -fsSL https://github.com/nexgen999/PS5-Fedora_Gaming-Center/archive/refs/heads/main.tar.gz -o "$TMP/gc.tar.gz"
tar -xzf "$TMP/gc.tar.gz" -C "$TMP"
SCRIPT="$(find "$TMP" -maxdepth 4 -type f -path '*/app/install.sh' | head -n 1)"
[ -n "$SCRIPT" ] || { echo "app/install.sh introuvable dans l'archive Gaming Center"; exit 1; }
bash "$SCRIPT" --source "$(dirname "$SCRIPT")"
"""

# PS5 Fedora System Manager : archive de main + app/install.sh.
SYSTEM_MANAGER_SCRIPT = r"""
set -e
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
curl -fsSL https://github.com/nexgen999/PS5-Fedora_System-Manager/archive/refs/heads/main.tar.gz -o "$TMP/sm.tar.gz"
tar -xzf "$TMP/sm.tar.gz" -C "$TMP"
SCRIPT="$(find "$TMP" -maxdepth 4 -type f -path '*/app/install.sh' | head -n 1)"
[ -n "$SCRIPT" ] || { echo "app/install.sh introuvable dans l'archive System Manager"; exit 1; }
bash "$SCRIPT" --source "$(dirname "$SCRIPT")"
"""

ITEMS: dict[str, Item] = {}


def _register(item: Item) -> Item:
    ITEMS[item.id] = item
    return item


# ------------------------------------------------------------------ PS5 Essentiel

_register(
    _item(
        "essential-tools",
        "ps5-linux-tools",
        "file:playstation5",
        (Step(shell=ESSENTIAL_TOOLS_SCRIPT, root=True),),
        title_key="item.essential-tools.title",
        desc_key="item.essential-tools.desc",
        badge_key="badge.required",
    )
)
_register(
    _item(
        "essential-hwcon",
        "PS5 Hardware Control",
        "file:ps5-hwcon",
        (Step(shell=ESSENTIAL_HWCON_SCRIPT, root=True),),
        desc_key="item.essential-hwcon.desc",
    )
)


# ------------------------------------------------------------------ dépôts

_register(
    _item(
        "repo-rpmfusion-free",
        "RPM Fusion Free",
        "network-server-symbolic",
        (
            Step(
                shell=(
                    "dnf install -y https://mirrors.rpmfusion.org/free/fedora/"
                    "rpmfusion-free-release-$(rpm -E %fedora).noarch.rpm"
                ),
                root=True,
            ),
        ),
        badge_key="badge.recommended",
    )
)
_register(
    _item(
        "repo-rpmfusion-nonfree",
        "RPM Fusion Nonfree",
        "network-server-symbolic",
        (
            Step(
                shell=(
                    "dnf install -y https://mirrors.rpmfusion.org/nonfree/fedora/"
                    "rpmfusion-nonfree-release-$(rpm -E %fedora).noarch.rpm"
                ),
                root=True,
            ),
        ),
        badge_key="badge.recommended",
    )
)
_register(
    _item(
        "repo-openh264",
        "Fedora Cisco OpenH264",
        "video-x-generic-symbolic",
        (
            Step(
                shell=(
                    "dnf config-manager setopt fedora-cisco-openh264.enabled=1 || true; "
                    "dnf makecache -y --repo fedora-cisco-openh264 || true"
                ),
                root=True,
            ),
        ),
    )
)
_register(
    _item(
        "repo-flatpak",
        "Flatpak",
        "system-software-install-symbolic",
        (_dnf("flatpak"),),
        badge_key="badge.recommended",
    )
)
_register(
    _item(
        "repo-flathub",
        "Flathub",
        "folder-download-symbolic",
        (
            Step(
                cmd=(
                    "flatpak",
                    "remote-add",
                    "--if-not-exists",
                    "--system",
                    "flathub",
                    FLATHUB_URL,
                ),
                root=True,
            ),
        ),
        badge_key="badge.recommended",
    )
)
_register(
    _item(
        "repo-terra",
        "Terra",
        "network-server-symbolic",
        (
            Step(
                shell=(
                    "dnf install -y --nogpgcheck "
                    "--repofrompath 'terra,https://repos.fyralabs.com/terra$releasever' "
                    "terra-release terra-gpg-keys"
                ),
                root=True,
            ),
        ),
        badge_key="badge.optional",
    )
)
_register(
    _item(
        "repo-negativo17",
        "negativo17 Multimedia",
        "video-x-generic-symbolic",
        (
            Step(
                shell=(
                    "dnf install -y dnf-plugins-core && "
                    "dnf config-manager addrepo --from-repofile="
                    "https://negativo17.org/repos/fedora-multimedia.repo"
                ),
                root=True,
            ),
        ),
        badge_key="badge.codecs",
    )
)
_register(
    _item(
        "repo-refresh",
        "Actualiser les dépôts",
        "view-refresh-symbolic",
        (
            Step(shell="dnf makecache --refresh -y", root=True, label="dnf makecache"),
            Step(
                shell="flatpak update --appstream -y --system || true",
                root=True,
                label="flatpak appstream",
            ),
        ),
        title_key="item.repo-refresh.title",
    )
)

# ------------------------------------------------------------------ Bazaar

_register(
    _flatpak_item(
        "bazaar",
        "Bazaar",
        "io.github.kolunmi.Bazaar",
        badge_key="badge.recommended",
    )
)

# ------------------------------------------------------------------ navigateurs

_register(_flatpak_item("browser-opera", "Opera", "com.opera.Opera"))
_register(_flatpak_item("browser-operagx", "Opera GX", "com.opera.opera-gx"))
_register(
    _flatpak_item("browser-firefox", "Firefox", "org.mozilla.firefox", badge_key="badge.recommended")
)
_register(_flatpak_item("browser-brave", "Brave", "com.brave.Browser"))
_register(_flatpak_item("browser-chrome", "Google Chrome", "com.google.Chrome"))
_register(_flatpak_item("browser-chromium", "Chromium", "org.chromium.Chromium"))
_register(_flatpak_item("browser-vivaldi", "Vivaldi", "com.vivaldi.Vivaldi"))

# ------------------------------------------------------------------ bureautique

_register(
    _flatpak_item(
        "office-libreoffice",
        "LibreOffice",
        "org.libreoffice.LibreOffice",
        badge_key="badge.recommended",
    )
)
_register(
    _item(
        "office-onlyoffice",
        "ONLYOFFICE",
        "flathub:org.onlyoffice.desktopeditors",
        (_flatpak("org.onlyoffice.desktopeditors"),),
        flathub="org.onlyoffice.desktopeditors",
    )
)
_register(
    _item(
        "office-openoffice",
        "Apache OpenOffice",
        "x-office-document-symbolic",
        (Step(shell=OPENOFFICE_SCRIPT, root=True),),
    )
)
_register(
    _flatpak_item(
        "office-notepadqq",
        "Notepadqq",
        "com.notepadqq.Notepadqq",
    )
)
_register(
    _flatpak_item(
        "office-notepadnext",
        "Notepad Next",
        "com.github.dail8859.NotepadNext",
    )
)
_register(
    _flatpak_item(
        "office-obsidian",
        "Obsidian",
        "md.obsidian.Obsidian",
    )
)

# ------------------------------------------------------------------ multimédia

_register(
    _flatpak_item(
        "media-mpv",
        "mpv",
        "io.mpv.Mpv",
    )
)
_register(
    _flatpak_item("media-vlc", "VLC", "org.videolan.VLC", badge_key="badge.recommended")
)
_register(
    _flatpak_item(
        "media-cine",
        "Cine",
        "io.github.diegopvlk.Cine",
    )
)
_register(_flatpak_item("media-kodi", "Kodi", "tv.kodi.Kodi"))
_register(_flatpak_item("media-spotify", "Spotify", "com.spotify.Client"))
_register(
    _item(
        "media-codecs",
        "Codecs multimédias",
        "audio-x-generic-symbolic",
        (Step(shell=CODECS_SCRIPT, root=True),),
        title_key="item.media-codecs.title",
        badge_key="badge.needs_rpmfusion",
    )
)

# ------------------------------------------------------------------ jeux

# Steam : la version RPM (RPM Fusion) est recommandée ; la version Flatpak
# reste proposée en choix.
_register(
    _item(
        "game-steam-rpm",
        "Steam (RPM)",
        "flathub:com.valvesoftware.Steam",
        (Step(cmd=("dnf", "install", "-y", "steam"), root=True),),
        badge_key="badge.recommended",
    )
)
_register(_flatpak_item("game-steam-flatpak", "Steam (Flatpak)", "com.valvesoftware.Steam"))
_register(_flatpak_item("game-lutris", "Lutris (Flatpak)", "net.lutris.Lutris"))
_register(
    _appimage_item(
        "game-lutris-appimage",
        "Lutris (AppImage)",
        "lutris/lutris",
        "lutris-appimage",
        "net.lutris.Lutris",
    )
)
_register(_flatpak_item("game-heroic", "Heroic (Flatpak)", "com.heroicgameslauncher.hgl"))
_register(
    _appimage_item(
        "game-heroic-appimage",
        "Heroic (AppImage)",
        "Heroic-Games-Launcher/HeroicGamesLauncher",
        "heroic-appimage",
        "com.heroicgameslauncher.hgl",
    )
)
# Universe : dépôt COPR Fedora (voir https://github.com/ilyasturki/universe).
_register(
    _item(
        "game-universe",
        "Universe",
        "file:universe",
        (
            Step(
                shell=(
                    "dnf copr enable -y ilyasturki/universe && "
                    "dnf install -y universe universe-desktop gamescope"
                ),
                root=True,
            ),
        ),
    )
)
_register(_flatpak_item("game-bottles", "Bottles", "com.usebottles.bottles"))
_register(_flatpak_item("game-retroarch", "RetroArch", "org.libretro.RetroArch"))

# ------------------------------------------------------------------ proton

_register(_flatpak_item("proton-protonup", "ProtonUp-Qt", "net.davidotek.pupgui2"))
_register(_flatpak_item("proton-protonplus", "ProtonPlus", "com.vysp3r.ProtonPlus"))

# ------------------------------------------------------------------ développement

_register(
    _flatpak_item(
        "dev-vscodium",
        "VSCodium",
        "com.vscodium.codium",
        badge_key="badge.recommended",
    )
)
_register(
    _flatpak_item(
        "dev-vscode",
        "Visual Studio Code",
        "com.visualstudio.code",
    )
)
_register(
    _flatpak_item(
        "dev-github-desktop",
        "GitHub Desktop",
        "io.github.shiftey.Desktop",
    )
)
_register(
    _item(
        "dev-git",
        "Git",
        "applications-engineering-symbolic",
        (_dnf("git"),),
    )
)

# ------------------------------------------------------------------ outils du bureau

_register(
    _flatpak_item(
        "util-flatseal",
        "Flatseal",
        "com.github.tchx84.Flatseal",
        desc_key="item.util-flatseal.desc",
        badge_key="badge.recommended",
    )
)
_register(
    _flatpak_item(
        "util-extension-manager",
        "Extension Manager",
        "com.mattjakeman.ExtensionManager",
        desc_key="item.util-extension-manager.desc",
    )
)
_register(
    _flatpak_item(
        "util-warehouse",
        "Warehouse",
        "io.github.flattool.Warehouse",
        desc_key="item.util-warehouse.desc",
    )
)
_register(
    _flatpak_item(
        "util-gearlever",
        "Gear Lever",
        "it.mijorus.gearlever",
        desc_key="item.util-gearlever.desc",
    )
)
_register(
    _flatpak_item(
        "util-missioncenter",
        "Mission Center",
        "io.missioncenter.MissionCenter",
        desc_key="item.util-missioncenter.desc",
    )
)


# ------------------------------------------------------------------ applications recommandées

_register(
    _item(
        "devrec-manager",
        "PS5 Fedora Manager",
        "file:ps5-manager",
        (Step(shell=MANAGER_SCRIPT, root=True),),
    )
)
_register(
    _item(
        "devrec-gaming-center",
        "PS5 Fedora Gaming Center",
        "file:gaming-center",
        (Step(shell=GAMING_CENTER_SCRIPT, root=True),),
    )
)
_register(
    _item(
        "devrec-system-manager",
        "PS5 Fedora System Manager",
        "file:system-manager",
        (Step(shell=SYSTEM_MANAGER_SCRIPT, root=True),),
    )
)


# ================================================================== composants système

# Docker CE : dépôt officiel Docker, moteur + Compose, utilisateur réel ajouté
# au groupe docker.
DOCKER_SCRIPT = r"""
set -e
dnf install -y dnf-plugins-core
dnf config-manager addrepo --from-repofile=https://download.docker.com/linux/fedora/docker-ce.repo
dnf install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
systemctl enable --now docker
REAL_USER="$(getent passwd "${PKEXEC_UID:-0}" | cut -d: -f1)"
if [ -n "$REAL_USER" ] && [ "$REAL_USER" != "root" ]; then
    usermod -aG docker "$REAL_USER" || true
fi
"""

PORTAINER_SCRIPT = r"""
set -e
systemctl enable --now docker 2>/dev/null || true
docker volume create portainer_data >/dev/null
docker run -d --name portainer --restart=always -p 9443:9443 -p 8000:8000 \
    -v /var/run/docker.sock:/var/run/docker.sock -v portainer_data:/data \
    portainer/portainer-ce:lts >/dev/null
"""

NGINX_PROXY_MANAGER_SCRIPT = r"""
set -e
systemctl enable --now docker 2>/dev/null || true
install -d /opt/nginx-proxy-manager/data /opt/nginx-proxy-manager/letsencrypt
docker run -d --name nginx-proxy-manager --restart=always \
    -p 80:80 -p 81:81 -p 443:443 \
    -v /opt/nginx-proxy-manager/data:/data \
    -v /opt/nginx-proxy-manager/letsencrypt:/etc/letsencrypt \
    jc21/nginx-proxy-manager:latest >/dev/null
"""

RUNTIPI_SCRIPT = r"""
set -e
systemctl enable --now docker 2>/dev/null || true
curl -fsSL https://setup.runtipi.io | bash
"""

FORGEJO_SCRIPT = r"""
set -e
VER="$(curl -fsSL https://codeberg.org/api/v1/repos/forgejo/forgejo/releases/latest | grep -oE '"tag_name": *"[^"]+"' | head -n 1 | cut -d'"' -f4)"
VER="${VER#v}"
[ -n "$VER" ] || { echo "Version Forgejo introuvable"; exit 1; }
ARCH="$(uname -m)"
case "$ARCH" in
    x86_64) A=amd64 ;;
    aarch64) A=arm64 ;;
    *) echo "Architecture non gérée : $ARCH"; exit 1 ;;
esac
id git >/dev/null 2>&1 || useradd --system --shell /bin/bash --home-dir /var/lib/forgejo --create-home git
install -d -m 0750 -o git -g git /etc/forgejo /var/lib/forgejo
curl -fsSL "https://codeberg.org/forgejo/forgejo/releases/download/v${VER}/forgejo-${VER}-linux-${A}" -o /usr/local/bin/forgejo
chmod 0755 /usr/local/bin/forgejo
if [ ! -f /etc/forgejo/app.ini ]; then
    cat > /etc/forgejo/app.ini <<'EOF'
APP_NAME = Forgejo
RUN_USER = git
RUN_MODE = prod
[server]
HTTP_PORT = 3000
DOMAIN = localhost
ROOT_URL = http://localhost:3000/
[database]
DB_TYPE = sqlite3
PATH = /var/lib/forgejo/forgejo.db
EOF
    chown git:git /etc/forgejo/app.ini
fi
cat > /etc/systemd/system/forgejo.service <<'EOF'
[Unit]
Description=Forgejo (Git auto-hébergé)
After=network.target

[Service]
User=git
Group=git
WorkingDirectory=/var/lib/forgejo
Environment=USER=git HOME=/var/lib/forgejo FORGEJO_WORK_DIR=/var/lib/forgejo GITEA_WORK_DIR=/var/lib/forgejo
ExecStart=/usr/local/bin/forgejo web --config /etc/forgejo/app.ini
Restart=always

[Install]
WantedBy=multi-user.target
EOF
systemctl daemon-reload
systemctl enable --now forgejo.service
"""

LAMP_SCRIPT = r"""
set -e
dnf install -y httpd mariadb-server mariadb php php-cli php-mysqlnd php-gd php-mbstring php-xml php-fpm
systemctl enable --now httpd mariadb
"""

NGINX_SCRIPT = "dnf install -y nginx && systemctl enable --now nginx"
CADDY_SCRIPT = "dnf install -y caddy && systemctl enable --now caddy"
COCKPIT_SCRIPT = r"""
set -e
dnf install -y cockpit cockpit-podman cockpit-storaged
systemctl enable --now cockpit.socket
systemctl enable --now podman.socket 2>/dev/null || true
"""

_register(
    _item(
        "sys-buildtools",
        "Outils de compilation",
        "applications-engineering-symbolic",
        (_dnf("gcc", "gcc-c++", "make", "cmake", "git"),),
    )
)
_register(
    _item(
        "sys-python",
        "Python 3 et pip",
        "text-x-python-symbolic",
        (_dnf("python3", "python3-pip", "python3-virtualenv"),),
    )
)
_register(
    _item("sys-node", "Node.js et npm", "text-x-script-symbolic", (_dnf("nodejs", "npm"),))
)
_register(
    _item(
        "sys-pnpm",
        "pnpm",
        "system-software-install-symbolic",
        (Step(shell="set -e\ndnf install -y nodejs npm\nnpm install -g pnpm", root=True),),
    )
)
_register(
    _item(
        "sys-bun",
        "Bun",
        "text-x-script-symbolic",
        (Step(shell="set -e\ndnf install -y nodejs npm\nnpm install -g bun", root=True),),
    )
)
_register(_item("sys-java", "OpenJDK 21", "applications-engineering-symbolic", (_dnf("java-21-openjdk"),)))
_register(_item("sys-go", "Go", "text-x-script-symbolic", (_dnf("golang"),)))
_register(_item("sys-rust", "Rust et Cargo", "text-x-script-symbolic", (_dnf("rust", "cargo"),)))
_register(
    _item(
        "sys-php",
        "PHP et extensions",
        "text-html-symbolic",
        (_dnf("php", "php-cli", "php-mysqlnd", "php-fpm", "php-gd", "php-mbstring", "php-xml"),),
    )
)
_register(_item("sys-ruby", "Ruby", "text-x-script-symbolic", (_dnf("ruby", "ruby-devel"),)))
_register(
    _item("sys-docker", "Docker", "application-x-executable-symbolic", (Step(shell=DOCKER_SCRIPT, root=True),))
)
_register(_item("sys-podman", "Podman", "application-x-executable-symbolic", (_dnf("podman", "podman-compose"),)))
_register(
    _flatpak_item(
        "sys-podman-desktop",
        "Podman Desktop",
        "io.podman_desktop.PodmanDesktop",
    )
)
_register(
    _item(
        "sys-portainer",
        "Portainer",
        "network-server-symbolic",
        (Step(shell=PORTAINER_SCRIPT, root=True),),
        badge_key="badge.needs_docker",
    )
)
_register(
    _item("sys-cockpit", "Cockpit", "network-server-symbolic", (Step(shell=COCKPIT_SCRIPT, root=True),))
)
_register(
    _item(
        "sys-runtipi",
        "Runtipi",
        "network-server-symbolic",
        (Step(shell=RUNTIPI_SCRIPT, root=True),),
        badge_key="badge.needs_docker",
    )
)
_register(
    _item(
        "sys-forgejo",
        "Forgejo",
        "network-server-symbolic",
        (Step(shell=FORGEJO_SCRIPT, root=True),),
    )
)
_register(
    _item(
        "sys-lamp",
        "LAMP (Apache, MariaDB, PHP)",
        "network-server-symbolic",
        (Step(shell=LAMP_SCRIPT, root=True),),
    )
)
_register(
    _item(
        "sys-nginx",
        "Nginx",
        "network-server-symbolic",
        (Step(shell=NGINX_SCRIPT, root=True),),
    )
)
_register(
    _item(
        "sys-caddy",
        "Caddy",
        "network-server-symbolic",
        (Step(shell=CADDY_SCRIPT, root=True),),
    )
)
_register(
    _item(
        "sys-npm",
        "Nginx Proxy Manager",
        "network-server-symbolic",
        (Step(shell=NGINX_PROXY_MANAGER_SCRIPT, root=True),),
        badge_key="badge.needs_docker",
    )
)
_register(_item("sys-phpmyadmin", "phpMyAdmin", "network-server-symbolic", (_dnf("phpmyadmin"),)))


# ------------------------------------------------------------------ applications Flatpak


def _register_flatpaks(entries: list[tuple[str, str, str, str]]) -> None:
    """Enregistre une liste (id, titre, app-id Flathub, badge) d'applications."""
    for item_id, title, app_id, badge in entries:
        _register(_flatpak_item(item_id, title, app_id, badge_key=badge))


_register_flatpaks(
    [
        # Email
        ("mail-thunderbird", "Thunderbird", "org.mozilla.Thunderbird", "badge.recommended"),
        ("mail-betterbird", "Betterbird", "eu.betterbird.Betterbird", "badge.optional"),
        ("mail-evolution", "Evolution", "org.gnome.Evolution", ""),
        ("mail-geary", "Geary", "org.gnome.Geary", ""),
        ("mail-mailspring", "Mailspring", "com.getmailspring.Mailspring", ""),
        # Messagerie
        ("msg-signal", "Signal", "org.signal.Signal", "badge.recommended"),
        ("msg-telegram", "Telegram", "org.telegram.desktop", ""),
        ("msg-element", "Element", "im.riot.Riot", ""),
        ("msg-discord", "Discord", "com.discordapp.Discord", ""),
        ("msg-fractal", "Fractal", "org.gnome.Fractal", ""),
        ("msg-dino", "Dino", "im.dino.Dino", ""),
        ("msg-zoom", "Zoom", "us.zoom.Zoom", ""),
        ("msg-slack", "Slack", "com.slack.Slack", ""),
        # Mots de passe
        ("pw-keepassxc", "KeePassXC", "org.keepassxc.KeePassXC", "badge.recommended"),
        ("pw-bitwarden", "Bitwarden", "com.bitwarden.desktop", ""),
        ("pw-protonpass", "Proton Pass", "me.proton.Pass", ""),
        ("pw-secrets", "Secrets", "org.gnome.World.Secrets", ""),
        ("pw-onepassword", "1Password", "com.onepassword.OnePassword", ""),
        # Réseau et VPN
        ("net-remmina", "Remmina", "org.remmina.Remmina", ""),
        ("net-rustdesk", "RustDesk", "com.rustdesk.RustDesk", ""),
        ("net-wireshark", "Wireshark", "org.wireshark.Wireshark", ""),
        # Téléchargements
        ("dl-qbittorrent", "qBittorrent", "org.qbittorrent.qBittorrent", "badge.recommended"),
        ("dl-transmission", "Transmission", "com.transmissionbt.Transmission", ""),
        ("dl-motrix", "Motrix", "net.agalwood.Motrix", ""),
        ("dl-fdm", "Free Download Manager", "org.freedownloadmanager.Manager", ""),
        # Organisation
        ("org-joplin", "Joplin", "net.cozic.joplin_desktop", "badge.recommended"),
        ("org-logseq", "Logseq", "com.logseq.Logseq", ""),
        ("org-superproductivity", "Super Productivity", "com.super_productivity.SuperProductivity", ""),
        ("org-notes", "Notes", "org.gnome.Notes", ""),
        ("org-todo", "Endeavour", "org.gnome.Todo", ""),
        ("org-calendar", "Calendrier GNOME", "org.gnome.Calendar", ""),
        ("org-planify", "Planify", "io.github.alainm23.planify", ""),
        # Finances
        ("fin-gnucash", "GnuCash", "org.gnucash.GnuCash", ""),
        ("fin-kmymoney", "KMyMoney", "org.kde.kmymoney", ""),
        # Images
        ("img-gimp", "GIMP", "org.gimp.GIMP", "badge.recommended"),
        ("img-krita", "Krita", "org.kde.krita", ""),
        ("img-inkscape", "Inkscape", "org.inkscape.Inkscape", ""),
        ("img-darktable", "Darktable", "org.darktable.Darktable", ""),
        ("img-rawtherapee", "RawTherapee", "com.rawtherapee.RawTherapee", ""),
        ("img-digikam", "digiKam", "org.kde.digikam", ""),
        ("img-shotwell", "Shotwell", "org.gnome.Shotwell", ""),
        ("img-loupe", "Loupe", "org.gnome.Loupe", ""),
        ("img-flameshot", "Flameshot", "org.flameshot.Flameshot", ""),
        ("img-upscayl", "Upscayl", "org.upscayl.Upscayl", ""),
        # Audio
        ("aud-amberol", "Amberol", "io.bassi.Amberol", ""),
        ("aud-elisa", "Elisa", "org.kde.elisa", ""),
        ("aud-audacious", "Audacious", "org.atheme.audacious", ""),
        ("aud-strawberry", "Strawberry", "org.strawberrymusicplayer.strawberry", ""),
        ("aud-lollypop", "Lollypop", "org.gnome.Lollypop", ""),
        ("aud-easyeffects", "EasyEffects", "com.github.wwmm.easyeffects", "badge.recommended"),
        ("aud-audacity", "Audacity", "org.audacityteam.Audacity", ""),
        ("aud-ardour", "Ardour", "org.ardour.Ardour", ""),
        ("aud-lmms", "LMMS", "io.lmms.LMMS", ""),
        # Vidéo
        ("vid-celluloid", "Celluloid", "io.github.celluloid_player.Celluloid", ""),
        ("vid-handbrake", "HandBrake", "fr.handbrake.ghb", ""),
        ("vid-kdenlive", "Kdenlive", "org.kde.kdenlive", ""),
        ("vid-shotcut", "Shotcut", "org.shotcut.Shotcut", ""),
        ("vid-losslesscut", "LosslessCut", "no.mifi.losslesscut", ""),
        ("vid-obs", "OBS Studio", "com.obsproject.Studio", "badge.recommended"),
        # Streaming et lecture
        ("str-jellyfin", "Jellyfin Media Player", "com.github.iwalton3.jellyfin-media-player", ""),
        ("str-plex", "Plex", "tv.plex.PlexDesktop", ""),
        ("str-stremio", "Stremio", "com.stremio.Stremio", ""),
        ("str-freetube", "FreeTube", "io.freetubeapp.FreeTube", ""),
        ("read-calibre", "Calibre", "com.calibre_ebook.calibre", ""),
        ("read-foliate", "Foliate", "com.github.johnfactotum.Foliate", ""),
        ("read-okular", "Okular", "org.kde.okular", ""),
        # Outils jeux vidéo
        ("ge-goverlay", "Goverlay", "io.github.benjamimgois.goverlay", ""),
        ("ge-antimicrox", "AntiMicroX", "io.github.antimicrox.antimicrox", ""),
        # IA
        ("ai-alpaca", "Alpaca", "com.jeffser.Alpaca", "badge.recommended"),
        # Virtualisation
        ("virt-boxes", "GNOME Boxes", "org.gnome.Boxes", ""),
        # Mobile
        ("mob-localsend", "LocalSend", "org.localsend.localsend_app", ""),
        # Personnalisation GNOME
        ("gn-dconf", "dconf Editor", "ca.desrt.dconf-editor", ""),
        # Périphériques
        ("hw-cheese", "Cheese (webcam)", "org.gnome.Cheese", ""),
        ("hw-openrgb", "OpenRGB", "org.openrgb.OpenRGB", ""),
        # Sécurité
        ("sec-cryptomator", "Cryptomator", "org.cryptomator.Cryptomator", "badge.recommended"),
        ("sec-kleopatra", "Kleopatra (GnuPG)", "org.kde.kleopatra", ""),
        ("sec-tor", "Tor Browser", "org.torproject.torbrowser-launcher", ""),
        ("sec-onionshare", "OnionShare", "org.onionshare.OnionShare", ""),
        # Sauvegarde
        ("bak-pika", "Pika Backup", "org.gnome.World.PikaBackup", "badge.recommended"),
        ("bak-vorta", "Vorta", "com.borgbase.Vorta", ""),
        ("bak-syncthing", "Syncthing", "me.kozec.syncthingtk", ""),
        ("bak-nextcloud", "Nextcloud Desktop", "com.nextcloud.desktopclient.nextcloud", ""),
        ("bak-dejadup", "Déjà Dup", "org.gnome.DejaDup", ""),
        # Entretien
        ("mnt-bleachbit", "BleachBit", "org.bleachbit.BleachBit", ""),
    ]
)

# Réseau
PROTONVPN_SCRIPT = r"""
set -e
dnf install -y "https://repo.protonvpn.com/fedora-$(rpm -E %fedora)-stable/protonvpn-stable-release/protonvpn-stable-release-1.0.3-1.noarch.rpm"
dnf install -y proton-vpn-gnome-desktop
"""
MULLVAD_SCRIPT = r"""
set -e
curl -fsSL https://repository.mullvad.net/rpm/mullvad.repo -o /etc/yum.repos.d/mullvad.repo
dnf install -y mullvad-vpn
"""
TAILSCALE_SCRIPT = "curl -fsSL https://tailscale.com/install.sh | sh"
ZEROTIER_SCRIPT = "curl -fsSL https://install.zerotier.com | bash"

_register(_item("net-protonvpn", "Proton VPN", "network-vpn-symbolic", (Step(shell=PROTONVPN_SCRIPT, root=True),)))
_register(_item("net-mullvad", "Mullvad VPN", "network-vpn-symbolic", (Step(shell=MULLVAD_SCRIPT, root=True),)))
_register(_item("net-wireguard", "WireGuard", "network-vpn-symbolic", (_dnf("wireguard-tools"),)))
_register(_item("net-tailscale", "Tailscale", "network-vpn-symbolic", (Step(shell=TAILSCALE_SCRIPT, root=True),)))
_register(_item("net-zerotier", "ZeroTier", "network-vpn-symbolic", (Step(shell=ZEROTIER_SCRIPT, root=True),)))
_register(_item("net-nmap", "Nmap", "network-workgroup-symbolic", (_dnf("nmap"),)))

# Téléchargements
_register(_item("dl-aria2", "aria2", "folder-download-symbolic", (_dnf("aria2"),)))

# Jeux vidéo (outils)
_register(_item("ge-mangohud", "MangoHud", "applications-games-symbolic", (_dnf("mangohud"),)))
_register(_item("ge-gamemode", "GameMode", "applications-games-symbolic", (_dnf("gamemode"),)))
_register(_item("ge-gamescope", "gamescope", "applications-games-symbolic", (_dnf("gamescope"),)))
_register(_item("ge-vkbasalt", "vkBasalt", "applications-games-symbolic", (_dnf("vkBasalt"),)))

# IA
OLLAMA_SCRIPT = "curl -fsSL https://ollama.com/install.sh | sh"
OPENWEBUI_SCRIPT = r"""
set -e
systemctl enable --now docker 2>/dev/null || true
docker run -d --name open-webui --restart=always -p 3000:8080 \
    -v open-webui:/app/backend/data ghcr.io/open-webui/open-webui:main >/dev/null
"""
_register(_item("ai-ollama", "Ollama", "applications-science-symbolic", (Step(shell=OLLAMA_SCRIPT, root=True),)))
_register(
    _item(
        "ai-openwebui",
        "Open WebUI",
        "applications-science-symbolic",
        (Step(shell=OPENWEBUI_SCRIPT, root=True),),
        badge_key="badge.needs_docker",
    )
)

# Streaming et lecture
_register(_item("str-streamlink", "Streamlink", "video-x-generic-symbolic", (_dnf("streamlink"),)))

# Virtualisation
_register(_item("virt-virtmanager", "virt-manager", "computer-symbolic", (_dnf("virt-manager"),)))
_register(_item("virt-virtualbox", "VirtualBox", "computer-symbolic", (_dnf("VirtualBox"),)))
_register(_item("virt-distrobox", "Distrobox", "system-run-symbolic", (_dnf("distrobox"),)))
_register(_item("virt-toolbox", "Toolbox", "system-run-symbolic", (_dnf("toolbox"),)))

# Mobile
WAYDROID_SCRIPT = r"""
set -e
dnf copr enable -y aleasto/waydroid
dnf install -y waydroid
systemctl enable --now waydroid-container.service
"""
_register(_item("mob-kdeconnect", "KDE Connect", "phone-symbolic", (_dnf("kde-connect"),)))
_register(_item("mob-scrcpy", "scrcpy", "phone-symbolic", (_dnf("scrcpy"),)))
_register(_item("mob-androidtools", "Outils Android (adb/fastboot)", "phone-symbolic", (_dnf("android-tools"),)))
_register(_item("mob-waydroid", "Waydroid", "phone-symbolic", (Step(shell=WAYDROID_SCRIPT, root=True),), badge_key="badge.optional"))

# ------------------------------------------------------------------ personnalisation GNOME

_register(_item("gn-tweaks", "GNOME Tweaks", "preferences-system-symbolic", (_dnf("gnome-tweaks"),)))
_register(_item("gn-onboard", "Onboard (clavier virtuel)", "input-keyboard-symbolic", (_dnf("onboard"),)))
_register(
    _item(
        "gn-adwgtk3",
        "adw-gtk3 (thème)",
        "preferences-desktop-theme-symbolic",
        (_dnf("adw-gtk3-theme"),),
    )
)
_register(
    _item(
        "gn-papirus",
        "Papirus (icônes)",
        "preferences-desktop-theme-symbolic",
        (_dnf("papirus-icon-theme"),),
    )
)
_register(
    _item(
        "gn-bibata",
        "Bibata (curseurs)",
        "preferences-desktop-theme-symbolic",
        (_dnf("bibata-cursor-theme"),),
    )
)
_register(
    _item(
        "gn-fonts",
        "Polices de programmation",
        "preferences-desktop-font-symbolic",
        (_dnf("jetbrains-mono-fonts", "fira-code-fonts", "rsms-inter-fonts"),),
    )
)

# Extension GNOME Shell : téléchargement de la version compatible avec le shell
# depuis extensions.gnome.org, installation système et activation via dconf.
GNOME_EXTENSION_SCRIPT = r"""
set -e
UUID="__UUID__"
command -v unzip >/dev/null 2>&1 || dnf install -y unzip >/dev/null 2>&1 || true
command -v dconf >/dev/null 2>&1 || dnf install -y dconf >/dev/null 2>&1 || true
mkdir -p /usr/share/gnome-shell/extensions
TARGET="/usr/share/gnome-shell/extensions/$UUID"
if [ ! -f "$TARGET/metadata.json" ]; then
    SHELL_MAJOR="$(gnome-shell --version 2>/dev/null | sed -n 's/.*GNOME Shell \([0-9][0-9]*\).*/\1/p' || true)"
    if [ -z "$SHELL_MAJOR" ]; then
        SHELL_MAJOR="$(rpm -q --qf '%{VERSION}\n' gnome-shell 2>/dev/null | cut -d. -f1 || true)"
    fi
    [ -n "$SHELL_MAJOR" ] || { echo "Version de GNOME Shell introuvable"; exit 1; }
    INFO="$(curl -fsSL -A 'Mozilla/5.0' "https://extensions.gnome.org/extension-info/?uuid=$UUID&shell_version=$SHELL_MAJOR" || true)"
    DL="$(printf '%s' "$INFO" | python3 -c 'import sys,json; d=json.load(sys.stdin); major=sys.argv[1]; print((d.get("download_url") or "") if major in d.get("shell_version_map", {}) else "")' "$SHELL_MAJOR" 2>/dev/null || true)"
    [ -n "$DL" ] || { echo "Extension $UUID non compatible avec GNOME $SHELL_MAJOR"; exit 1; }
    TMP="$(mktemp -d)"
    trap 'rm -rf "$TMP"' EXIT
    curl -fsSL -A 'Mozilla/5.0' -o "$TMP/ext.zip" "https://extensions.gnome.org$DL"
    unzip -q "$TMP/ext.zip" -d "$TMP/ext"
    rm -rf "$TARGET"
    mkdir -p "$TARGET"
    cp -a "$TMP/ext/." "$TARGET/"
    chown -R root:root "$TARGET"
    chmod -R u+rwX,go+rX,go-w "$TARGET"
    if [ -d "$TARGET/schemas" ]; then
        glib-compile-schemas "$TARGET/schemas" || true
    fi
fi
SYSTEM_CONF="/etc/dconf/db/local.d/00-ps5-extensions"
install -d /etc/dconf/db/local.d /etc/dconf/profile
python3 - "$SYSTEM_CONF" "$UUID" <<'PY'
import ast
import os
import re
import sys

path, uuid = sys.argv[1], sys.argv[2]
old = ""
if os.path.exists(path):
    with open(path, encoding="utf-8") as handle:
        old = handle.read()
match = re.search(r"enabled-extensions=(.*)", old) if old else None
raw = (match.group(1) if match else "").strip()
try:
    current = ast.literal_eval(raw) if raw else []
    if not isinstance(current, list):
        current = []
except Exception:
    current = []
if uuid not in current:
    current.append(uuid)
value = "[" + ", ".join("'" + str(x).replace("'", "\\'") + "'" for x in current) + "]"
if match:
    old = old[:match.start()] + "enabled-extensions=" + value + old[match.end():]
else:
    old = (old.rstrip("\n") + "\n" if old else "") + "[org/gnome/shell]\nenabled-extensions=" + value + "\n"
with open(path, "w", encoding="utf-8") as handle:
    handle.write(old)
PY
if [ ! -f /etc/dconf/profile/user ]; then
    printf 'user-db:user\nsystem-db:local\n' > /etc/dconf/profile/user
elif ! grep -qx 'system-db:local' /etc/dconf/profile/user; then
    printf '\nsystem-db:local\n' >> /etc/dconf/profile/user
fi
dconf update || true
echo "Extension $UUID installée et activée."
"""


def _extension_item(
    item_id: str, title: str, uuid: str, *, active_default: bool = False, rpm: str = ""
) -> Item:
    steps: list[Step] = []
    if rpm:
        steps.append(_dnf(rpm))
    steps.append(Step(shell=GNOME_EXTENSION_SCRIPT.replace("__UUID__", uuid), root=True))
    return _item(
        item_id,
        title,
        "preferences-system-symbolic",
        tuple(steps),
        badge_key="badge.active_default" if active_default else "",
    )


for _ext_id, _ext_title, _ext_uuid, _ext_active, _ext_rpm in (
    ("gx-arcmenu", "ArcMenu", "arcmenu@arcmenu.com", False, ""),
    ("gx-btmon", "Bluetooth Battery Monitor", "bluetooth-battery-monitor@v8v88v8v88.com", True, ""),
    ("gx-blur", "Blur my Shell", "blur-my-shell@aunetx", False, ""),
    ("gx-clipboard", "Clipboard Indicator", "clipboard-indicator@tudmotu.com", True, ""),
    ("gx-dock", "Dash to Dock", "dash-to-dock@micxgx.gmail.com", True, ""),
    ("gx-dhruva", "Dhruva", "dhruva@narkagni", False, ""),
    ("gx-eepreset", "EasyEffects Preset Selector", "eepresetselector@ulville.github.io", False, ""),
    ("gx-perfection", "Just Perfection", "just-perfection-desktop@just-perfection", True, ""),
    ("gx-tiling", "Tiling Shell", "tilingshell@ferrarodomenico.com", True, ""),
    ("gx-vitals", "Vitals", "Vitals@CoreCoding.com", True, ""),
    (
        "gx-appindicator",
        "AppIndicator Support",
        "appindicatorsupport@rgcjonas.gmail.com",
        False,
        "gnome-shell-extension-appindicator",
    ),
    (
        "gx-gsconnect",
        "GSConnect",
        "gsconnect@andyholmes.github.io",
        False,
        "gnome-shell-extension-gsconnect",
    ),
):
    _register(_extension_item(_ext_id, _ext_title, _ext_uuid, active_default=_ext_active, rpm=_ext_rpm))

# ------------------------------------------------------------------ accessibilité

_register(_item("acc-orca", "Orca (lecteur d'écran)", "preferences-desktop-accessibility-symbolic", (_dnf("orca"),)))
_register(_item("acc-kmag", "KMagnifier (loupe)", "zoom-in-symbolic", (_dnf("kmag"),)))
_register(_item("acc-mousetweaks", "Mousetweaks", "input-mouse-symbolic", (_dnf("mousetweaks"),)))
_register(_item("acc-brltty", "BRLTTY (plage braille)", "preferences-desktop-accessibility-symbolic", (_dnf("brltty"),)))
_register(_item("acc-espeak", "eSpeak NG (synthèse vocale)", "audio-x-generic-symbolic", (_dnf("espeak-ng"),)))

# ------------------------------------------------------------------ périphériques et matériel

PRINTERS_SCRIPT = r"""
set -e
dnf install -y cups hplip sane-airscan simple-scan system-config-printer
systemctl enable --now cups
"""
_register(_item("hw-printers", "Pilotes d'imprimante et scanner", "printer-symbolic", (Step(shell=PRINTERS_SCRIPT, root=True),)))
_register(_item("hw-blueman", "Blueman", "bluetooth-symbolic", (_dnf("blueman"),)))
_register(_item("hw-solaar", "Solaar (Logitech)", "input-mouse-symbolic", (_dnf("solaar"),)))
_register(_item("hw-piper", "Piper (souris)", "input-mouse-symbolic", (_dnf("piper"),)))
_register(_item("hw-keyd", "keyd (clavier)", "input-keyboard-symbolic", (_dnf("keyd"),)))

# ------------------------------------------------------------------ sécurité et confidentialité

_register(_item("sec-clamtk", "ClamTk", "security-high-symbolic", (_dnf("clamtk"),)))

# ------------------------------------------------------------------ sauvegarde et synchronisation

_register(
    _item(
        "bak-timeshift",
        "Timeshift",
        "document-save-symbolic",
        (_dnf("timeshift"),),
        badge_key="badge.needs_terra",
    )
)
_register(_item("bak-rclone", "rclone", "folder-remote-symbolic", (_dnf("rclone"),)))

# ------------------------------------------------------------------ entretien et mises à jour

DNF_AUTOMATIC_SCRIPT = r"""
set -e
dnf install -y dnf-automatic
systemctl enable --now dnf-automatic.timer
"""
FWUPD_SCRIPT = r"""
set -e
dnf install -y fwupd
systemctl enable --now fwupd-refresh.timer 2>/dev/null || true
"""
FLATPAK_AUTO_SCRIPT = r"""
set -e
cat > /etc/systemd/system/flatpak-update.service <<'EOF'
[Unit]
Description=Mise à jour automatique des applications Flatpak

[Service]
Type=oneshot
ExecStart=/usr/bin/flatpak update -y --noninteractive --system
EOF
cat > /etc/systemd/system/flatpak-update.timer <<'EOF'
[Unit]
Description=Mise à jour Flatpak quotidienne

[Timer]
OnCalendar=daily
Persistent=true

[Install]
WantedBy=timers.target
EOF
systemctl daemon-reload
systemctl enable --now flatpak-update.timer
"""
TRIM_SCRIPT = "systemctl enable --now fstrim.timer"
_register(_item("mnt-dnfauto", "Mises à jour automatiques DNF", "software-update-available-symbolic", (Step(shell=DNF_AUTOMATIC_SCRIPT, root=True),)))
_register(_item("mnt-fwupd", "Mises à jour du firmware (fwupd)", "software-update-available-symbolic", (Step(shell=FWUPD_SCRIPT, root=True),)))
_register(_item("mnt-flatpak", "Mises à jour automatiques Flatpak", "software-update-available-symbolic", (Step(shell=FLATPAK_AUTO_SCRIPT, root=True),)))
_register(_item("mnt-trim", "TRIM SSD", "drive-harddisk-symbolic", (Step(shell=TRIM_SCRIPT, root=True),)))


def get(item_id: str) -> Item | None:
    return ITEMS.get(item_id)


def items_for(item_ids: list[str] | tuple[str, ...]) -> list[Item]:
    return [ITEMS[item_id] for item_id in item_ids if item_id in ITEMS]
