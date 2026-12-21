#!/usr/bin/env python3
"""Génère mockup/index.html : maquette visuelle de l'assistant (style libadwaita).

Usage : python3 tools/gen_mockup.py
"""

from __future__ import annotations

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def _embed_svg(svg: str, view_box: str) -> str:
    """Prépare un SVG pour l'intégration dans la page (viewBox + taille fluide)."""
    head_end = svg.index(">", svg.index("<svg"))
    head, rest = svg[:head_end], svg[head_end:]
    head = re.sub(r'\swidth="[^"]*"', "", head, count=1)
    head = re.sub(r'\sheight="[^"]*"', "", head, count=1)
    head += f' viewBox="{view_box}" preserveAspectRatio="xMidYMid meet"'
    return head + rest


LOGO = _embed_svg((ROOT / "app/icons/fedora-logo.svg").read_text(encoding="utf-8"), "0 0 267 267")
APPICON = _embed_svg((ROOT / "app/icons/ps5-first-run.svg").read_text(encoding="utf-8"), "0 0 267 267")
VERSION = (ROOT / "app/version.txt").read_text(encoding="utf-8").strip()

FH = "https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/{}.png"

ICON_SERVER = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="#1c71d8" stroke-width="1.8"><rect x="4" y="4" width="16" height="6" rx="2"/><rect x="4" y="14" width="16" height="6" rx="2"/><circle cx="8" cy="7" r=".8" fill="#1c71d8"/><circle cx="8" cy="17" r=".8" fill="#1c71d8"/></svg>'
ICON_DOWNLOAD = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="#1c71d8" stroke-width="1.8" stroke-linecap="round"><path d="M12 4v10"/><path d="M8 11l4 4 4-4"/><path d="M5 19h14"/></svg>'
ICON_VIDEO = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="#1c71d8" stroke-width="1.8" stroke-linejoin="round"><rect x="3" y="5" width="18" height="14" rx="3"/><path d="M10 9.5l5 2.5-5 2.5z" fill="#1c71d8"/></svg>'
ICON_UPDATE = '<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="#1c71d8" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M20 12a8 8 0 1 1-2.3-5.6"/><path d="M20 4v5h-5"/></svg>'
ICON_INFO = '<svg viewBox="0 0 24 24" width="17" height="17" fill="none" stroke="#1c71d8" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9"/><path d="M12 11v5"/><circle cx="12" cy="8" r=".7" fill="#1c71d8"/></svg>'
ICON_PACKAGE = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="#1c71d8" stroke-width="1.8" stroke-linejoin="round"><path d="M12 3l8 4.5v9L12 21l-8-4.5v-9z"/><path d="M12 12l8-4.5M12 12L4 7.5M12 12v9"/></svg>'
ICON_REFRESH = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="#1c71d8" stroke-width="1.8" stroke-linecap="round"><path d="M20 12a8 8 0 1 1-2.34-5.66"/><path d="M20 4v5h-5"/></svg>'
ICON_GLOBE = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="#1c71d8" stroke-width="1.8"><circle cx="12" cy="12" r="8.5"/><path d="M3.5 12h17M12 3.5c3 2.6 3 14.4 0 17M12 3.5c-3 2.6-3 14.4 0 17"/></svg>'
ICON_INFO = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="#5e5c64" stroke-width="1.8"><circle cx="12" cy="12" r="8.5"/><path d="M12 11v5" stroke-linecap="round"/><circle cx="12" cy="8" r="1" fill="#5e5c64"/></svg>'
ICON_LINK = '<svg viewBox="0 0 24 24" width="16" height="16" fill="none" stroke="#8a8a8a" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round"><path d="M14 5h5v5"/><path d="M19 5l-8 8"/><path d="M18 14v4a1 1 0 0 1-1 1H6a1 1 0 0 1-1-1V7a1 1 0 0 1 1-1h4"/></svg>'
ICON_CHECK = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="#2ec27e" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><circle cx="12" cy="12" r="9" stroke="#2ec27e" fill="rgba(46,194,126,.12)"/><path d="M8 12.3l2.7 2.7L16 9.6"/></svg>'
ICON_TERM = '<svg viewBox="0 0 24 24" width="14" height="14" fill="none" stroke="#9aa0a6" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M5 7l5 5-5 5"/><path d="M12 17h7"/></svg>'


