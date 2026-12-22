<p align="center">
  <img src="app/icons/fedora-logo.svg" width="120" alt="Logo Fedora">
</p>

<h1 align="center">PS5 Fedora - First Run Assistant</h1>

<p align="center">
  <b>L'assistant graphique de premier démarrage pour PS5 Fedora : essentiel PS5, dépôts, navigateurs, bureautique, multimédia, jeux, développement, liens utiles et applications recommandées.</b><br>
  Une interface GTK4 / Libadwaita, un terminal intégré et une barre de progression pour suivre chaque installation.
</p>

<p align="center">
  <img src="https://img.shields.io/badge/version-0.3.8-3C6EB4" alt="Version 0.3.8">
  <img src="https://img.shields.io/badge/Fedora-45-51A2DA?logo=fedora&logoColor=white" alt="Fedora 45">
  <img src="https://img.shields.io/badge/GTK4-Libadwaita-4A86CF" alt="GTK4 et Libadwaita">
  <img src="https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white" alt="Python">
  <img src="https://img.shields.io/badge/licence-GPL--3.0--or--later-3C6EB4" alt="Licence GPL-3.0-or-later">
</p>

---

## Présentation

**PS5 Fedora - First Run Assistant** s'ouvre au premier démarrage de Fedora, une fois arrivé sur le bureau, pour compléter l'installation sans ligne de commande. Chaque page propose une étape : choisir la langue, vérifier les indispensables PS5 (ventilation + boost, contrôle matériel), ajouter les dépôts RPM et Flatpak, installer les composants (conteneurs Docker, conteneurs Podman, serveur web Apache/Nginx avec micro-assistant, langages et outils), puis les applications de chaque domaine (email, messagerie, réseau, images, audio, vidéo, jeux, IA, développement, GNOME, sécurité, sauvegarde…) et terminer par une vérification finale.

- Fenêtre rectangulaire GTK4 / Libadwaita, dans l'esprit de GNOME Setup.
- Page d'accueil avec le **logo officiel Fedora** en haut et au centre.
- Listes à cases à cocher (choix multiples), icônes d'applications, boutons **Retour** et **Suivant**.
- Après validation : **journal de terminal** au centre et **barre de progression** en dessous.
- **Mise à jour automatique** au lancement : la nouvelle version est installée seule, puis l'assistant redémarre.
- **Version affichée** dans le coin de la barre de titre et sur les pages d'accueil et de fin.
- Deux petites icônes dans la barre de titre : **vérifier les mises à jour** et **lire le changelog** (dans la fenêtre principale, avec un bouton **Retour** ; en français ou en anglais selon la langue de l'interface).
- Dernière page : récapitulatif, case **« Ne plus afficher au démarrage »**, bouton **« Relancer le setup »** et bouton **« Désinstaller l'application »**.
- **Pages modulaires** : chaque page est un fichier avec son numéro d'ordre (`ORDER`), facile à réordonner, masquer ou compléter.
- **38 langues** dans l'interface (repli automatique sur l'anglais) et documentation complète de toutes les pages et applications dans [`all-apps.md`](all-apps.md).

## Aperçu

Captures d'écran de la maquette [`mockup/index.html`](mockup/index.html) (neuf écrans : accueil, langue, PS5 Essentiel, applications recommandées, dépôts, navigateurs, installation, liens utiles et fin du setup).

| Accueil | Langue |
| --- | --- |
| ![Accueil](docs/screenshots/01-accueil.png) | ![Langue](docs/screenshots/02-langue.png) |
| **PS5 Essentiel** | **Dépôts** |
| ![PS5 Essentiel](docs/screenshots/08-essentiel.png) | ![Dépôts](docs/screenshots/03-depots.png) |
| **Navigateurs** | **Installation** |
| ![Navigateurs](docs/screenshots/04-navigateurs.png) | ![Installation](docs/screenshots/05-installation.png) |
| **Liens utiles** | **Applications recommandées** |
| ![Liens utiles](docs/screenshots/06-liens.png) | ![Applications recommandées](docs/screenshots/09-apps-nexgen999.png) |
| **Fin du setup** | |
| ![Fin du setup](docs/screenshots/07-fin.png) | |

