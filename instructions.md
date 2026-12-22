# Instructions — PS5 Fedora - First Run Assistant

Ce fichier garde la mémoire du projet : ce qui est demandé, ce qui est fait, et
comment modifier l'application sans rien oublier.

## 1. Objectif

Application graphique GTK4 / Libadwaita (Python 3) qui s'ouvre au premier
démarrage de Fedora sur PS5, une fois le bureau affiché, pour compléter
l'installation. L'utilisateur choisit ce qu'il veut installer, page par page,
puis suit l'installation dans un terminal intégré avec une barre de progression.

## 2. Exigences et état

| # | Demande | État | Où |
| --- | --- | --- | --- |
| 1 | Fenêtre GTK4 / Libadwaita rectangulaire, bel aspect | Fait | `app/frun/window.py`, `theme.py` |
| 2 | Page d'accueil avec message de bienvenue (style GNOME Setup) et icône centrée en haut | Fait | `pages/welcome.py` |
| 3 | Choix multiples par cases à cocher, boutons Retour / Suivant | Fait | `pages/base.py`, `window.py` |
| 4 | Terminal / journal au centre, barre de progression en dessous | Fait | `frun/terminal.py`, `window.py` |
| 5 | Page langue (interface FR / EN) | Fait | `pages/language.py`, `langs/*.json` |
| 6 | Dépôts RPM et Flatpak + actualisation des dépôts | Fait | `pages/repos.py`, `catalog.py` |
| 7 | Dépôts : RPM Fusion Free et Nonfree, Fedora Cisco OpenH264, Flatpak, Flathub, Terra, negativo17 Multimedia | Fait | `catalog.py` |
| 8 | Ajout de Bazaar | Fait | `pages/bazaar.py` |
| 9 | Navigateurs : Opera, Opera GX, Firefox, Brave, Chrome, Chromium, Vivaldi | Fait | `pages/browsers.py` |
| 10 | Bureautique : LibreOffice, OpenOffice (+ ONLYOFFICE) | Fait | `pages/office.py` |
| 11 | Multimédia : MPC-QT, VLC, Kodi (+ Spotify, codecs) | Fait | `pages/multimedia.py` |
| 12 | Jeux (Steam, Lutris, Heroic, Bottles, RetroArch, ProtonUp-Qt) | Fait | `pages/games.py` |
| 13 | Développement : VSCodium, Visual Studio Code, GitHub Desktop (+ Git) | Fait | `pages/coding.py` |
| 14 | Outils du bureau (Flatseal, Extension Manager, Warehouse, Gear Lever, Mission Center) | Fait | `pages/utilities.py` |
| 15 | Dernière page : récapitulatif, relancer le setup, ne plus afficher, désinstaller | Fait | `pages/finish.py` |
| 16 | Page liens utiles : dépôts GitHub PS5 Fedora (compte nexgen999), wiki, docs, dépôts | Fait | `pages/links.py` |
| 17 | Icônes des applications pour un beau visuel | Fait | `frun/icons.py` (icônes Flathub en cache) |
| 18 | Logo officiel Fedora | Fait | `app/icons/fedora-logo.svg`, `ps5-first-run.svg` |
| 19 | Pages modulaires, ordre et visibilité faciles à changer | Fait | `pages/registry.py`, constante `ORDER` |
| 20 | Mise à jour automatique au lancement, installation seule, relance | Fait | `frun/updater.py`, `window.py` |
| 21 | Numéro de version affiché dans un coin | Fait | pastille `v0.3.8` dans la barre de titre |
| 22 | Démarrage automatique à l'ouverture de session | Fait | `install.sh` → `/etc/xdg/autostart` |
| 23 | L'archive de release ne contient que l'application (pas la doc) | Fait | `.github/workflows/release.yml`, `tools/bootstrap.sh` |
| 24 | Installation en une ligne sans cloner le dépôt | Fait | `tools/bootstrap.sh` |
| 25 | Maquette visuelle de l'interface | Fait | `mockup/index.html`, `tools/gen_mockup.py` |
| 26 | README | Fait | `README.md` |
| 27 | Commit et push sur GitHub | Fait | branche `main` (tag `v0.2.0` à pousser à la main) |
| 28 | Pages et ordre à compléter au fur et à mesure | À poursuivre | voir § 7 |
| 29 | Captures d'écran de la maquette dans le README | Fait | `docs/screenshots/`, section « Aperçu » |
| 30 | L'application doit se lancer même si un prérequis manque (message clair) | Fait | lanceur bash, journal `launch-error.log`, vérif dans `install.sh` |
| 31 | Multimédia : mpv à la place de MPC-QT, ajout de Cine | Fait | `catalog.py`, `pages/multimedia.py` |
| 32 | Bureautique : ajout de Notepadqq, Notepad Next, Obsidian | Fait | `catalog.py`, `pages/office.py` |
| 33 | Bouton Retour réparé | Fait | transition `SLIDE_RIGHT` (voir § 8, v0.2.4) |
| 34 | Mise à jour automatique au lancement, icône « vérifier l'application », icône « changelog » | Fait | `window.py` (`start_update_check`, `check_updates`, `show_changelog`) |
| 35 | Changelog sur le dépôt en FR et EN | Fait | `CHANGELOG.md`, `CHANGELOG.en.md`, `app/changelogs/` |
| 36 | Changelog dans la fenêtre principale avec bouton Retour, texte non sélectionné | Fait | `window.py` (`CHANGELOG_PAGE`, `show_changelog`, `go_back`) |
| 37 | Jeux : Steam RPM recommandé + choix Flatpak ; Lutris et Heroic en Flatpak ou AppImage (GitHub) ; Universe (COPR) | Fait | `catalog.py` (`APPIMAGE_SCRIPT`), `pages/games.py`, `icons/universe.svg` |
| 38 | Page Proton (ProtonUp-Qt, ProtonPlus) juste après Jeux | Fait | `pages/proton.py` (ORDER 85), `registry.py` |
| 39 | Page PS5 Essentiel avant Dépôts : ps5-linux-tools obligatoire (dépendances, services fan/boost/performance on) + PS5 Hardware Control sans mot de passe ; vérification réelle à l'affichage, installation forcée si absent/inactif | Fait | `pages/essentials.py` (ORDER 25), `catalog.py` (`ESSENTIAL_TOOLS_SCRIPT`, `ESSENTIAL_HWCON_SCRIPT`), `window.py` (`on_show`) |
| 40 | Page applications recommandées par nexgen999 juste après PS5 Essentiel (Manager + Gaming Center + System Manager avec icônes, avatar GitHub centré en bulle ronde sans cadre) | Fait | `pages/devapps.py` (ORDER 27), `catalog.py`, `icons/ps5-manager.png`, `icons/gaming-center.png`, `icons/system-manager.png`, `icons/nexgen999.jpg` |
| 41 | Icônes PS5 Essentiel : logo PS5 (dashboardicons) sur tuile sombre + icône ps5-hwcon | Fait | `icons/playstation5.png`, `icons/ps5-hwcon.png`, `pages/essentials.py`, `theme.py` |
| 42 | Présélection et étiquettes « Recommandé » revues page par page (dépôts, apps nexgen999, langages, Bazaar, navigateurs, email, messagerie, mots de passe, réseau, téléchargements, bureautique, organisation, images, audio, vidéo, jeux, proton, outils jeux, IA, développement, mobile) | Fait | `pages/*.py` (`DEFAULTS`), `catalog.py` (`badge_key`) |
| 43 | Retrait des étiquettes non demandées, double étiquette sur les codecs (Recommandé + RPM Fusion requis), Wardrobe recommandé, outils du bureau (Extension Manager, AppImage Pool, Web Apps, Ignition recommandés et activés ; Flatseal, Ashy Terminal recommandés), pages suivantes sans recommandation ni présélection, ajout d'Ignition (`io.github.flattool.Ignition`) | Fait | `catalog.py` (`extra_badge_key`), `pages/utilities.py`, `pages/base.py`, `langs/*.json` |