def flathub_icon(app_id: str, fallback: str) -> str:
    return (
        '<span class="icon-wrap app">'
        f'<img src="{FH.format(app_id)}" alt="" onerror="this.style.display=\'none\';this.parentElement.classList.add(\'noimg\')">'
        f'<span class="fallback">{fallback}</span></span>'
    )


def sym_icon(svg: str) -> str:
    return f'<span class="icon-wrap sym">{svg}</span>'


def check(checked: bool) -> str:
    return f'<span class="check{" checked" if checked else ""}"></span>'


def row(
    icon: str,
    title: str,
    desc: str,
    *,
    checked: bool | None = None,
    badge: str = "",
    badge_cls: str = "",
    switch: bool | None = None,
    trailing: str | None = None,
) -> str:
    badge_html = f'<span class="badge {badge_cls}">{badge}</span>' if badge else ""
    if switch is not None:
        control = f'<span class="switch{" on" if switch else ""}"><span class="knob"></span></span>'
    elif trailing is not None:
        control = trailing
    else:
        control = check(bool(checked))
    desc_html = f'<div class="row-desc">{desc}</div>' if desc else ""
    return (
        '<div class="row">'
        f"{icon}"
        f'<div class="row-text"><div class="row-title">{title}</div>{desc_html}</div>'
        f'<div class="row-end">{badge_html}{control}</div>'
        "</div>"
    )


def linkrow(icon: str, title: str, desc: str) -> str:
    icon_html = icon if icon.startswith("<span") else f'<span class="icon-wrap sym">{icon}</span>'
    return (
        '<div class="row">'
        f"{icon_html}"
        f'<div class="row-text"><div class="row-title">{title}</div><div class="row-desc">{desc}</div></div>'
        f'<div class="row-end">{ICON_LINK}</div></div>'
    )


def window(
    subtitle: str,
    content: str,
    *,
    footer_back: str | None = "Retour",
    step: str = "",
    footer_next: str | None = "Suivant",
    next_disabled: bool = False,
    back_disabled: bool = False,
    footer: bool = True,
) -> str:
    back = (
        f'<button class="btn flat{" disabled" if back_disabled else ""}">{footer_back}</button>'
        if footer_back is not None
        else "<span></span>"
    )
    nxt = (
        f'<button class="btn primary{" disabled" if next_disabled else ""}">{footer_next}</button>'
        if footer_next is not None
        else "<span></span>"
    )
    footer_html = ""
    if footer:
        footer_html = (
            '<div class="footer"><div class="footer-sep"></div>'
            f'<div class="footer-bar">{back}<div class="step">{step}</div>{nxt}</div></div>'
        )
    return (
        '<div class="window">'
        '<div class="titlebar"><div class="tb-side"></div>'
        f'<div class="tb-titles"><div class="tb-title">PS5 Fedora - First Run Assistant</div><div class="tb-sub">{subtitle}</div></div>'
        f'<div class="tb-side end"><span class="tb-icon">{ICON_UPDATE}</span><span class="tb-icon">{ICON_INFO}</span><span class="version-pill">v{VERSION}</span></div></div>'
        f'<div class="content">{content}</div>{footer_html}</div>'
    )


# ------------------------------------------------------------------ écrans

WELCOME = f"""
<div class="welcome">
  <div class="hero-logo">{LOGO}</div>
  <div class="hero-title">Bienvenue dans PS5 Fedora</div>
  <div class="hero-sub">Quelques étapes pour un système prêt à l'emploi.</div>
  <div class="hero-body">Cet assistant ajoute les dépôts, les applications et les outils essentiels à votre Fedora.
  Choisissez ce que vous voulez installer à chaque page, puis suivez l'installation dans le terminal intégré.
  Vous pourrez relancer l'assistant à tout moment.</div>
  <div class="badge chip">Essentiel&nbsp; • &nbsp;Dépôts&nbsp; • &nbsp;Navigateurs&nbsp; • &nbsp;Bureautique&nbsp; • &nbsp;Multimédia&nbsp; • &nbsp;Jeux&nbsp; • &nbsp;Proton  •  Développement&nbsp; • &nbsp;Liens utiles&nbsp; • &nbsp;Apps nexgen999</div>
  <div class="tiny">First Run Assistant v{VERSION}</div>
</div>
"""