La maquette interactive s'ouvre dans un navigateur (ou activez GitHub Pages sur la branche `main`, dossier `/`, puis ouvrez `/mockup/`). Les captures sont régénérées avec la maquette.

## Installation rapide (sans cloner le dépôt)

```bash
curl -fsSL https://raw.githubusercontent.com/nexgen999/PS5-Fedora_First-Run-Assistant/main/tools/bootstrap.sh | bash
```

Le script télécharge l'archive de la branche `main` (toujours la dernière version corrigée), puis lance son installateur. Seuls les fichiers utiles à l'application sont copiés : le code, les traductions, les icônes et le numéro de version. La documentation du dépôt n'est pas installée. (Pour prendre une archive de release à la place : `PS5FR_USE_RELEASE=1` avant la commande.)

Mot de passe administrateur demandé (via `pkexec`) :

| Élément | Emplacement |
| --- | --- |
| Application | `/opt/ps5-first-run/app` |
| Lanceur | `/usr/local/bin/ps5-first-run` |
| Entrée du menu | `/usr/share/applications/ps5-first-run.desktop` |
| Démarrage automatique | `/etc/xdg/autostart/ps5-first-run.desktop` |
| Icône | `/usr/share/icons/hicolor/scalable/apps/ps5-first-run.svg` |
| Réglages | `~/.config/ps5-first-run/config.json` |

## Installation depuis un dossier dans ton répertoire (clone)

Comme les autres projets PS5 Fedora, l'application peut s'installer depuis un dossier cloné dans ton dossier personnel :

```bash
git clone https://github.com/nexgen999/PS5-Fedora_First-Run-Assistant.git
cd PS5-Fedora_First-Run-Assistant
sudo bash install.sh
```

Le dossier `app/` est copié dans `/opt/ps5-first-run` et la commande `ps5-first-run` est créée. Le clone dans ton répertoire n'est pas nécessaire au fonctionnement, mais il permet de relancer l'installation ou de tester sans installer :

```bash
./app/ps5-first-run --no-update
```

Dépendances installées automatiquement si l'import complet `gi` + GTK 4.0 + Adw 1 échoue : `python3-gobject`, `gtk4`, `libadwaita`, `polkit`, `desktop-file-utils`, `curl`.

Le lanceur `ps5-first-run` vérifie aussi la pile GTK4 / Libadwaita avant de démarrer et affiche un message clair (avec le journal) en cas de problème.

## Utilisation

- Lancer depuis le menu des applications, ou avec `ps5-first-run`.
- Options : `--version`, `--autostart` (démarrage automatique), `--page <id>` (ouvrir une page précise), `--no-update` (ne pas chercher de mise à jour).
- Si le setup est terminé et que **« Ne plus afficher au démarrage »** est coché, l'assistant ne s'ouvre plus au démarrage automatique ; il reste lançable à la main.
- Journal des installations : `~/.local/state/ps5-first-run/install.log`.
- Journal de lancement (erreurs) : `~/.local/state/ps5-first-run/launch-error.log`.
- En cas de souci au lancement, lancer `ps5-first-run` dans un terminal : le message d'erreur s'affiche et une fenêtre Zenity/notification apparaît.
- Le journal `launch-error.log` contient aussi la sortie d'erreur de Python (même une erreur d'import au tout début).
- Chaque lancement ouvre sa propre fenêtre (`NON_UNIQUE`) : une ancienne instance bloquée ne peut plus empêcher le démarrage. L'installation arrête aussi les anciennes instances.

## Pages et contenus