## 3. Conventions

- Langue du code et des commentaires : français. Interface multilingue (38 langues, repli anglais) via `T("clé")`.
- Aucune dépendance hors Fedora : Python 3, PyGObject, GTK4, Libadwaita, `dnf`,
  `flatpak`, `pkexec`, `curl`. Pas de pip.
- Chaque commande d'installation est visible dans le terminal (`$ …`).
- Les étapes root passent par `pkexec` (`frun/runner.py`).
- Les applications Flatpak sont installées en `--system` depuis `flathub`.
- Ne jamais installer la documentation du dépôt : `install.sh` ne copie que
  `app/` et l'archive de release ne contient que `app/`.

## 4. Architecture

```text
app/
  ps5-first-run              lanceur bash (trouve Python + GTK4/Adw, puis python3 -m frun)
  ps5-first-run.desktop      entrée du menu
  install.sh                 installe / désinstalle, crée l'autostart
  version.txt                version (0.3.8)
  changelogs/fr.md, en.md    changelog affiché dans l'application (copie de CHANGELOG*.md)
  icons/                     fedora-logo.svg (officiel), ps5-first-run.svg (icône), universe.svg (icône du dépôt Universe),
                             playstation5.png, ps5-hwcon.png (PS5 Essentiel), ps5-manager.png, gaming-center.png,
                             system-manager.png (icônes des dépôts), nexgen999.jpg (avatar GitHub)
  langs/*.json               traductions (38 langues, clé → texte)
  frun/
    __main__.py              entrée « python3 -m frun »
    app.py                   Adw.Application, options --version/--autostart/--page/--no-update,
                             journal des erreurs dans ~/.local/state/ps5-first-run/launch-error.log
    window.py                WizardWindow : pile de pages, pied de page, vue installation,
                             mise à jour auto + vérification manuelle, changelog, désinstallation
    catalog.py               ITEMS : Step(cmd|shell, root), Item(titre, icône, étapes)
    runner.py                Runner : exécute les étapes, journal, progression, élévation
    updater.py               check(), apply(), relaunch(), uninstall_self()
    terminal.py              TerminalView : TextView coloré + Gtk.ProgressBar
    icons.py                 icônes Flathub et Dashboard Icons (dash:<nom>) en cache dans ~/.cache/ps5-first-run/icons
    net.py, i18n.py, paths.py, theme.py
    pages/
      registry.py            MODULES, HIDDEN_PAGES, ordered_pages(config)
      base.py                label(), page_scroller(), page_box(), page_header(),
                             selection_group(), selection_page(), collect_selection()
      welcome.py (10), language.py (20), essentials.py (25), devapps.py (27),
      repos.py (30), docker.py (32), podman.py (33), webserver.py (34),
      syscomponents.py (35), bazaar.py (40), browsers.py (50), office.py (60),
      multimedia.py (72), games.py (80), proton.py (85), coding.py (90),
      utilities.py (100), links.py (110), finish.py (130)
install.sh                   raccourci racine (clone → app/install.sh)
mockup/index.html            maquette (7 écrans)
docs/screenshots/            captures d'écran de la maquette (README)
tools/bootstrap.sh           installation à distance
tools/gen_mockup.py          régénère la maquette
```