LANGUAGE = f"""
<div class="page">
  <div class="page-title">Langue de l'interface</div>
  <div class="page-sub">Choisissez la langue utilisée par l'assistant.</div>
  <div class="group">
    <div class="row">
      <span class="icon-wrap sym">{ICON_GLOBE}</span>
      <div class="row-text"><div class="row-title">Langue</div><div class="row-desc">La langue s'applique immédiatement à toutes les pages.</div></div>
      <div class="row-end"><span class="combo">Français <span class="caret">▾</span></span></div>
    </div>
  </div>
  <div class="group">
    <div class="row plain">
      <span class="icon-wrap sym">{ICON_INFO}</span>
      <div class="row-text"><div class="row-title">Modifiable plus tard</div><div class="row-desc">Vous pourrez changer la langue à tout moment en relançant l'assistant.</div></div>
    </div>
  </div>
</div>
"""

REPOS = f"""
<div class="page">
  <div class="page-title">Dépôts RPM et Flatpak</div>
  <div class="page-sub">Ajoutez les dépôts recommandés pour Fedora 45, les codecs et les applications Flatpak. Les dépôts sont ensuite actualisés.</div>
  <div class="group">
    <div class="group-head"><span>Dépôts</span><span class="badge">5 sélectionné(s)</span></div>
    {row(sym_icon(ICON_SERVER), "RPM Fusion Free", "Dépôt RPM Fusion Free : paquets libres, pilotes et multimédia.", checked=True, badge="Recommandé", badge_cls="ok")}
    {row(sym_icon(ICON_SERVER), "RPM Fusion Nonfree", "Dépôt RPM Fusion Nonfree : pilotes propriétaires et logiciels non libres.", checked=True, badge="Recommandé", badge_cls="ok")}
    {row(sym_icon(ICON_VIDEO), "Fedora Cisco OpenH264", "Dépôt Fedora Cisco OpenH264 pour la lecture vidéo H.264.", checked=True)}
    {row(sym_icon(ICON_PACKAGE), "Flatpak", "Installe Flatpak, la technologie d'applications isolées.", checked=True, badge="Recommandé", badge_cls="ok")}
    {row(sym_icon(ICON_DOWNLOAD), "Flathub", "Ajoute le magasin Flathub, source de la plupart des applications.", checked=True, badge="Recommandé", badge_cls="ok")}
    {row(sym_icon(ICON_SERVER), "Terra", "Dépôt tiers Terra : paquets récents et outils supplémentaires.", checked=False, badge="Optionnel")}
    {row(sym_icon(ICON_VIDEO), "negativo17 Multimedia", "Dépôt tiers negativo17 Multimedia : codecs et pilotes multimédias.", checked=False, badge="Codecs")}
  </div>
  <div class="group">
    {row(sym_icon(ICON_REFRESH), "Actualiser les dépôts après l'ajout", "Met à jour la liste des paquets DNF et les informations Flatpak.", switch=True)}
  </div>
</div>
"""

BROWSERS = f"""
<div class="page">
  <div class="page-title">Navigateurs web</div>
  <div class="page-sub">Choisissez un ou plusieurs navigateurs. Les versions Flatpak incluent les codecs audio et vidéo.</div>
  <div class="group">
    <div class="group-head"><span>Navigateurs</span><span class="badge">2 sélectionné(s)</span></div>
    {row(flathub_icon("com.opera.Opera", "O"), "Opera", "Navigateur Opera avec blocage des publicités et VPN intégré.", checked=False)}
    {row(flathub_icon("com.opera.opera-gx", "GX"), "Opera GX", "Le navigateur Opera GX pensé pour les joueurs, avec limiteurs de réseau et de mémoire.", checked=False)}
    {row(flathub_icon("org.mozilla.firefox", "F"), "Firefox", "Le navigateur libre de Mozilla, avec protection renforcée contre le pistage.", checked=True, badge="Recommandé", badge_cls="ok")}
    {row(flathub_icon("com.brave.Browser", "B"), "Brave", "Navigateur rapide axé sur la vie privée et le blocage des publicités.", checked=True)}
    {row(flathub_icon("com.google.Chrome", "C"), "Google Chrome", "Navigateur Google Chrome avec la synchronisation des comptes Google.", checked=False)}
    {row(flathub_icon("org.chromium.Chromium", "Cr"), "Chromium", "Navigateur Chromium libre et open source, sans services Google.", checked=False)}
    {row(flathub_icon("com.vivaldi.Vivaldi", "V"), "Vivaldi", "Navigateur Vivaldi très personnalisable, avec onglets empilés et panneaux latéraux.", checked=False)}
  </div>
</div>
"""