| Ordre | Page | Éléments proposés |
| --- | --- | --- |
| 10 | Accueil | Logo Fedora, message de bienvenue, version (sans liste de catégories) |
| 20 | Langue | 38 langues : français, anglais, allemand, espagnol, italien, portugais, russe, ukrainien, polonais, néerlandais, roumain, grec, turc, arabe, arabe marocain, hébreu, persan, ourdou, hindi, bengali, marathi, tamoul, télougou, gujarati, kannada, pendjabi, chinois simplifié, chinois traditionnel, japonais, coréen, vietnamien, thaï, indonésien, malais, filipino, swahili, haoussa et amharique |
| 25 | PS5 Essentiel | **ps5-linux-tools** (obligatoire), **PS5 Hardware Control** ; état vérifié à l'affichage |
| 27 | Applications recommandées par nexgen999 | PS5 Fedora Manager, Gaming Center, System Manager |
| 30 | Dépôts RPM et Flatpak | RPM Fusion Free / Nonfree, OpenH264, Flatpak, Flathub, FlatPark, Terra, negativo17, actualisation |
| 32 | Conteneurs Docker | Docker CE, Portainer, Runtipi |
| 33 | Conteneurs Podman | Podman, Podman Desktop, Pods |
| 34 | Serveur web | Micro-assistant (domaine, email, racine, reverse proxy optionnel), Apache (configuration complète), Nginx (configuration complète), LAMP, MariaDB, MySQL, PHP, phpMyAdmin, Nginx Proxy Manager (reverse proxy), Caddy, Cockpit, Webmin, Forgejo |
| 35 | Langages et outils | Outils de compilation, Python, Node.js, pnpm, Bun, Java, Go, Rust, Ruby |
| 40 | Bazaar | Bazaar |
| 50 | Navigateurs | Opera, Opera GX, Firefox, LibreWolf, Brave, Chrome, Chromium, Vivaldi |
| 55 | Email | Thunderbird, Betterbird, Evolution, Geary, Stamp, Mailspring, Proton Mail, Proton Mail Bridge |
| 56 | Messagerie | Signal, Telegram, Element, Discord, Fractal, Dino, Halloy, Keet, Zoom, Slack, Proton Meet |
| 57 | Mots de passe | KeePassXC, Bitwarden, Proton Pass, Secrets, 1Password, Proton Authenticator |
| 58 | Réseau et VPN | Proton VPN (RPM ou Flatpak), Mullvad, WireGuard, Tailscale, ZeroTier, Remmina, RustDesk, FileZilla, Termius, SSH Studio, SSH Pilot, Wireshark, Nmap |
| 59 | Téléchargements | qBittorrent, Deluge, Transmission, Motrix, Free Download Manager, JDownloader, aria2 |
| 60 | Bureautique | LibreOffice, ONLYOFFICE, OpenOffice, Notepadqq, Notepad Next, Obsidian |
| 61 | Organisation et notes | Joplin, Logseq, Super Productivity, Notes, Endeavour, Calendrier GNOME, Planify |
| 64 | Finances | GnuCash, KMyMoney |
| 65 | Images | GIMP, Krita, Inkscape, Darktable, RawTherapee, digiKam, Shotwell, Loupe, Flameshot, Gradia, Pinta, Upscayl |
| 68 | Audio | Amberol, Elisa, Audacious, Strawberry, Lollypop, Spotify, EasyEffects, Audacity, Ardour, LMMS, Rufin, Shortwave, Tuner, Podcasts |
| 72 | Vidéo | VLC, mpv, Cine, Kodi, Celluloid, HandBrake, Kdenlive, Shotcut, LosslessCut, OBS Studio, Kooha, codecs |
| 74 | Streaming et lecture | Jellyfin Media Player, Plex, Stremio, FreeTube, Streamlink |
| 76 | Lecture | RSS Guard Lite, Chaski, Calibre, Foliate, Okular |
| 80 | Jeux | Steam (RPM ou Flatpak), Lutris (Flatpak ou AppImage), Heroic (Flatpak ou AppImage), Universe, Bottles, RetroArch |
| 85 | Proton | ProtonUp-Qt, ProtonPlus |
| 86 | Outils jeux vidéo | MangoHud, Goverlay, GameMode, gamescope, vkBasalt, AntiMicroX, AdwSteamGtk |
| 88 | IA | Alpaca, Claude Desktop, OpenCode, Jan, Freebuff, Ollama, Open WebUI, Open WebUI (Podman) |
| 90 | Développement | VSCodium, Visual Studio Code, GitHub Desktop, Git |
| 92 | Virtualisation | GNOME Boxes, virt-manager, VirtualBox, Distrobox, Toolbox |
| 95 | Mobile | KDE Connect, LocalSend, scrcpy, outils Android (adb/fastboot), Waydroid |
| 99 | Personnalisation GNOME | GNOME Tweaks, dconf Editor, Onboard, adw-gtk3, Papirus, Bibata, polices, Wardrobe, 12 extensions GNOME Shell regroupées dans une section dédiée (actives par défaut : Dash to Dock, Just Perfection, Tiling Shell, Vitals, Clipboard Indicator, Bluetooth Battery Monitor) |
| 100 | Outils du bureau | Flatseal, Extension Manager, Warehouse, Ignition, Gear Lever, AppImage Pool, Mission Center, Ashy Terminal, AppEditor, Web Apps |
| 102 | Accessibilité | Orca, KMagnifier, Mousetweaks, BRLTTY, eSpeak NG |
| 104 | Périphériques et matériel | Pilotes imprimante/scanner, Blueman, Cheese, Solaar, Piper, keyd, OpenRGB |
| 106 | Sécurité et confidentialité | Cryptomator, Kleopatra, Tor Browser, OnionShare, ClamTk |
| 108 | Sauvegarde et synchronisation | Timeshift, Pika Backup, Vorta, Syncthing, Nextcloud Desktop, rclone, Déjà Dup |
| 109 | Entretien et mises à jour | dnf-automatic, mises à jour Flatpak, BleachBit, TRIM SSD |
| 110 | Liens utiles | Dépôts GitHub PS5 Fedora, Fedora, wiki, documentation, dépôts recommandés |
| 120 | Vérification finale | Réseau, audio, GPU, manette PS5, ventilateur et boost ; bouton Redémarrer |
| 130 | Fin du setup | Récapitulatif, ne plus afficher, relancer le setup, désinstaller |

