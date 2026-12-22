"""Génère all-apps.md : documentation de toutes les pages et de tous les éléments.

Usage : python3 tools/gen_all_apps.py (depuis la racine du dépôt).
Le document est construit depuis app/frun/catalog.py, app/frun/pages et app/langs/fr.json.
"""

from __future__ import annotations

import json
import re
import shlex
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "app"))

from frun import catalog  # noqa: E402
from frun.pages import registry  # noqa: E402

FR = json.loads((ROOT / "app/langs/fr.json").read_text(encoding="utf-8"))
VERSION = (ROOT / "app/version.txt").read_text(encoding="utf-8").strip()
FLATHUB_ICON = "https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/{}.png"
DASH_ICON = "https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/{}.png"

URLS = {
    "essential-tools": ["https://github.com/ps5-linux/ps5-linux-tools", "https://github.com/ps5-linux"],
    "essential-hwcon": ["https://github.com/NotHavocc/ps5-hwcon-gui"],
    "devrec-manager": ["https://github.com/nexgen999/ps5-fedora-manager"],
    "devrec-gaming-center": ["https://github.com/nexgen999/PS5-Fedora_Gaming-Center"],
    "devrec-system-manager": ["https://github.com/nexgen999/PS5-Fedora_System-Manager"],
    "repo-rpmfusion-free": ["https://rpmfusion.org", "https://mirrors.rpmfusion.org/free/fedora/"],
    "repo-rpmfusion-nonfree": ["https://rpmfusion.org", "https://mirrors.rpmfusion.org/nonfree/fedora/"],
    "repo-openh264": ["https://fedoraproject.org/wiki/OpenH264"],
    "repo-flatpak": ["https://flatpak.org", "https://docs.flatpak.org"],
    "repo-flathub": ["https://flathub.org"],
    "repo-flatpark": ["https://flatpark.org", "https://flatpark.org/docs/users/setup/"],
    "ai-claude": ["https://flatpark.org/apps/com.anthropic.ClaudeDesktop/"],
    "repo-terra": ["https://developer.fyralabs.com/terra"],
    "repo-negativo17": ["https://negativo17.org", "https://negativo17.org/repos/fedora-multimedia.repo"],
    "office-openoffice": ["https://www.openoffice.org/download/"],
    "game-universe": ["https://github.com/ilyasturki/universe"],
    "game-lutris-appimage": ["https://github.com/lutris/lutris"],
    "game-heroic-appimage": ["https://github.com/Heroic-Games-Launcher/HeroicGamesLauncher"],
    "sys-docker": [
        "https://docs.docker.com/engine/install/fedora/",
        "https://download.docker.com/linux/fedora/docker-ce.repo",
        "https://www.docker.com",
    ],
    "sys-portainer": ["https://www.portainer.io", "https://hub.docker.com/r/portainer/portainer-ce"],
    "sys-runtipi": ["https://runtipi.io", "https://setup.runtipi.io"],
    "sys-podman": ["https://podman.io", "https://docs.podman.io", "https://github.com/containers/podman"],
    "sys-podman-desktop": ["https://podman-desktop.io", "https://github.com/containers/podman-desktop"],
    "sys-pods": ["https://github.com/marhkb/pods"],
    "sys-apache": ["https://httpd.apache.org", "https://httpd.apache.org/docs/"],
    "sys-nginx": ["https://nginx.org", "https://nginx.org/en/docs/"],
    "sys-lamp": ["https://httpd.apache.org", "https://mariadb.org", "https://www.php.net"],
    "sys-mariadb": ["https://mariadb.org", "https://mariadb.org/download/"],
    "sys-mysql": ["https://dev.mysql.com/downloads/mysql/"],
    "sys-php": ["https://www.php.net", "https://www.php.net/manual/fr/install.fpm.php"],
    "sys-phpmyadmin": ["https://www.phpmyadmin.net", "https://docs.phpmyadmin.net"],
    "sys-npm": ["https://nginxproxymanager.com", "https://hub.docker.com/r/jc21/nginx-proxy-manager"],
    "sys-caddy": ["https://caddyserver.com", "https://caddyserver.com/docs/"],
    "sys-cockpit": ["https://cockpit-project.org"],
    "sys-webmin": ["https://www.webmin.com", "https://download.webmin.com"],
    "sys-forgejo": ["https://forgejo.org", "https://codeberg.org/forgejo/forgejo"],
    "sys-buildtools": ["https://gcc.gnu.org", "https://cmake.org", "https://git-scm.com"],
    "sys-python": ["https://www.python.org", "https://pip.pypa.io"],
    "sys-node": ["https://nodejs.org"],
    "sys-pnpm": ["https://pnpm.io"],
    "sys-bun": ["https://bun.sh"],
    "sys-java": ["https://openjdk.org", "https://adoptium.net"],
    "sys-go": ["https://go.dev"],
    "sys-rust": ["https://www.rust-lang.org", "https://doc.rust-lang.org/cargo/"],
    "sys-ruby": ["https://www.ruby-lang.org"],
    "ge-mangohud": ["https://github.com/flightlessmango/MangoHud"],
    "ge-gamemode": ["https://github.com/FeralInteractive/gamemode"],
    "ge-gamescope": ["https://github.com/ValveSoftware/gamescope"],
    "ge-vkbasalt": ["https://github.com/ntcompatible/vkBasalt"],
    "ai-ollama": ["https://ollama.com"],
    "ai-openwebui": ["https://github.com/open-webui/open-webui", "https://ghcr.io/open-webui/open-webui"],
    "ai-openwebui-podman": [
        "https://github.com/open-webui/open-webui",
        "https://ghcr.io/open-webui/open-webui",
        "https://nexgen999.github.io/PS5-Fedora-Wiki/applications/developpeur/open-webui/installation/",
    ],
    "ai-freebuff": [
        "https://freebuff.com",
        "https://github.com/CodebuffAI/freebuff",
        "https://docs.freebuff.page/install",
    ],
    "str-streamlink": ["https://streamlink.github.io"],
    "virt-virtmanager": ["https://virt-manager.org"],
    "virt-virtualbox": ["https://www.virtualbox.org"],
    "virt-distrobox": ["https://distrobox.it"],
    "virt-toolbox": ["https://github.com/containers/toolbox"],
    "mob-kdeconnect": ["https://kdeconnect.kde.org"],
    "mob-scrcpy": ["https://github.com/Genymobile/scrcpy"],
    "mob-androidtools": ["https://developer.android.com/tools/releases/platform-tools"],
    "mob-waydroid": ["https://waydro.id"],
    "gn-tweaks": ["https://gitlab.gnome.org/GNOME/gnome-tweaks"],
    "gn-dconf": ["https://gitlab.gnome.org/GNOME/dconf-editor"],
    "gn-onboard": ["https://launchpad.net/onboard"],
    "gn-adwgtk3": ["https://github.com/lassekongo83/adw-gtk3"],
    "gn-papirus": ["https://github.com/PapirusDevelopmentTeam/papirus-icon-theme"],
    "gn-bibata": ["https://github.com/ful1e5/Bibata_Cursor"],
    "gn-fonts": [
        "https://www.jetbrains.com/lp/mono/",
        "https://github.com/tonsky/FiraCode",
        "https://rsms.me/inter/",
    ],
    "sec-clamtk": ["https://github.com/dave-theunsub/clamtk"],
    "sec-clamui": ["https://clamui.com", "https://github.com/linx-systems/clamui", "https://www.clamav.net"],
    "bak-timeshift": ["https://github.com/linuxmint/timeshift"],
    "bak-rclone": ["https://rclone.org"],
    "media-codecs": ["https://rpmfusion.org/Howto/Multimedia"],
    "mail-stamp": ["https://www.tabos.org/projects/stamp/", "https://gitlab.gnome.org/jbrummer/stamp"],
    "dev-git": ["https://git-scm.com"],
    "hw-solaar": ["https://github.com/pwr-Solaar/Solaar"],
    "hw-piper": ["https://github.com/libratbag/piper"],
    "hw-keyd": ["https://github.com/rvaiya/keyd"],
    "hw-openrgb": ["https://openrgb.org"],
    "hw-cheese": ["https://gitlab.gnome.org/GNOME/cheese"],
    "mnt-trim": ["https://man7.org/linux/man-pages/man8/fstrim.8.html"],
    "mnt-dnfauto": ["https://dnf.readthedocs.io/en/latest/automatic.html"],
    "game-steam-rpm": ["https://store.steampowered.com", "https://rpmfusion.org"],
}