INSTALL = f"""
<div class="page">
  <div class="page-title">Installation</div>
  <div class="page-sub">Suivez l'avancement dans le journal ci-dessous. La barre de progression indique les étapes terminées.</div>
  <div class="terminal">
    <div class="term-head">{ICON_TERM}<span>ps5-first-run — terminal</span></div>
    <div class="term-body">
      <div class="t-section">━━━ RPM Fusion Free ━━━</div>
      <div class="t-cmd">$ sudo bash -c "dnf install -y https://mirrors.rpmfusion.org/free/fedora/rpmfusion-free-release-$(rpm -E %fedora).noarch.rpm"</div>
      <div class="t-out">Importing GPG key 0xE06F8ECD:</div>
      <div class="t-out">Complete!</div>
      <div class="t-ok">✓ OK</div>
      <div class="t-blank"></div>
      <div class="t-section">━━━ RPM Fusion Nonfree ━━━</div>
      <div class="t-cmd">$ sudo bash -c "dnf install -y https://mirrors.rpmfusion.org/nonfree/fedora/rpmfusion-nonfree-release-$(rpm -E %fedora).noarch.rpm"</div>
      <div class="t-ok">✓ OK</div>
      <div class="t-blank"></div>
      <div class="t-section">━━━ Flathub ━━━</div>
      <div class="t-cmd">$ sudo flatpak remote-add --if-not-exists --system flathub https://flathub.org/repo/flathub.flatpakrepo</div>
      <div class="t-ok">✓ OK</div>
      <div class="t-blank"></div>
      <div class="t-section">━━━ Firefox ━━━</div>
      <div class="t-cmd">$ sudo flatpak install -y --system --noninteractive --or-update flathub org.mozilla.firefox</div>
      <div class="t-out">Installing… 100%</div>
    </div>
  </div>
  <div class="progress-label">6 sur 9 étapes</div>
  <div class="progress"><div class="progress-fill" style="width:66.6%"></div></div>
</div>
"""

FEDORA_SYM = f'<span class="icon-wrap sym fed">{LOGO}</span>'

LINKS = f"""
<div class="page">
  <div class="page-title">Liens utiles</div>
  <div class="page-sub">Retrouvez les dépôts GitHub PS5 Fedora, le wiki, la documentation et les dépôts recommandés. Chaque ligne ouvre le lien dans votre navigateur.</div>
  <div class="group">
    <div class="group-head"><span>Dépôts GitHub PS5 Fedora (nexgen999)</span></div>
    {linkrow(ICON_LINK, "PS5-Fedora", "Projet principal PS5 Fedora : présentation, images et actualités.")}
    {linkrow(ICON_LINK, "PS5-Fedora Desktop Edition", "Édition bureau : scripts de construction de l'image Fedora pour PS5.")}
    {linkrow(ICON_LINK, "PS5-Fedora Gaming Center", "Gaming Center : émulateurs, catalogues et plugins de jeu.")}
    {linkrow(ICON_LINK, "PS5-Fedora System Manager", "System Manager : DNF, Flatpak, dépôts et maintenance du système.")}
    {linkrow(ICON_LINK, "PS5-Fedora Guides", "Guides d'installation, d'optimisation et de maintenance.")}
    {linkrow(ICON_LINK, "PS5-Fedora Wiki", "Wiki du projet PS5 Fedora.")}
  </div>
  <div class="group">
    <div class="group-head"><span>Fedora et PS5 Linux</span></div>
    {linkrow(FEDORA_SYM, "Fedora Project", "Site officiel de Fedora.")}
    {linkrow(FEDORA_SYM, "Fedora Wiki", "Wiki officiel du projet Fedora.")}
    {linkrow(FEDORA_SYM, "Documentation Fedora", "Documentation officielle de Fedora.")}
    {linkrow(ICON_LINK, "GNOME Extensions", "Extensions pour le bureau GNOME.")}
  </div>
</div>
"""