Les AppImage de Lutris et Heroic sont téléchargées depuis la dernière release GitHub officielle du projet, placées dans `/opt/appimages` avec un lanceur (`lutris-appimage`, `heroic-appimage`) et une entrée dans le menu. Universe s'installe depuis le dépôt COPR Fedora `ilyasturki/universe` (paquets `universe`, `universe-desktop` et `gamescope`) ; lancer ensuite `universe setup` une fois.

Sur la page **PS5 Essentiel**, l'assistant vérifie `/usr/local/sbin/ps5_control`, les services `ps5fan.service`, `ps5boost.service` et `ps5-performance.service` (actifs et activés) ainsi que `/usr/local/bin/ps5-hwcon-gui` (règle sans mot de passe `/opt/ps5-hwcon-gui/passwordless`). Si `ps5-linux-tools` manque ou n'est pas actif, il est installé obligatoirement (guide fan-boost du wiki) ; PS5 Hardware Control utilise le script officiel avec `--passwordless` (guide hardware-control du wiki).

Les applications passent par Flathub, ce qui garantit les codecs audio et vidéo et des mises à jour suivies. Claude Desktop vient du dépôt FlatPark (`https://dl.flatpark.org/flatpark.flatpakrepo`), ajouté par défaut à la page Dépôts. Les dépôts RPM sont installés avec `dnf`.

## Modifier l'ordre, masquer ou ajouter une page

Chaque page vit dans `app/frun/pages/<id>.py` et déclare :

```python
ID = "browsers"
ORDER = 50        # plus petit = plus tôt dans le setup
TITLE_KEY = "page.browsers.title"
ITEM_IDS = [...]
DEFAULTS = [...]
```

- **Réordonner** : changer `ORDER` dans le fichier de la page (ex. `50` → `45`).
- **Masquer** : ajouter l'identifiant dans `HIDDEN_PAGES` (`app/frun/pages/registry.py`).
- **Sans toucher au code** : dans `~/.config/ps5-first-run/config.json` :
  `"pages": {"order": {"browsers": 45}, "hidden": ["utilities"]}`
- **Ajouter une application** : ajouter un `Item` dans `app/frun/catalog.py` (titre, icône, étapes `Step`), puis l'inscrire dans `ITEM_IDS` de la page. Ajouter sa description dans `app/langs/fr.json` et `app/langs/en.json`, puis relancer `python3 tools/gen_all_apps.py` pour mettre à jour `all-apps.md`.

## Mise à jour automatique

Au lancement, l'application compare sa version à la dernière release GitHub (et à `main`). Si une version plus récente existe, elle est téléchargée, installée dans `/opt/ps5-first-run` avec `install.sh` (une seule demande de mot de passe), puis l'assistant redémarre automatiquement. L'icône de mise à jour de la barre de titre refait la même vérification à la demande et affiche un message si l'application est à jour.