### Protocole d'une page

Un module de page expose :

- `ID`, `ORDER`, `TITLE_KEY`, `HIDE_NAV` ;
- `build(wizard) -> Gtk.Widget` (obligatoire) ;
- `collect(wizard) -> list[catalog.Item]` pour les pages qui installent ;
- `on_next(wizard)` facultatif : retourne `True` (traité) ou un id de page ;
- `show_back(wizard)`, `next_label(wizard)`, `on_show(wizard)` facultatifs.

Le bouton « Suivant » affiche « Installer » dès que `collect()` renvoie au moins
un élément ; sinon il passe simplement à la page suivante.

## 5. Modifier l'application

### Changer l'ordre des pages

Modifier `ORDER` dans le module de la page. L'ordre actuel :
accueil 10, langue 20, essentiel 25, apps nexgen999 27, dépôts 30,
docker 32, podman 33, serveur web (webserver) 34, langages (syscomponents) 35,
bazaar 40, navigateurs 50, email 55, messagerie 56,
mots de passe 57, réseau 58, téléchargements 59, bureautique 60, organisation 61,
finances 64, images 65, audio 68, vidéo (multimedia) 72, streaming 74,
lecture 76, jeux 80, proton 85, outils jeux vidéo 86, IA 88, développement 90,
virtualisation 92, mobile 95, personnalisation GNOME 99, outils 100,
accessibilité 102, périphériques 104, sauvegarde 108, entretien 109,
liens 110, vérification 120, fin 130.