FINISH = f"""
<div class="page finish">
  <div class="finish-hero">
    <div class="finish-icon">{APPICON}</div>
    <div class="hero-title">Votre Fedora est prêt !</div>
    <div class="hero-sub">8 éléments installés avec l'assistant.</div>
  </div>
  <div class="group">
    <div class="group-head"><span>Éléments installés</span></div>
    {row(flathub_icon("org.mozilla.firefox", "F"), "Firefox", "", trailing="")}
    {row(flathub_icon("io.github.kolunmi.Bazaar", "B"), "Bazaar", "", trailing="")}
    {row(flathub_icon("org.videolan.VLC", "V"), "VLC", "", trailing="")}
    {row(flathub_icon("com.valvesoftware.Steam", "S"), "Steam", "", trailing="")}
  </div>
  <div class="group">
    {row(sym_icon(ICON_CHECK), "Ne plus afficher au démarrage", "L'assistant ne s'ouvrira plus automatiquement à l'ouverture de session. Vous pourrez toujours le lancer depuis le menu des applications.", switch=True)}
  </div>
  <div class="finish-buttons">
    <button class="btn pill">Relancer le setup</button>
    <button class="btn pill danger">Désinstaller l'application</button>
    <button class="btn pill primary">Terminer</button>
  </div>
  <div class="tiny center">First Run Assistant v{VERSION}</div>
</div>
"""

ESSENTIALS = f"""
<div class="page">
  <div class="page-title">PS5 Essentiel</div>
  <div class="page-sub">Réglages indispensables sur PS5 : ventilation et boost (ps5-linux-tools) et contrôle du matériel.</div>
  <div class="group">
    <div class="group-head"><span>Ventilation et boost (obligatoire)</span></div>
    {row('<span class="icon-wrap ps5tile"><img src="assets/playstation5.png" alt=""></span>', "ps5-linux-tools — Ventilation et boost", "Installe ps5-linux-tools avec ses dépendances, active ps5fan.service et ps5boost.service et crée ps5-performance.service (ventilateur et boost sur on au démarrage).", badge="Obligatoire", trailing='<span class="status warn">Non installé — sera installé automatiquement</span>')}
  </div>
  <div class="group">
    {row('<span class="icon-wrap app"><img src="assets/ps5-hwcon.png" alt=""></span>', "PS5 Hardware Control", "Contrôle du matériel PS5 : ventilateur, fréquences CPU/GPU, LED. Installation sans mot de passe.", trailing=f'<span class="status">Non installé</span>{check(True)}')}
  </div>
</div>
"""

DEVAPPS = f"""
<div class="page">
  <div class="dev-hero">
    <img class="dev-avatar" src="assets/nexgen999.jpg" alt="nexgen999">
    <div class="dev-handle">nexgen999</div>
    <div class="page-title center">Applications recommandées par nexgen999</div>
    <div class="page-sub center">Applications PS5 Fedora créées par le développeur de l'assistant.</div>
  </div>
  <div class="group">
    {row('<span class="icon-wrap app"><img src="assets/ps5-manager.png" alt=""></span>', "PS5 Fedora Manager", "Gestionnaire tout-en-un pour PS5 Fedora : paquets, Flatpak, services, mises à jour et réglages système.", checked=False)}
    {row('<span class="icon-wrap app"><img src="assets/gaming-center.png" alt=""></span>', "PS5 Fedora Gaming Center", "Centre de jeux : émulateurs, launchers et outils gaming regroupés dans une seule application.", checked=False)}
    {row('<span class="icon-wrap app"><img src="assets/system-manager.png" alt=""></span>', "PS5 Fedora System Manager", "Maintenance complète de Fedora : DNF, Flatpak, Pacman, dépôts, AppImages et système.", checked=False)}
  </div>
</div>
"""

SCREENS = [
    ("welcome", "Accueil", window("", WELCOME, footer_back=None, footer_next="Commencer")),
    ("language", "Langue", window("Langue de l'interface", LANGUAGE, step="Étape 2 sur 14", footer_next="Suivant")),
    ("essentials", "PS5 Essentiel", window("PS5 Essentiel", ESSENTIALS, step="Étape 3 sur 14", footer_next="Installer")),
    ("devapps", "Apps nexgen999", window("Applications recommandées par nexgen999", DEVAPPS, step="Étape 4 sur 14", footer_next="Suivant")),
    ("repos", "Dépôts", window("Dépôts RPM et Flatpak", REPOS, step="Étape 5 sur 14", footer_next="Installer")),
    ("browsers", "Navigateurs", window("Navigateurs web", BROWSERS, step="Étape 7 sur 14", footer_next="Installer")),
    ("install", "Installation", window("Installation", INSTALL, step="6 sur 9 étapes", footer_next="Continuer", next_disabled=True, back_disabled=True)),
    ("links", "Liens utiles", window("Liens utiles", LINKS, step="Étape 14 sur 14", footer_next="Suivant")),
    ("finish", "Fin du setup", window("Setup terminé", FINISH, footer=False)),
]