def T(key: str, fallback: str = "") -> str:
    return FR.get(key, fallback)


def item_title(it: catalog.Item) -> str:
    return T(it.title_key, it.title) if it.title_key else it.title


def item_desc(it: catalog.Item) -> str:
    return T(it.desc_key, "")


def icon_md(it: catalog.Item) -> str:
    spec = it.icon
    if spec.startswith("flathub:"):
        aid = spec.split(":", 1)[1]
        return (
            f'<img src="{FLATHUB_ICON.format(aid)}" width="32" height="32" '
            f'alt="Icône {item_title(it)}"> icône Flathub (`flathub:{aid}`)\n\n'
            f"Lien direct de l'icône : {FLATHUB_ICON.format(aid)}"
        )
    if spec.startswith("flatpark:"):
        aid = spec.split(":", 1)[1]
        url = f"https://flatpark.org/icons/{aid}.png"
        return (
            f'<img src="{url}" width="32" height="32" '
            f'alt="Icône {item_title(it)}"> icône FlatPark (`flatpark:{aid}`)\n\n'
            f"Lien direct de l'icône : {url}"
        )
    if spec.startswith("dash:"):
        name = spec.split(":", 1)[1]
        return (
            f'<img src="{DASH_ICON.format(name)}" width="32" height="32" '
            f'alt="Icône {item_title(it)}"> icône Dashboard Icons (`dash:{name}`)\n\n'
            f"Lien direct de l'icône : {DASH_ICON.format(name)} — catalogue : https://dashboardicons.com"
        )
    if spec.startswith("file:"):
        name = spec.split(":", 1)[1]
        found = None
        for ext in (".png", ".svg", ".jpg"):
            p = ROOT / "app/icons" / (name + ext)
            if p.is_file():
                found = str(p.relative_to(ROOT))
                break
        if found:
            return (
                f'<img src="{found}" width="32" height="32" alt="Icône {item_title(it)}"> '
                f"icône locale `file:{name}` ([{found}]({found}))"
            )
        return f"icône locale `file:{name}`"
    return f"icône système GNOME `{spec}`"