Sans modifier le code : `~/.config/ps5-first-run/config.json`

```json
{ "pages": { "order": { "browsers": 45 }, "hidden": ["utilities"] } }
```

### Masquer une page par défaut

Ajouter son identifiant dans `HIDDEN_PAGES` (`app/frun/pages/registry.py`).

### AppImage et dépôts externes

- Les items AppImage (Lutris, Heroic) utilisent `APPIMAGE_SCRIPT`
  (`catalog.py`) : dernière release GitHub, asset `*x86_64*.AppImage`,
  installation dans `/opt/appimages/<nom>.AppImage`, lien
  `/usr/local/bin/<nom>` et entrée `.desktop` avec l'icône Flathub.
- Universe : COPR Fedora `ilyasturki/universe` (`dnf copr enable -y
  ilyasturki/universe && dnf install -y universe universe-desktop gamescope`),
  icône `app/icons/universe.svg` copiée depuis
  `ui/icons/hicolor/scalable/apps/universe-ui.svg` du dépôt.

### Pages v0.3.1 (conteneurs, serveur web, applications)

- `pages/docker.py` (32) : Docker CE, Portainer, Runtipi.
- `pages/podman.py` (33) : Podman, Podman Desktop, Pods (tout Podman sur une page).
- `pages/webserver.py` (34) : Apache, Nginx, LAMP, MariaDB, MySQL, PHP,
  phpMyAdmin, Nginx Proxy Manager, Caddy, Cockpit, Webmin, Forgejo. La page
  contient un micro-assistant (`Adw.EntryRow`) : domaine, email, racine et
  reverse proxy optionnel, enregistrés dans `config["webserver"]`.
  `collect()` remplace les étapes par `catalog.configured_item()` :
  `render_web_script()` valide les valeurs (`web_config`), génère un vhost
  Apache ou Nginx propre (PHP-FPM, bloc `/app/` de reverse proxy), active
  PHP-FPM, le pare-feu et une page de test.
- `pages/syscomponents.py` (35) : langages et outils (Python, Node.js, etc.),
  désormais après les conteneurs et le serveur web.
- `pages/gnome.py` : outils GNOME et extensions GNOME Shell sur une seule page,
  en deux groupes (`gnome.group_tools`, `gnome.group_extensions`).
- `fwupd` retiré de la page Entretien.
- Applications ajoutées : Gradia, Pinta, Halloy, FileZilla, Termius, SSH Studio,
  SSH Pilot, JDownloader, Kooha, AdwSteamGtk, AppImage Pool, AppEditor,
  Ashy Terminal, Web Apps, Wardrobe.
- Icônes `dash:<nom>` : téléchargées depuis
  `https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/<nom>.png`
  (dashboardicons.com), en cache dans `ICON_CACHE`.