CSS = """
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body {
  font-family: "Cantarell", "Adwaita Sans", "Inter", "Segoe UI", system-ui, -apple-system, sans-serif;
  color: #1e1e1e;
  background: #eef1f5;
  -webkit-font-smoothing: antialiased;
}
.gallery-header { max-width: 1280px; margin: 0 auto; padding: 26px 28px 6px 28px; }
.gallery-header h1 { font-size: 22px; margin: 0 0 4px 0; letter-spacing: -0.02em; }
.gallery-header p { margin: 0 0 14px 0; color: #66707c; font-size: 14px; }
.gallery-nav { display: flex; flex-wrap: wrap; gap: 8px; }
.gallery-nav button {
  border: 1px solid rgba(0,0,0,.10); background: #ffffff; color: #1e1e1e;
  border-radius: 999px; padding: 6px 14px; font-size: 13px; font-weight: 600; cursor: pointer;
}
.gallery { max-width: 1280px; margin: 0 auto; padding: 18px 28px 60px 28px; display: flex; flex-direction: column; align-items: center; gap: 34px; }
body.single { background: radial-gradient(1200px 700px at 50% 0%, #f7f9fc 0%, #e4e9f0 55%, #d7dee8 100%); }
body.single .gallery-header, body.single .screen-caption { display: none; }
body.single .gallery { padding: 28px; min-height: 100vh; justify-content: center; }
.screen { width: 940px; max-width: 100%; }
.screen-caption { margin-top: 10px; font-size: 13px; font-weight: 700; color: #5d6875; text-align: center; }

.window {
  width: 940px; height: 740px; max-width: 100%;
  background: #fafafa; border-radius: 16px; overflow: hidden;
  box-shadow: 0 24px 60px rgba(32, 52, 86, .18), 0 2px 6px rgba(32, 52, 86, .10), 0 0 0 1px rgba(0,0,0,.06);
  display: flex; flex-direction: column;
}
.titlebar { height: 54px; flex: 0 0 54px; display: flex; align-items: center; gap: 12px; padding: 0 14px; background: #f2f2f2; border-bottom: 1px solid rgba(0,0,0,.07); }
.tb-side { width: 96px; display: flex; }
.tb-side.end { justify-content: flex-end; }
.tb-titles { flex: 1; text-align: center; min-width: 0; }
.tb-title { font-size: 14.5px; font-weight: 700; white-space: nowrap; }
.tb-sub { font-size: 11.5px; color: #737373; height: 15px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.tb-icon { width: 26px; height: 26px; display: flex; align-items: center; justify-content: center; border-radius: 8px; background: rgba(28,113,216,.10); margin-left: 6px; }
.version-pill { border-radius: 999px; padding: 3px 11px; font-size: 11.5px; font-weight: 700; background: rgba(81,162,218,.20); color: #1c71d8; white-space: nowrap; }
.content { flex: 1; min-height: 0; overflow: hidden; display: flex; flex-direction: column; }

.welcome { flex: 1; display: flex; flex-direction: column; align-items: center; justify-content: center; text-align: center; padding: 20px 60px 34px 60px; gap: 10px; }
.hero-logo { width: 132px; height: 132px; margin-bottom: 8px; }
.hero-logo svg { width: 100%; height: 100%; display: block; }
.hero-title { font-size: 30px; font-weight: 800; letter-spacing: -0.025em; }
.hero-sub { font-size: 16px; color: #66707c; }
.hero-body { font-size: 14px; color: #5c6672; max-width: 560px; line-height: 1.5; margin-top: 4px; }
.chip { margin-top: 10px; font-size: 12px; padding: 5px 14px; white-space: normal; }
.tiny { font-size: 12px; color: #808a96; font-weight: 600; margin-top: 8px; }
.tiny.center { text-align: center; }

.page { flex: 1; overflow: hidden; padding: 24px 34px 20px 34px; display: flex; flex-direction: column; gap: 14px; }
.page-title { font-size: 25px; font-weight: 800; letter-spacing: -0.025em; }
.page-sub { font-size: 14px; color: #66707c; line-height: 1.4; margin-top: -8px; }
.group { background: #ffffff; border: 1px solid rgba(0,0,0,.08); border-radius: 14px; padding: 4px 0; overflow: hidden; }
.group-head { display: flex; justify-content: space-between; align-items: center; padding: 11px 16px 5px 16px; font-size: 13px; font-weight: 700; color: #3d4652; }
.row { display: flex; align-items: center; gap: 12px; padding: 9px 16px; border-top: 1px solid rgba(0,0,0,.055); min-height: 56px; }
.group-head + .row { border-top: none; }
.row.plain { border-top: none; }
.row-text { flex: 1; min-width: 0; }
.row-title { font-size: 14px; font-weight: 700; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.row-desc { font-size: 12px; color: #6b7480; line-height: 1.3; margin-top: 2px; white-space: nowrap; overflow: hidden; text-overflow: ellipsis; }
.row-end { display: flex; align-items: center; gap: 10px; flex: 0 0 auto; }

.icon-wrap { width: 38px; height: 38px; border-radius: 10px; flex: 0 0 38px; display: flex; align-items: center; justify-content: center; background: #eef3fa; }
.icon-wrap.app { background: transparent; width: 42px; height: 42px; flex-basis: 42px; }
.icon-wrap.app img { width: 42px; height: 42px; border-radius: 9px; display: block; }
.icon-wrap.app .fallback { display: none; width: 42px; height: 42px; border-radius: 9px; background: #3584e4; color: #fff; font-weight: 800; font-size: 16px; align-items: center; justify-content: center; }
.icon-wrap.app.noimg .fallback { display: flex; }
.icon-wrap.sym svg { width: 22px; height: 22px; }
.icon-wrap.sym.fed { background: transparent; width: 30px; height: 30px; flex-basis: 30px; }
.icon-wrap.sym.fed svg { width: 28px; height: 28px; }

.badge { border-radius: 999px; padding: 2px 9px; font-size: 10.5px; font-weight: 700; background: rgba(81,162,218,.18); color: #1c71d8; white-space: nowrap; }
.badge.ok { background: rgba(46,194,126,.16); color: #1f8f5c; }
.check { width: 20px; height: 20px; border-radius: 6px; border: 1.6px solid #b8bcc4; background: #fff; display: inline-flex; align-items: center; justify-content: center; }
.check.checked { background: #3584e4; border-color: #3584e4; }
.check.checked::after { content: ""; width: 5px; height: 9px; border: solid #fff; border-width: 0 2.2px 2.2px 0; transform: rotate(40deg) translate(-1px, -1px); }
.switch { width: 44px; height: 26px; border-radius: 999px; background: #c9ccd3; position: relative; display: inline-block; }
.switch.on { background: #3584e4; }
.switch .knob { position: absolute; top: 3px; left: 3px; width: 20px; height: 20px; background: #fff; border-radius: 50%; box-shadow: 0 1px 3px rgba(0,0,0,.25); }
.switch.on .knob { left: 21px; }
.combo { display: inline-flex; align-items: center; gap: 10px; border: 1px solid rgba(0,0,0,.12); background: #f6f6f6; border-radius: 9px; padding: 7px 12px; font-size: 13px; font-weight: 600; }
.caret { color: #7c8590; font-size: 11px; }

.terminal { flex: 1; min-height: 0; border-radius: 14px; background: #16181d; border: 1px solid rgba(0,0,0,.25); display: flex; flex-direction: column; overflow: hidden; box-shadow: inset 0 1px 0 rgba(255,255,255,.04); }
.term-head { display: flex; align-items: center; gap: 8px; padding: 9px 14px; border-bottom: 1px solid rgba(255,255,255,.08); color: rgba(255,255,255,.66); font-family: "JetBrains Mono", "Cantarell Mono", ui-monospace, monospace; font-size: 11.5px; font-weight: 700; }
.term-body { padding: 12px 16px; font-family: "JetBrains Mono", "Cantarell Mono", ui-monospace, monospace; font-size: 11.5px; line-height: 1.55; color: #e8e8e8; overflow: hidden; }
.t-section { color: #ffd43b; font-weight: 700; }
.t-cmd { color: #8ab4f8; font-weight: 600; word-break: break-all; }
.t-out { color: #d5d8dd; }
.t-ok { color: #8ce99a; font-weight: 700; }
.t-blank { height: 6px; }
.progress-label { font-size: 12.5px; font-weight: 600; color: #66707c; margin-top: -2px; }
.progress { height: 8px; border-radius: 999px; background: rgba(0,0,0,.09); overflow: hidden; }
.progress-fill { height: 100%; border-radius: 999px; background: linear-gradient(90deg, #51a2da, #3584e4); }

.page.finish { align-items: stretch; }
.finish-hero { display: flex; flex-direction: column; align-items: center; gap: 7px; text-align: center; padding-top: 4px; }
.finish-icon { width: 92px; height: 92px; margin-bottom: 4px; }
.finish-icon svg { width: 100%; height: 100%; display: block; filter: drop-shadow(0 8px 18px rgba(41,65,114,.20)); }
.finish .hero-title { font-size: 27px; }
.finish .group .row { min-height: 46px; padding: 7px 16px; }
.finish-buttons { display: flex; justify-content: center; gap: 10px; margin-top: 2px; }

.footer { flex: 0 0 auto; }
.footer-sep { height: 1px; background: rgba(0,0,0,.08); }
.footer-bar { display: flex; align-items: center; gap: 12px; padding: 13px 22px 16px 22px; }
.footer-bar .step { flex: 1; text-align: center; font-size: 12.5px; font-weight: 600; color: #7a8490; }
.btn { font: inherit; font-size: 13.5px; font-weight: 700; border-radius: 10px; border: 1px solid transparent; padding: 9px 18px; background: transparent; color: #1e1e1e; cursor: default; min-width: 92px; }
.btn.flat { background: transparent; }
.btn.primary { background: #3584e4; color: #fff; box-shadow: 0 3px 10px rgba(53,132,228,.32); }
.btn.pill { border-radius: 999px; padding: 9px 18px; background: #efefef; border-color: rgba(0,0,0,.08); }
.btn.pill.primary { background: #3584e4; border-color: transparent; }
.btn.pill.danger { background: rgba(224, 27, 36, .08); color: #c01c28; border-color: rgba(224, 27, 36, .18); }
.btn.disabled { opacity: .45; box-shadow: none; }
.status { font-size: 12px; font-weight: 700; color: #26a269; white-space: nowrap; }
.status.warn { color: #c64600; }
.dev-hero { display: flex; flex-direction: column; align-items: center; gap: 6px; margin: 2px 0 6px 0; }
.dev-avatar { width: 96px; height: 96px; border-radius: 50%; object-fit: cover; box-shadow: 0 6px 16px rgba(0,0,0,.18); background: #eef3fa; }
.icon-wrap.ps5tile { background: #0b0f1a; border-radius: 9px; width: 38px; height: 38px; flex-basis: 38px; }
.icon-wrap.ps5tile img { width: 26px; height: 26px; display: block; }
.dev-handle { font-size: 13px; font-weight: 600; color: #7a8490; }
.dev-hero .page-title.center, .dev-hero .page-sub.center { text-align: center; }
"""