def classify(it: catalog.Item) -> str:
    steps = it.steps
    shells = [s.shell for s in steps if s.shell]
    cmds = [s.cmd for s in steps if s.cmd]
    if any("extensions.gnome.org" in (s or "") for s in shells):
        base = "Extension GNOME Shell (téléchargement automatique sur extensions.gnome.org)"
        if cmds:
            base += " + paquet RPM"
        return base
    if cmds and all(c[:1] == ("flatpak",) for c in cmds) and not shells:
        if any("flatpark" in c for c in cmds):
            return "Flatpak (FlatPark)"
        return "Flatpak (Flathub)"
    if cmds and all(c[:1] == ("dnf",) for c in cmds) and not shells:
        return "RPM (dnf)"
    joined = "\n".join(shells)
    if "/opt/appimages" in joined and "api.github.com/repos/" in joined:
        return "AppImage (dernière release GitHub)"
    if "setup.runtipi.io" in joined:
        return "Script officiel + Docker"
    if "podman run" in joined:
        return "Script + image Podman"
    if "docker run" in joined or "docker volume" in joined:
        if any(c[:1] == ("flatpak",) for c in cmds):
            return "Flatpak (Flathub) + script"
        if "dnf " in joined:
            return "RPM (script) + image Docker"
        return "Script + image Docker"
    if cmds and all(c[:1] == ("flatpak",) for c in cmds) and shells:
        return "Flatpak (Flathub) + script d'installation"
    if joined:
        if "dnf " in joined or "rpm " in joined:
            return "RPM (script d'installation)"
        if "curl " in joined or "git clone" in joined:
            return "Script (téléchargement et installation)"
        return "Script shell"
    return "Commande système"


def summarize_shell(script: str) -> list[str]:
    norm = script.replace("\\\n", " ")
    out: list[str] = []
    for line in norm.splitlines():
        m = re.search(r"dnf install [^\n;]+", line)
        if m:
            frag = re.split(r"\s[12]?>", m.group(0))[0]
            frag2 = re.sub(r"https?://[^\s'\"`]+", "", frag)
            toks = [t.strip("\\") for t in frag2.split() if not t.startswith("-")]
            pkgs = [
                t
                for t in toks[2:]
                if t and ">" not in t and "/dev/null" not in t and t not in ("&&", ";", "||", "true")
            ]
            if pkgs:
                out.append("Paquets RPM (dnf) : " + ", ".join(f"`{p}`" for p in pkgs))
        if "dnf copr enable" in line:
            out.append("Dépôt COPR : `" + line.strip().strip('"') + "`")
        if "config-manager" in line and ("addrepo" in line or "setopt" in line):
            out.append("Configuration de dépôt : `" + line.strip() + "`")
        if "yum.repos.d" in line and "cat >" in line:
            m2 = re.search(r"/etc/yum\.repos\.d/[\w.-]+", line)
            if m2:
                out.append("Dépôt RPM : `" + m2.group(0) + "`")
    urls: list[str] = []
    for u in re.findall(r"https?://[^\s'\"`)]+", script):
        if u not in urls and "$" not in u:
            urls.append(u)
    if urls:
        out.append("URL appelées par le script : " + ", ".join(f"<{u}>" for u in urls[:10]))
    svc: list[str] = []
    for m in re.finditer(r"systemctl enable --now ([^\n;|]+)", norm):
        for tok in m.group(1).split():
            tok = tok.strip('"\'')
            if tok and not tok.startswith("2>") and tok not in svc:
                svc.append(tok)
    if svc:
        out.append("Services activés : " + ", ".join(f"`{s}`" for s in svc))
    dock = re.search(r"(docker|podman) run [^\n]+", norm)
    if dock:
        engine = dock.group(1).capitalize()
        d = re.sub(r"(?:2?>)[^\s]+", "", dock.group(0))
        img = ""
        for tok in reversed(d.split()):
            if not tok.startswith("-") and '/' in tok:
                img = tok
                break
        ports = re.findall(r"-p\s+([0-9:]+)", d)
        vols = re.findall(r"-v\s+(\S+:\S+)", d)
        net = re.findall(r"--network[= ](\w+)", d)
        out.append(
            f"Conteneur {engine} : image `{img}`"
            + (f", ports `{', '.join(ports)}`" if ports else "")
            + (f", réseau `{', '.join(net)}`" if net else "")
            + (f", volumes `{', '.join(vols)}`" if vols else "")
        )
    seen: list[str] = []
    for o in out:
        if o not in seen:
            seen.append(o)
    return seen