## Changelog

- Français : [`CHANGELOG.md`](CHANGELOG.md)
- English: [`CHANGELOG.en.md`](CHANGELOG.en.md)

L'application affiche le même contenu (copies dans `app/changelogs/fr.md` et `app/changelogs/en.md`) via l'icône d'information de la barre de titre.

## Désinstallation

Depuis la dernière page du setup, bouton **« Désinstaller l'application »**, ou en terminal :

```bash
sudo /opt/ps5-first-run/app/install.sh --uninstall
```

Les applications installées et les réglages personnels sont conservés.

## Structure du dépôt

```text
app/
  ps5-first-run              lanceur (bash : détecte Python + GTK4/Adw, journalise les erreurs)
  ps5-first-run.desktop
  install.sh                 installation / désinstallation (pkexec)
  version.txt                version affichée, comparée par l'updater
  icons/                     logo officiel Fedora, icône de l'application, icône Universe, icône PS5, icône hwcon,
                             icônes Manager / Gaming Center / System Manager, avatar nexgen999
  langs/*.json               traductions (38 langues)
  changelogs/fr.md, en.md    changelog affiché dans l'application (FR / EN)
  frun/
    __main__.py              entrée « python3 -m frun »
    app.py                   Adw.Application, options en ligne de commande, journal d'erreurs
    (window.py contient aussi la page interne du changelog et la vérification manuelle des mises à jour)
    window.py                wizard : pages, navigation, vue d'installation, MAJ auto,
                             icônes mise à jour et changelog
    catalog.py               catalogue des éléments installables (source unique)
    runner.py                exécution des commandes, journal, progression
    updater.py               mise à jour automatique et relance
    terminal.py              terminal intégré + barre de progression
    theme.py, i18n.py, paths.py, net.py, icons.py
    pages/
      registry.py            ordre des pages et pages masquées
      base.py                composants partagés
      welcome.py, language.py, essentials.py, devapps.py, repos.py, docker.py, podman.py,
      webserver.py, syscomponents.py,
      bazaar.py, browsers.py, email.py, messaging.py, passwords.py, network.py,
      downloads.py, office.py, organization.py, finance.py, images.py, audio.py,
      multimedia.py, streaming.py, reading.py, games.py, proton.py, gameextras.py,
      ai.py, coding.py, virtualization.py, mobile.py, gnome.py, utilities.py,
      accessibility.py, hardware.py, security.py, backup.py, maintenance.py,
      links.py, verify.py, finish.py
mockup/index.html            maquette visuelle de l'interface (images dans mockup/assets/)
docs/screenshots/            captures d'écran de la maquette (README)
CHANGELOG.md                 changelog en français
CHANGELOG.en.md              changelog en anglais
install.sh                   raccourci racine : installe app/ depuis un clone
tools/bootstrap.sh           installation à distance (une ligne)
tools/gen_mockup.py          régénère la maquette
instructions.md              cahier des charges et suivi du projet
```

## Liens utiles

- Dépôt : [nexgen999/PS5-Fedora_First-Run-Assistant](https://github.com/nexgen999/PS5-Fedora_First-Run-Assistant)
- Projet PS5 Fedora : [nexgen999/PS5-Fedora](https://github.com/nexgen999/PS5-Fedora)
- Desktop Edition : [nexgen999/PS5-Fedora_Desktop-Edition](https://github.com/nexgen999/PS5-Fedora_Desktop-Edition)
- Gaming Center : [nexgen999/PS5-Fedora_Gaming-Center](https://github.com/nexgen999/PS5-Fedora_Gaming-Center)
- System Manager : [nexgen999/PS5-Fedora_System-Manager](https://github.com/nexgen999/PS5-Fedora_System-Manager)
- Guides : [nexgen999/PS5-Fedora-Guides](https://github.com/nexgen999/PS5-Fedora-Guides)
- Fedora : [fedoraproject.org](https://fedoraproject.org/) · [Wiki Fedora](https://fedoraproject.org/wiki/Fedora_Project_Wiki) · [Flathub](https://flathub.org/) · [RPM Fusion](https://rpmfusion.org/)

## Licence

GPL-3.0-or-later.