### Pages v0.3.0 (catalogue, extensions GNOME, vérification)

- Les pages de sélection (`email.py`, `messaging.py`, `syscomponents.py`, etc.)
  utilisent `base.selection_page` et `base.collect_selection` : choix multiples
  sans limite, `DEFAULTS` pour les cases cochées.
- `catalog.py` : `_register_flatpaks` enregistre les applications Flatpak par
  lots ; les scripts RPM/COPR sont dans des constantes (`DOCKER_SCRIPT`,
  `FORGEJO_SCRIPT`, `LAMP_SCRIPT`, `GNOME_EXTENSION_SCRIPT`…).
  `GNOME_EXTENSION_SCRIPT` télécharge la version compatible avec le shell
  depuis extensions.gnome.org, l'installe dans `/usr/share/gnome-shell/extensions`
  et l'ajoute à `enabled-extensions` via `/etc/dconf/db/local.d/00-ps5-extensions`.
  Extensions actives par défaut : Dash to Dock, Just Perfection, Tiling Shell,
  Vitals, Clipboard Indicator, Bluetooth Battery Monitor.
- `pages/verify.py` : contrôles réseau (`ip route`), audio (PipeWire/pactl),
  GPU (`/dev/dri`), manette PS5 (`/proc/bus/input/devices`), ventilateur/boost
  (`essentials_state()`), et bouton « Redémarrer » (`pkexec systemctl reboot`).
- `pages/multimedia.py` est devenue la page Vidéo ; Spotify et les codecs sont
  sur la page Audio (codecs restent en Vidéo).

### PS5 Essentiel et applications recommandées (v0.2.6)

- `pages/essentials.py` : `essentials_state()` vérifie `/usr/local/sbin/ps5_control`,
  les services `ps5fan.service`, `ps5boost.service`, `ps5-performance.service`
  (`systemctl is-active` + `is-enabled`) et `/usr/local/bin/ps5-hwcon-gui` avec
  `/opt/ps5-hwcon-gui/passwordless`. `collect()` inclut toujours
  `essential-tools` si l'état n'est pas OK, et `essential-hwcon` si la case
  (cochée par défaut) est cochée et hwcon absent. Le statut est rafraîchi dans
  `on_show()`.
- `ESSENTIAL_TOOLS_SCRIPT` (wiki fan-boost) : `dnf install -y git make gcc
  zlib-devel`, clone `ps5-linux-tools`, `make`, `./install.sh`, création de
  `ps5-performance.service` (fan on + boost on, `RemainAfterExit=yes`), puis
  `systemctl enable --now` des trois services et `ps5_control --fan on` /
  `--boost on`.
- `ESSENTIAL_HWCON_SCRIPT` (wiki hardware-control) : le script officiel refuse
  root et appelle `sudo`. Lancé via `pkexec` (déjà root), il simule le compte
  normal (`id -u`/`id -un` via un shim, `SUDO_USER`/`PKEXEC_UID`) et exécute
  `sudo` directement, puis lance `install.sh --passwordless` avec `HOME` et
  `XDG_CONFIG_HOME` de l'utilisateur réel.
- `pages/devapps.py` (ORDER 27, juste après PS5 Essentiel) : `Adw.Avatar` 96 px
  centré (photo `icons/nexgen999.jpg`, repli initiales, aucune bordure CSS :
  la bulle ronde est dessinée par `Adw.Avatar`), `@nexgen999`, titre et
  sous-titre centrés, puis sélection Manager (`MANAGER_SCRIPT` : archive `main`
  + `install.sh`), Gaming Center (`GAMING_CENTER_SCRIPT`) et System Manager
  (`SYSTEM_MANAGER_SCRIPT` : archive `main` + `app/install.sh`).