def render_item(idx: str, it: catalog.Item, is_default: bool, page_id: str) -> str:
    lines: list[str] = []
    title = item_title(it)
    lines.append(f"#### {idx}. {title} (`{it.id}`)")
    lines.append("")
    lines.append(icon_md(it))
    lines.append("")
    desc = item_desc(it)
    if desc:
        lines.append(desc)
        lines.append("")
    badges = [T(it.badge_key)] if it.badge_key else []
    if it.extra_badge_key:
        badges.append(T(it.extra_badge_key))
    fmt = classify(it)
    default_txt = "oui, coché par défaut" if is_default else "non (optionnel)"
    if page_id == "repos" and it.id == "repo-refresh":
        default_txt = "oui, activé par défaut"
    lines.append(f"- **Format / type d'installation** : {fmt}")
    lines.append(f"- **Sélection par défaut** : {default_txt}")
    if len(badges) == 1:
        lines.append(f"- **Étiquette affichée** : {badges[0]}")
    elif badges:
        lines.append(f"- **Étiquettes affichées** : {', '.join(badges)}")
    lines.append(f"- **Identifiant interne** : `{it.id}`")
    ext_uuid = ""
    for st in it.steps:
        if st.shell and "extensions.gnome.org" in st.shell:
            found = re.search(r'UUID="([^"]+)"', st.shell)
            if found:
                ext_uuid = found.group(1)
    if ext_uuid:
        lines.append(f"- **UUID de l'extension** : `{ext_uuid}` (recherche sur <https://extensions.gnome.org/extension-query/?search={ext_uuid}>)")
    urls: list[str] = []
    if it.flathub:
        urls.append(f"Flathub : <https://flathub.org/apps/{it.flathub}>")
    for u in URLS.get(it.id, []):
        s = f"Site ou code source : <{u}>"
        if s not in urls:
            urls.append(s)
    if urls:
        lines.append("- **Liens** : " + " ; ".join(urls))
    lines.append("")
    lines.append("**Installation exécutée par le setup :**")
    lines.append("")
    details_blocks: list[str] = []
    for n, st in enumerate(it.steps, 1):
        if st.cmd:
            cmd = " ".join(shlex.quote(c) for c in st.cmd)
            lines.append(f"{n}. Commande : `{cmd}`" + (" (droits administrateur)" if st.root else ""))
            if st.label:
                lines.append(f"   - Libellé : {st.label}")
        elif st.shell:
            lines.append(f"{n}. Script shell" + (" (droits administrateur)" if st.root else ""))
            for s in summarize_shell(st.shell):
                lines.append(f"   - {s}")
            if "extensions.gnome.org" not in st.shell and len(st.shell) < 7000:
                details_blocks.append(st.shell.strip())
    lines.append("")
    for n, scr in enumerate(details_blocks, 1):
        label = "Script complet" if len(details_blocks) == 1 else f"Script complet {n}"
        lines.append("<details>")
        lines.append(f"<summary>{label}</summary>")
        lines.append("")
        lines.append("```bash")
        lines.append(scr)
        lines.append("```")
        lines.append("")
        lines.append("</details>")
        lines.append("")
    return "\n".join(lines)


DOCKER_INTRO = r"""
### Vue d'ensemble de la page Docker

| Élément | ID interne | Défaut | Format | Rôle | Accès / ports | Données persistantes |
| --- | --- | --- | --- | --- | --- | --- |
| Docker CE | `sys-docker` | **Oui** | RPM (dépôt officiel Docker) | Moteur Docker, CLI, containerd, Buildx et Compose | socket `/var/run/docker.sock` | images et volumes Docker (`/var/lib/docker`) |
| Portainer | `sys-portainer` | Non | Script + image Docker `portainer/portainer-ce:lts` | Interface web de gestion Docker | HTTPS `9443`, agent Edge `8000` | volume Docker `portainer_data` |
| Runtipi | `sys-runtipi` | Non | Script officiel + Docker | Hébergeur d'applications personnelles (conteneurs) | Installé par le script officiel | Fichiers Runtipi |

**Ce que fait exactement l'élément Docker CE :**

1. Installe `dnf-plugins-core` (pour `dnf config-manager`).
2. Ajoute le dépôt officiel Docker pour Fedora : `https://download.docker.com/linux/fedora/docker-ce.repo`.
3. Installe les paquets RPM : `docker-ce` (moteur), `docker-ce-cli` (commande `docker`), `containerd.io` (runtime de conteneurs), `docker-buildx-plugin` (Buildx), `docker-compose-plugin` (commande `docker compose`).
4. Active et démarre immédiatement le service `docker` (`systemctl enable --now docker`).
5. Ajoute l'utilisateur réel (celui qui lance le setup, via `PKEXEC_UID`) au groupe `docker` pour pouvoir utiliser Docker sans `sudo` après reconnexion.

**Portainer :** crée le volume Docker nommé `portainer_data`, puis démarre le conteneur `portainer` avec `--restart=always`. Il monte `/var/run/docker.sock` (accès au moteur Docker) et `portainer_data:/data` (base de données Portainer). L'interface est sur `https://<adresse-du-PS5>:9443` ; le port `8000` sert à l'agent Edge. Docker doit être démarré (le script tente `systemctl enable --now docker`).

**Runtipi :** vérifie/démarre Docker, puis exécute le script d'installation officiel `curl -fsSL https://setup.runtipi.io | bash`. Docker est requis.

**Bon à savoir :** Docker et Podman peuvent coexister, mais ils sont deux moteurs différents. Sur la page Podman, Podman est installé sans démon (mode conteneur sans service permanent).
"""