def build_html() -> str:
    sections = []
    for slug, caption, win in SCREENS:
        sections.append(
            f'<section class="screen" data-screen="{slug}">{win}<div class="screen-caption">{caption}</div></section>'
        )
    nav = "".join(
        f'<button data-target="{slug}">{caption}</button>' for slug, caption, _win in SCREENS
    )
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>PS5 Fedora - First Run Assistant — Maquette de l'interface</title>
<style>{CSS}</style>
</head>
<body>
<header class="gallery-header">
  <h1>PS5 Fedora - First Run Assistant — maquette de l'interface</h1>
  <p>Premier aperçu visuel (style GTK4 / Libadwaita). L'application réelle reprend ces écrans avec les mêmes textes et les mêmes icônes.</p>
  <nav class="gallery-nav">{nav}</nav>
</header>
<main class="gallery" id="gallery">
{''.join(sections)}
</main>
<script>
(function () {{
  var wanted = new URLSearchParams(location.search).get('screen');
  if (wanted) {{
    document.body.classList.add('single');
    document.querySelectorAll('.screen').forEach(function (el) {{
      if (el.dataset.screen !== wanted) el.style.display = 'none';
    }});
  }}
}})();
</script>
</body>
</html>
"""


if __name__ == "__main__":
    out = ROOT / "mockup/index.html"
    out.write_text(build_html(), encoding="utf-8")
    print("wrote", out, out.stat().st_size, "bytes")