- Icônes PS5 Essentiel : `playstation5.png` (logo blanc dashboardicons, variante
  sombre) posé sur une tuile sombre `.frun-ps5-tile` pour rester lisible en
  thème clair ; `ps5-hwcon.png` vient de `NotHavocc/ps5-hwcon-gui`.

### Ajouter une page

1. Créer `app/frun/pages/<id>.py` (copier `browsers.py` pour une page de choix).
2. Définir `ID`, `ORDER`, `TITLE_KEY`, `ITEM_IDS`, `DEFAULTS`, `build`, `collect`.
3. Importer le module et l'ajouter à `MODULES` dans `registry.py`.
4. Ajouter les clés `page.<id>.title`, `page.<id>.subtitle` dans `fr.json` et `en.json`.

### Ajouter une application

1. Dans `catalog.py` : `_register(_flatpak_item("mon-id", "Nom", "org.example.App"))`
   ou `_item(..., (Step(shell="...", root=True),))` pour une commande RPM.
2. Ajouter l'identifiant dans `ITEM_IDS` de la page voulue.
3. Ajouter `item.<id>.desc` dans `fr.json` et `en.json`.

### Ajouter une langue

Créer `app/langs/<code>.json` (copier `fr.json`) et inscrire le code et son nom
dans `LANG_NAMES` (`app/frun/i18n.py`). La page Langue le détecte seul.

### Changelog

- Tenir à jour `CHANGELOG.md` (français), `CHANGELOG.en.md` (anglais) et les
  copies affichées par l'application `app/changelogs/fr.md` et `en.md`.
- `install.sh` copie `app/changelogs/` dans `/opt/ps5-first-run/app` ;
  l'archive de release contient aussi `app/changelogs/`.

### Régénérer la maquette

```bash
python3 tools/gen_mockup.py
```

## 6. Release, mise à jour et installation à distance

- `app/version.txt` contient la version. La mettre à jour avec le tag.
- Pousser un tag `vX.Y.Z` déclenche `.github/workflows/release.yml` : archive
  `ps5-first-run-X.Y.Z.tar.gz` (dossier `app/` uniquement), `SHA256SUMS`, release.
- L'application lance `updater.check()` au démarrage, compare avec la dernière
  release et `app/version.txt` sur `main`, puis `updater.apply()` télécharge,
  installe et relance (`updater.relaunch()`).
- `tools/bootstrap.sh` télécharge l'archive de `main` (la plus récente) et
  exécute `app/install.sh`. `PS5FR_USE_RELEASE=1` pour préférer la dernière
  release. Ligne d'installation :

```bash
curl -fsSL https://raw.githubusercontent.com/nexgen999/PS5-Fedora_First-Run-Assistant/main/tools/bootstrap.sh | bash
```

### Réglages GitHub nécessaires

- **Settings → Actions → General → Workflow permissions** : « Read and write
  permissions » pour que le workflow crée la release.
- **Actions** : le workflow « Release » doit être activé.
- Optionnel, pour voir la maquette en ligne : **Settings → Pages → Deploy from a
  branch**, branche `main`, dossier `/`. Adresse : `/mockup/`.

## 7. À ajouter au fur et à mesure

Pages ou éléments à compléter plus tard (demande de l'utilisateur : « on
ajoutera les autres pages et leur ordre au fur et à mesure ») :

- [x] Pages thématiques créées en v0.3.0 (composants système, email, messagerie, mots de passe, réseau, téléchargements, organisation, finances, images, audio, vidéo, streaming, lecture, outils jeux vidéo, IA, virtualisation, mobile, GNOME, accessibilité, périphériques, sécurité, sauvegarde, entretien, vérification).
- [x] Personnalisation GNOME : extensions de `common_gnome_extra.yml`, thèmes, curseurs, clavier virtuel.
- [ ] Revoir les applications page par page avec l'utilisateur (v0.3.1+).
- [ ] Nouvelles applications par page (compléter `catalog.py` + `ITEM_IDS`).
- [ ] Options par application (versions, dépôt RPM ou Flatpak).
- [ ] Choix du mode d'installation (système ou utilisateur).
- [ ] Sauvegarde des choix pour proposer la même sélection au prochain lancement.
- [ ] Traductions supplémentaires.