PODMAN_INTRO = r"""
### Vue d'ensemble de la page Podman

| Élément | ID interne | Défaut | Format | Rôle |
| --- | --- | --- | --- | --- |
| Podman | `sys-podman` | **Oui** | RPM (dépôt Fedora) + `podman-compose` | Moteur de conteneurs sans démon (daemonless), compatible avec la ligne de commande Docker ; `podman-compose` lit les fichiers `docker-compose.yml` |
| Podman Desktop | `sys-podman-desktop` | **Oui** | Flatpak (`io.podman_desktop.PodmanDesktop`) | Interface graphique pour gérer conteneurs, images, volumes et Kubernetes locaux |
| Pods | `sys-pods` | Non | Flatpak (`com.github.marhkb.Pods`) | Interface graphique légère pour les conteneurs Podman (créer, démarrer, arrêter, inspecter) |

**Ce que contient l'élément Podman :** installe les paquets RPM `podman` (moteur, commande `podman`, `podman build`, `podman run`, etc.) et `podman-compose` (orchestration via fichiers Compose). Aucun service système n'est activé : Podman fonctionne à la demande et peut tourner en mode « rootless » (sans root).

**Podman Desktop :** installé par `flatpak install -y --system --noninteractive --or-update flathub io.podman_desktop.PodmanDesktop`.

**Pods :** installé par `flatpak install -y --system --noninteractive --or-update flathub com.github.marhkb.Pods`.

**Podman et Cockpit :** la page Serveur web contient Cockpit (`sys-cockpit`) qui installe aussi `cockpit-podman` et active `podman.socket` ; Cockpit permet alors de gérer les conteneurs Podman depuis le navigateur.
"""

WEBSERVER_INTRO = r"""
### Vue d'ensemble de la page Serveur web

La page Serveur web regroupe tout ce qui concerne l'hébergement web, les bases de données, PHP, les reverse proxies et les interfaces d'administration. **Aucun élément n'est coché par défaut** : vous choisissez ce que vous voulez installer.

| Élément | ID interne | Format | Rôle | Ports par défaut | Service systemd |
| --- | --- | --- | --- | --- | --- |
| Apache (configuration complète) | `sys-apache` | RPM Fedora + configuration générée | Serveur HTTP Apache avec vhost, PHP-FPM, reverse proxy optionnel | `80` (et `443` ouvert au pare-feu) | `httpd`, `php-fpm` |
| Nginx (configuration complète) | `sys-nginx` | RPM Fedora + configuration générée | Serveur HTTP Nginx avec vhost, PHP-FPM, reverse proxy optionnel | `80` (et `443` ouvert au pare-feu) | `nginx`, `php-fpm` |
| LAMP (Apache, MariaDB, PHP) | `sys-lamp` | RPM Fedora + configuration générée | Apache + MariaDB + PHP-FPM avec le même vhost généré | `80` | `httpd`, `php-fpm`, `mariadb` |
| MariaDB | `sys-mariadb` | RPM Fedora | Serveur de base de données MariaDB | `3306` (local) | `mariadb` |
| MySQL | `sys-mysql` | RPM Fedora | Serveur de base de données MySQL Community | `3306` (local) | `mysqld` |
| PHP et extensions | `sys-php` | RPM Fedora | PHP 8+ avec PHP-FPM et extensions courantes | socket `/run/php-fpm/www.sock` | `php-fpm` |
| phpMyAdmin | `sys-phpmyadmin` | RPM Fedora (dépôt Fedora) | Interface web de gestion des bases MySQL/MariaDB | via Apache/Nginx | redémarre `httpd`/`nginx` |
| Nginx Proxy Manager (reverse proxy) | `sys-npm` | Script + image Docker `jc21/nginx-proxy-manager:latest` | Reverse proxy avec interface web et certificats Let's Encrypt | `80`, `81` (interface), `443` | conteneur Docker |
| Caddy | `sys-caddy` | RPM Fedora | Serveur web avec HTTPS automatique | `80`, `443` | `caddy` |
| Cockpit | `sys-cockpit` | RPM Fedora | Interface web d'administration du serveur (type Webmin) | `9090` (service `cockpit.socket`) | `cockpit.socket`, `podman.socket` |
| Webmin | `sys-webmin` | RPM (dépôt officiel Webmin) | Interface web complète d'administration système | `10000` | `webmin` |
| Forgejo | `sys-forgejo` | Binaire officiel (Codeberg) + systemd | Forge Git auto-hébergée (type GitHub/Gitea) | `3000` | `forgejo.service` |

### Micro-assistant de configuration (page Serveur web)

En haut de la page, un micro-assistant (4 champs `Adw.EntryRow`) enregistre les valeurs dans la configuration (`~/.config/ps5-first-run/config.json`, clé `webserver`). Elles servent à générer la configuration d'Apache, de Nginx et de LAMP au moment de l'installation.

| Champ | Clé | Valeur par défaut | Validation |
| --- | --- | --- | --- |
| Nom de domaine du site | `domain` | `ps5.local` | lettres, chiffres, points et tirets uniquement, converti en minuscules ; sinon retour au défaut |
| Email de l'administrateur | `admin` | `admin@ps5.local` | format email simple ; sinon retour au défaut |
| Dossier racine du site | `root` | `/var/www/ps5-site` | chemin absolu `/...` sans `..` ni `/` seul ; sinon retour au défaut |
| Reverse proxy (optionnel) | `proxy` | vide (désactivé) | URL `http://...` ou `https://...` valide, sans chemin ; sinon retour au défaut |

Quand le reverse proxy est renseigné, le site généré publie l'application locale à l'adresse `http://<domaine>/app/` et transmet les en-têtes `Host`, `X-Real-IP`, `X-Forwarded-For`, `X-Forwarded-Proto` (Nginx) ou utilise `ProxyPass`/`ProxyPassReverse` (Apache). Le marqueur `__PROXY__` est remplacé par l'URL saisie.

### Fichiers et services créés par Apache / Nginx / LAMP

- **Apache** : paquets `httpd`, `mod_ssl`, `php`, `php-cli`, `php-fpm`, `php-mysqlnd`, `php-gd`, `php-mbstring`, `php-xml`, `php-zip`, `php-intl` ; crée la racine si besoin, `index.html` (page « Serveur web prêt ») et `info.php` (`phpinfo()`), le vhost `/etc/httpd/conf.d/ps5-site.conf` ; active `php-fpm` et `httpd`, teste la config (`httpd -t`), redémarre les deux services ; applique le contexte SELinux `httpd_sys_content_t` et le booléen `httpd_can_network_connect` ; ouvre `http` et `https` dans firewalld s'il est actif.
- **Nginx** : paquets `nginx`, `php`, `php-cli`, `php-fpm`, `php-mysqlnd`, `php-gd`, `php-mbstring`, `php-xml`, `php-zip`, `php-intl` ; configure PHP-FPM pour l'utilisateur/groupe `nginx` (socket `/run/php-fpm/www.sock`) dans `/etc/php-fpm.d/www.conf` ; crée le site `/etc/nginx/conf.d/ps5-site.conf` et supprime `/etc/nginx/conf.d/default.conf` ; teste (`nginx -t`) ; active et redémarre `php-fpm` et `nginx` ; mêmes réglages SELinux et firewalld qu'Apache.
- **LAMP** : comme Apache, avec en plus `mariadb-server` et `mariadb`, service `mariadb` activé, et PHP connecté à MariaDB via `php-mysqlnd`.

#### Exemple de vhost Apache généré (valeurs par défaut, sans reverse proxy)

```apache
<VirtualHost *:80>
    ServerName ps5.local
    ServerAlias www.ps5.local
    ServerAdmin admin@ps5.local
    DocumentRoot "/var/www/ps5-site"

    DirectoryIndex index.php index.html
    <Directory "/var/www/ps5-site">
        Options -Indexes +FollowSymLinks
        AllowOverride All
        Require all granted
    </Directory>

    <FilesMatch \.php$>
        SetHandler "proxy:unix:/run/php-fpm/www.sock|fcgi://localhost"
    </FilesMatch>

    ErrorLog /var/log/httpd/ps5.local-error.log
    CustomLog /var/log/httpd/ps5.local-access.log combined
</VirtualHost>
```

Bloc ajouté quand un reverse proxy est configuré (exemple `http://127.0.0.1:3000`) :

```apache
    ProxyPass "/app/" "http://127.0.0.1:3000/"
    ProxyPassReverse "/app/" "http://127.0.0.1:3000/"
    <Location "/app/">
        Require all granted
    </Location>
```

#### Exemple de vhost Nginx généré (valeurs par défaut, sans reverse proxy)

```nginx
server {
    listen 80;
    server_name ps5.local www.ps5.local;

    root /var/www/ps5-site;
    index index.php index.html;
    server_tokens off;

    add_header X-Content-Type-Options "nosniff" always;
    add_header X-Frame-Options "SAMEORIGIN" always;
    add_header Referrer-Policy "strict-origin-when-cross-origin" always;

    location / {
        try_files $uri $uri/ /index.php?$args;
    }

    location ~ \.php$ {
        try_files $uri =404;
        fastcgi_pass unix:/run/php-fpm/www.sock;
        fastcgi_index index.php;
        include fastcgi_params;
        fastcgi_param SCRIPT_FILENAME $document_root$fastcgi_script_name;
    }
}
```

Bloc ajouté quand un reverse proxy est configuré (exemple `http://127.0.0.1:3000`) :

```nginx
    location /app/ {
        proxy_pass http://127.0.0.1:3000/;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
    }
```

### Détails des interfaces d'administration

- **Cockpit** : installe `cockpit`, `cockpit-podman`, `cockpit-storaged` et `cockpit-networkmanager`, active `cockpit.socket` (port 9090) et `podman.socket`, puis ajoute le service `cockpit` à firewalld s'il est actif. Accès : `https://<adresse-du-PS5>:9090`.
- **Webmin** : ajoute le dépôt YUM officiel `https://download.webmin.com/download/yum` (clé GPG `RPM-GPG-KEY-webmin`), installe `webmin`, active `webmin.service` et ouvre le port `10000/tcp` dans firewalld s'il est actif. Accès : `https://<adresse-du-PS5>:10000`.
- **Nginx Proxy Manager** : crée `/opt/nginx-proxy-manager/data` et `/opt/nginx-proxy-manager/letsencrypt`, démarre le conteneur `nginx-proxy-manager` (`--restart=always`) avec les ports `80`, `81` et `443` et les deux dossiers montés (`/data`, `/etc/letsencrypt`). Interface : `http://<adresse-du-PS5>:81`.
- **Forgejo** : récupère la dernière version sur l'API Codeberg, crée l'utilisateur système `git`, installe le binaire dans `/usr/local/bin/forgejo`, écrit la configuration `/etc/forgejo/app.ini` (SQLite dans `/var/lib/forgejo/forgejo.db`, port HTTP 3000) si elle n'existe pas, installe et active `forgejo.service`. Accès : `http://<adresse-du-PS5>:3000`. Les mises à jour se font en relançant l'élément.
"""