## 8. Vérifications faites

- v0.3.1 : 41 pages, 235 éléments ; test GTK Broadway → `RESULT PASS`
- v0.3.2 : 41 pages, 255 éléments, Freebuff, 38 langues, all-apps.md
- v0.3.3 : 41 pages, 263 éléments, dépôt FlatPark, Claude Desktop, Deluge, Proton Mail / Mail Bridge / Meet / Authenticator / VPN Flatpak, page d'accueil sans chips, all-apps.md régénéré
- v0.3.4 : 41 pages, 264 éléments, Open WebUI (Podman) selon le guide PS5 Fedora, auto-update via l'API GitHub, all-apps.md régénéré
- v0.3.5 : 41 pages, 264 éléments, page verify (résumé, installés / non installés, mise à jour + nettoyage), détection des conflits (ports, conteneurs, Docker+Podman), reprise après crash, 491 clés × 38 langues, all-apps.md régénéré
- v0.3.6 : 41 pages, 264 éléments, icônes réelles pour 55 éléments (Dashboard Icons, icônes locales dans app/icons, 10 extensions GNOME), 25 icônes système restantes, 491 clés × 38 langues, all-apps.md régénéré
- v0.3.7 : 41 pages, 264 éléments, présélections (`DEFAULTS`) et étiquettes « Recommandé » revues page par page, version 0.3.7, all-apps.md régénéré
- v0.3.8 : 41 pages, 265 éléments (Ignition), étiquettes « Recommandé » non demandées retirées, double étiquette sur les codecs, outils du bureau et pages suivantes ajustés, 492 clés × 38 langues, all-apps.md régénéré
  (278 vérifications : ordre docker 32 / podman 33 / webserver 34 /
  syscomponents 35, page Podman avec Pods, Gradia/Pinta, FileZilla/Termius/
  SSH Studio/SSH Pilot, AppImage Pool/AppEditor/Ashy Terminal/Web Apps, absence
  de fwupd, deux groupes sur la page GNOME, micro-assistant webserver :
  saisie des 4 champs, enregistrement dans la config et scripts Apache/Nginx
  générés avec domaine, email, racine et reverse proxy, pages en FR et EN) ;
  `bash -n` sur tous les scripts du catalogue et les scripts Apache/Nginx/LAMP
  personnalisés → 0 erreur ; `compileall` OK ; clés i18n FR/EN identiques
  (431 clés). Installation réelle des paquets et services non testée dans le
  sandbox (pas de dnf, pas de systemd).

- v0.3.0 : 38 pages, 216 éléments ; `newpages_test.py` (GTK Broadway) →
  `RESULT PASS` (883 vérifications : ordre des pages, affichage de chaque page
  en FR et EN, titres/descriptions traduits, sélection multiple, scripts des
  extensions GNOME, composants système, page de vérification) ; `bash -n` sur
  tous les scripts du catalogue → 0 erreur ; `compileall` OK ; clés i18n FR/EN
  identiques (394 clés). Installation réelle des paquets, extensions et
  services non testable dans le sandbox (pas de dnf, pas de GNOME Shell).

- `python3 -m compileall app/frun` : OK.
- Test d'import de tous les modules avec un faux module `gi` : OK.
- Clés i18n : toutes les clés utilisées existent en FR et EN.
- Ordre des pages, surcharges de configuration, catalogue, liens : testés.
- `bash -n app/install.sh tools/bootstrap.sh` : OK.
- `install.sh` dans un préfixe temporaire (installation, contenu, autostart,
  désinstallation) : OK.