SYSCOMPONENTS_INTRO = r"""
### Vue d'ensemble de la page Langages et outils

Cette page installe les composants de développement. Elle se trouve **après** Docker, Podman et Serveur web dans l'ordre du setup.

| Élément | ID interne | Défaut | Format | Paquets / commandes | Rôle |
| --- | --- | --- | --- | --- | --- |
| Outils de compilation | `sys-buildtools` | **Oui** | RPM (dnf) | `gcc`, `gcc-c++`, `make`, `cmake`, `git` | Compilateurs C/C++, Make, CMake et Git |
| Python 3 et pip | `sys-python` | **Oui** | RPM (dnf) | `python3`, `python3-pip`, `python3-virtualenv` | Interpréteur Python 3, gestionnaire de paquets pip et environnements virtuels |
| Node.js et npm | `sys-node` | Non | RPM (dnf) | `nodejs`, `npm` | Environnement JavaScript côté serveur et gestionnaire npm |
| pnpm | `sys-pnpm` | Non | RPM + script npm | `nodejs`, `npm`, puis `npm install -g pnpm` | Gestionnaire de paquets Node.js rapide et économe en espace |
| Bun | `sys-bun` | Non | RPM + script npm | `nodejs`, `npm`, puis `npm install -g bun` | Runtime JavaScript/TypeScript et gestionnaire de paquets Bun |
| OpenJDK 21 | `sys-java` | Non | RPM (dnf) | `java-21-openjdk` | Environnement d'exécution et de développement Java 21 |
| Go | `sys-go` | Non | RPM (dnf) | `golang` | Compilateur et outils Go |
| Rust et Cargo | `sys-rust` | Non | RPM (dnf) | `rust`, `cargo` | Compilateur Rust et gestionnaire Cargo |
| Ruby | `sys-ruby` | Non | RPM (dnf) | `ruby`, `ruby-devel` | Interpréteur Ruby et en-têtes de développement |

Tous les paquets viennent des dépôts Fedora standard (aucun dépôt externe n'est nécessaire sur cette page). `pnpm` et `bun` installent d'abord `nodejs` et `npm`, puis ajoutent l'outil globalement avec npm.
"""

MANUAL_INTRO = {
    "docker": DOCKER_INTRO,
    "podman": PODMAN_INTRO,
    "webserver": WEBSERVER_INTRO,
    "syscomponents": SYSCOMPONENTS_INTRO,
}

PAGE_NOTES = {
    "welcome": "Page d'accueil (logo Fedora, présentation, version). Aucun élément à installer.",
    "language": "Choix de la langue de l'interface (français ou anglais). La langue est appliquée immédiatement et enregistrée dans la configuration.",
    "links": "Liens utiles vers les dépôts GitHub PS5 Fedora, le wiki, Fedora, GNOME Extensions, Flathub, RPM Fusion, Terra et negativo17. Aucun élément à installer.",
    "verify": "Vérification finale : état du réseau, de l'audio, du GPU, de la manette et du ventilateur, puis bouton de redémarrage.",
    "finish": "Récapitulatif des éléments installés, option pour masquer le démarrage automatique, relance du setup et désinstallation de l'assistant.",
}