- Archive de release simulée : contient uniquement `app/` (40 entrées).
- Interface GTK4 / Libadwaita réelle lancée sous GTK Broadway (Ubuntu 24.04,
  GTK 4.14, Libadwaita 1.5) : démarrage sans erreur, parcours complet des
  12 pages avec installations simulées, changement de langue, vue terminal +
  progression, fin du setup, relance du setup, autostart « ne plus afficher ».
- Correctif v0.1.0 : la méthode de journal de `TerminalView` s'appelait `append`,
  ce qui écrasait `Gtk.Box.append` et faisait planter l'application au démarrage.
  Renommée `log()`.
- Correctif v0.2.0 : lanceur bash (détection Python + pile GTK4/Adw complète,
  message clair + journal), exceptions capturées dans `app.py`, vérification
  complète des dépendances dans `install.sh`, bootstrap toujours sur `main`,
  `python3 -m frun`. Testé dans le sandbox : `--version` → `0.2.0`,
  lancement sans pile GTK → code 1 et message clair, lancement sous GTK Broadway
  → processus vivant sans erreur, parcours GUI complet → PASS.
- Correctif v0.2.2 (cause réelle du « ne se lance pas ») : avec le mode
  « instance unique » de GTK, une instance bloquée sans fenêtre (0.1.0 lancée
  par l'autostart, plantée dans `do_activate`) gardait l'identifiant
  `io.github.nexgen999.FirstRunAssistant`. Tout nouveau lancement s'arrêtait
  alors en ~0,7 s, code 0, sans message ni journal. Reproduit dans une session
  D-Bus (dbus-daemon de `/tmp/sysroot`). Corrigé avec
  `Gio.ApplicationFlags.NON_UNIQUE` + arrêt des instances dans `install.sh`.
- Correctif v0.2.3 : la désinstallation depuis l'application affichait une
  fenêtre d'erreur du lanceur (« code 143 ») car `stop_instances` tuait
  l'application elle-même (même risque pour la mise à jour). Les ancêtres du
  processus d'installation sont maintenant exclus du `kill`.
- Correctif v0.2.4 (bouton Retour) : `Gtk.StackTransitionType.SLIDE_RIGHT_LEFT`
  n'existe pas en GTK 4 → `AttributeError` dans `go_to()`. `current_id`
  changeait mais la pile et le pied de page n'étaient pas mis à jour : l'écran
  ne bougeait pas, et un clic sur Suivant affichait la page précédente.
  Remplacé par `SLIDE_RIGHT`, et la transition est calculée avant de modifier
  l'état. Vérifié par un test de clics réels sur les boutons (aller-retour
  accueil ↔ langue ↔ dépôts, installation, bazaar).
- Captures d'écran (Playwright, maquette `mockup/index.html`) dans
  `docs/screenshots/` : accueil, langue, PS5 Essentiel, dépôts, navigateurs,
  installation, liens utiles, applications recommandées, fin. Accueil vérifié
  après correction du logo Fedora.
- v0.2.7 : ordre essentials → devapps → repos, 3 apps sur la page nexgen999,
icônes locales (playstation5, ps5-hwcon, system-manager), avatar sans cadre
carré ; `gui_test.py`, `back_test.py`, `changelog_test.py`, `compileall`, `bash -n`
et maquette + captures régénérées.
- v0.2.6 : `gui_test.py` (parcours complet, `RESULT PASS`), `back_test.py`
  (`RESULT 0`), `changelog_test.py` (`RESULT 0`, 100+ vérifications dont ordre
  `essentials` entre `language` et `repos`, `devapps` avant `finish`,
  `essentials_state()` sur le sandbox, avatar et icônes locales), `bash -n`
  sur les 4 nouveaux scripts de `catalog.py`, `compileall`, maquette + neuf
  captures régénérées. Installation réelle de ps5-linux-tools, de
  ps5-hwcon-gui et des deux applications non testable dans le sandbox (pas de
  noyau ni de sysfs PS5, pas de dnf/pkexec).