def main() -> None:
    pages = registry.ordered_pages()
    total_items = sum(len(getattr(m, "ITEM_IDS", None) or []) for m in pages)
    out: list[str] = []
    out.append("# Toutes les applications, composants et services du PS5 Fedora First Run Assistant")
    out.append("")
    out.append(
        f"Documentation complète générée à partir du code source (version **{VERSION}**) : "
        f"**{len(pages)} pages**, **{total_items} éléments sélectionnables** (dont `repo-refresh`, "
        "interrupteur de la page Dépôts). Chaque élément est présenté avec son icône, son format "
        "(RPM, Flatpak, AppImage, Docker, extension GNOME ou script), ses liens et exactement ce que le setup installe."
    )
    out.append("")
    out.append(
        "L'interface est proposée en **38 langues** (français, anglais, allemand, espagnol, italien, portugais, russe, ukrainien, "
        "polonais, néerlandais, roumain, grec, turc, arabe, arabe marocain, hébreu, persan, ourdou, hindi, bengali, marathi, "
        "tamoul, télougou, gujarati, kannada, pendjabi, chinois simplifié, chinois traditionnel, japonais, coréen, vietnamien, "
        "thaï, indonésien, malais, filipino, swahili, haoussa, amharique) avec un repli automatique sur l'anglais : "
        "`app/langs/<code>.json` et `app/frun/i18n.py`."
    )
    out.append("")
    out.append("## Légende")
    out.append("")
    out.append("- **RPM (dnf)** : paquet installé par `dnf` depuis les dépôts Fedora, RPM Fusion, Terra, negativo17, COPR ou un dépôt tiers ajouté par le script.")
    out.append("- **Flatpak (Flathub)** : application installée par `flatpak install -y --system --noninteractive --or-update flathub <app-id>`. Le lien Flathub et l'icône Flathub sont donnés pour chaque application.")
    out.append("- **Flatpak (FlatPark)** : application installée depuis le dépôt FlatPark (`https://dl.flatpark.org/flatpark.flatpakrepo`) par `flatpak install -y --system --noninteractive --or-update flatpark <app-id>`. Le dépôt FlatPark doit être ajouté à la page Dépôts.")
    out.append("- **AppImage (dernière release GitHub)** : le script interroge l'API GitHub, télécharge l'AppImage `x86_64`, l'installe dans `/opt/appimages/<nom>.AppImage`, crée le lien `/usr/local/bin/<nom>` et l'entrée de menu `.desktop` avec l'icône Flathub.")
    out.append("- **Docker** : image de conteneur lancée avec `docker run` (l'élément Docker CE est requis).")
    out.append("- **Extension GNOME Shell** : téléchargement de la version compatible avec le shell depuis `extensions.gnome.org`, installation dans `/usr/share/gnome-shell/extensions/<uuid>` et activation via `dconf` (base système `/etc/dconf/db/local.d/00-ps5-extensions`).")
    out.append("- **Script shell** : suite de commandes exécutées avec les droits administrateur (dépôts, téléchargements, services systemd, fichiers de configuration). Le script complet est fourni quand il est utile.")
    out.append("- **Icônes** : `flathub:<app-id>` = icône téléchargée depuis Flathub (`dl.flathub.org`) ; `flatpark:<app-id>` = icône FlatPark (`flatpark.org/icons`) ; `dash:<nom>` = icône Dashboard Icons (`dashboardicons.com`) ; `file:<nom>` = icône locale de `app/icons` ; un nom symbolic = icône du thème GNOME.")
    out.append("- **Badges** : « Recommandé », « Obligatoire », « Optionnel », « Docker requis », « RPM Fusion requis », « Terra requis », « Codecs », « Actif par défaut ».")
    out.append("")
    out.append("## Sommaire des pages")
    out.append("")
    out.append("| N° | Ordre | Page | ID | Éléments | Sélectionnés par défaut |")
    out.append("| --- | --- | --- | --- | --- | --- |")
    for i, m in enumerate(pages, 1):
        ids = list(getattr(m, "ITEM_IDS", None) or [])
        defaults = list(getattr(m, "DEFAULTS", []) or [])
        if m.ID == "repos":
            defaults = [x for x in defaults if x != "repo-refresh"] + ["repo-refresh (interrupteur)"]
        shown = len(ids) + (1 if m.ID == "repos" else 0)
        out.append(
            f"| {i} | {m.ORDER} | {T(m.TITLE_KEY) if m.TITLE_KEY else 'Bienvenue'} | `{m.ID}` | {shown} | "
            f"{', '.join('`' + d + '`' for d in defaults) if defaults else 'aucun'} |"
        )
    out.append("")
    out.append("## Détail par catégorie et par page")
    out.append("")
    for i, m in enumerate(pages, 1):
        title = T(m.TITLE_KEY) if m.TITLE_KEY else "Bienvenue"
        subtitle = T(f"page.{m.ID}.subtitle", "")
        out.append(f"### {i}. {title} (`{m.ID}`, ordre {m.ORDER})")
        out.append("")
        if subtitle:
            out.append(subtitle)
            out.append("")
        if m.ID in PAGE_NOTES:
            out.append(PAGE_NOTES[m.ID])
            out.append("")
        ids = list(getattr(m, "ITEM_IDS", None) or [])
        if m.ID == "repos":
            ids.append("repo-refresh")
        defaults = set(getattr(m, "DEFAULTS", []) or [])
        if m.ID in MANUAL_INTRO:
            out.append(MANUAL_INTRO[m.ID].strip())
            out.append("")
            out.append("### Liste détaillée des éléments de la page")
            out.append("")
        if not ids:
            continue
        if m.ID == "gnome":
            tools = getattr(m, "TOOL_IDS", [])
            exts = getattr(m, "EXTENSION_IDS", [])
            out.append(
                "La page est divisée en deux groupes : **Outils GNOME** (thèmes, curseurs, polices, clavier virtuel, Wardrobe) "
                "puis **Extensions GNOME Shell**. Toutes les extensions utilisent le même mécanisme d'installation décrit dans la légende."
            )
            out.append("")
            ordered_ids = [x for x in tools + exts if x in ids] + [x for x in ids if x not in tools + exts]
        else:
            ordered_ids = ids
        for j, iid in enumerate(ordered_ids, 1):
            it = catalog.get(iid)
            if it is None:
                out.append(f"#### {i}.{j}. `{iid}` — élément introuvable dans le catalogue")
                out.append("")
                continue
            out.append(render_item(f"{i}.{j}", it, iid in defaults, m.ID))
        out.append("---")
        out.append("")
    doc = "\n".join(out).rstrip() + "\n"
    (ROOT / "all-apps.md").write_text(doc, encoding="utf-8")
    print("written", len(doc), "chars", len(doc.splitlines()), "lines", total_items, "items")


if __name__ == "__main__":
    main()
