# Changelog

## v0.3.8 — 2026-12-22

- **Étiquettes « Recommandé » retirées** pour Signal, qBittorrent, LibreOffice, GIMP, VLC, OBS Studio et Alpaca (non demandées).
- **Codecs multimédias** : affichent de nouveau « RPM Fusion requis » en plus de « Recommandé » (deux étiquettes possibles par élément).
- **GNOME** : Wardrobe étiqueté « Recommandé » sans être présélectionné ; les extensions GNOME Shell restent présélectionnées.
- **Outils du bureau** : Extension Manager, AppImage Pool, Web Apps et Ignition (nouveau, `io.github.flattool.Ignition`) sont recommandés et présélectionnés ; Flatseal et Ashy Terminal restent recommandés sans être présélectionnés.
- **Pages suivantes** (accessibilité, périphériques et matériel, sécurité et confidentialité, sauvegarde et synchronisation, entretien et mises à jour) : aucune recommandation et aucune présélection (retrait de Cryptomator et Pika Backup, des présélections imprimantes, Pika Backup et dnf-automatic).
- **Traductions** : nouvelle clé `item.util-ignition.desc` dans les 38 langues (traduction automatique, non relue).
- **Documentation** : `all-apps.md` régénéré.

## v0.3.7 — 2026-12-22

- **Présélection et étiquettes « Recommandé » revues** :
  - **Dépôts** : RPM Fusion Free, RPM Fusion Nonfree, Flatpak, Flathub et FlatPark cochés par défaut ; Fedora Cisco OpenH264 décoché ; actualisation toujours activée. FlatPark porte l'étiquette « Recommandé ».
  - **Applications recommandées par nexgen999** : PS5 Fedora Manager, Gaming Center et System Manager présélectionnés.
  - **Langages et outils** : outils de compilation, Python et Node.js présélectionnés.
  - **Bazaar, Opera, Brave, Thunderbird** : étiquette « Recommandé » mais décochés par défaut (page Email sans présélection).
  - **Messagerie** : Discord, Halloy et Keet recommandés, aucun présélectionné.
  - **Mots de passe** : KeePassXC et Bitwarden recommandés, aucun présélectionné.
  - **Réseau et VPN** : RustDesk, FileZilla et Termius recommandés, aucun présélectionné.
  - **Téléchargements** : Deluge, JDownloader, AB Download Manager et ytDownloader recommandés, sans présélection.
  - **Bureautique** : Obsidian et Notepad Next recommandés, sans présélection.
  - **Organisation et notes** : plus aucune recommandation ni présélection (Joplin retiré).
  - **Finances, streaming, lecture, virtualisation** : aucune recommandation ni présélection.
  - **Images** : Gradia, Pinta et Upscaler recommandés, aucun présélectionné.
  - **Audio** : EasyEffects présélectionné et recommandé ; Rufin recommandé.
  - **Vidéo** : mpv, Kooha et les codecs multimédias présélectionnés et recommandés.
  - **Jeux** : Steam (RPM), Lutris, Heroic et Universe présélectionnés.
  - **Proton** : ProtonUp-Qt présélectionné et recommandé.
  - **Outils jeux vidéo** : MangoHud, gamescope et Goverlay présélectionnés et recommandés ; GameMode n'est plus présélectionné.
  - **IA** : Ollama et Open WebUI (Docker et Podman) recommandés, aucun présélectionné.
  - **Développement** : VSCodium et Git présélectionnés et recommandés.
  - **Mobile** : LocalSend et KDE Connect présélectionnés et recommandés ; outils Android (adb/fastboot) recommandés, sans présélection.
- **Documentation** : `all-apps.md` régénéré.

## v0.3.6 — 2026-12-22

- **Icônes** : 55 éléments qui utilisaient une icône système blanche ont maintenant une vraie icône :
  - Dashboard Icons : Ollama, Open WebUI (Docker et Podman), Proton VPN, Mullvad VPN, WireGuard, Tailscale, ZeroTier, VirtualBox, scrcpy, Outils Android, Git, Python, Node.js, OpenJDK, Go, Rust, Ruby, Solaar, imprimantes (CUPS), Bluetooth, rclone, Flatpak, Flathub, Runtipi, Apache OpenOffice.
  - Icônes locales ajoutées dans `app/icons` : Freebuff, Nmap, ClamTk, Timeshift, Streamlink, virt-manager, Distrobox, KDE Connect, Waydroid, GNOME Tweaks, Onboard, Orca, KMagnifier, Piper, pnpm, Bun, Terra, FlatPark et 10 extensions GNOME Shell.
- **Taille des icônes** : les icônes locales sont affichées en grand (46 px) comme les icônes Flathub, FlatPark et Dashboard Icons.
- 25 éléments gardent une icône système (dépôts RPM Fusion, negativo17, OpenH264, codecs, outils de compilation, MangoHud, GameMode, gamescope, vkBasalt, Toolbox, thèmes, polices, Mousetweaks, BRLTTY, eSpeak NG, keyd, DNF automatique, TRIM SSD, etc.), faute d'icône officielle adaptée.
- **Documentation** : `all-apps.md` régénéré avec les nouvelles icônes.

## v0.3.5 — 2026-12-22

- **Page de vérification finale** : résumé (applications installées, services systemd activés, espace disque), listes dépliables « Installées » et « Non installées » (avec le statut de chaque application), et contrôle Docker + Podman ensemble.
- **Mise à jour et nettoyage avant redémarrage** : case à cocher et bouton « Lancer » sur la page de vérification. Exécute `dnf upgrade --refresh`, `dnf autoremove`, `dnf clean packages`, `flatpak uninstall --unused` et `podman image prune` / `docker image prune` si présents. Le résultat s'affiche dans le journal ; le redémarrage reste séparé.
- **Détection des conflits avant installation** : port déjà utilisé (3000, 8080, 9443…), conteneur Docker/Podman existant, Docker et Podman installés ensemble. Une fenêtre demande l'accord avant de continuer.
- **Reprise après crash** : chaque application réussie est enregistrée tout de suite dans la configuration, et les éléments restants sont conservés. Au prochain lancement, un bandeau propose « Reprendre ».
- **Traductions** : 30 nouvelles clés dans les 38 langues (491 clés par fichier). Traduction automatique, non relue.
- **Documentation** : `all-apps.md` régénéré.

## v0.3.4 — 2026-12-22

- **Open WebUI (Podman)** ajouté sur la page IA, à côté de la version Docker : installation du guide PS5 Fedora (`podman pull ghcr.io/open-webui/open-webui:main`, conteneur `open-webui` en `--network=host`, volume `open-webui`, `--restart always`, service `podman-restart.service` activé). Interface sur `http://localhost:8080`.
- **Mise à jour automatique** : la version de `main` est aussi lue via l'API GitHub, pour ne pas attendre le cache de 5 minutes de `raw.githubusercontent.com`.
- **Traductions** : nouvelle clé `item.ai-openwebui-podman.desc` dans les 38 langues (461 clés par fichier). Traduction automatique, non relue par des locuteurs natifs.
- **Documentation** : `all-apps.md` régénéré (41 pages, 264 éléments).

## v0.3.3 — 2026-12-22

- **Dépôt FlatPark** ajouté à la page Dépôts (coché par défaut) : `flatpak remote-add --if-not-exists --system flatpark https://dl.flatpark.org/flatpark.flatpakrepo`.
- **Claude Desktop** (Anthropic) sur la page IA, installé depuis le dépôt FlatPark (`com.anthropic.ClaudeDesktop`), avec l'icône FlatPark.
- **Applications Proton et Deluge (Flathub)** : Deluge (Téléchargements), Proton Mail et Proton Mail Bridge (Email), Proton Meet (Messagerie), Proton Authenticator (Mots de passe), Proton VPN en Flatpak (Réseau et VPN). Proton Pass (`me.proton.Pass`) était déjà présent sur la page Mots de passe.
- **Page d'accueil** : la liste bleue des catégories (chips) est retirée.
- **Traductions** : 8 nouvelles clés dans les 38 langues (460 clés par fichier, mêmes clés partout). Traductions automatiques, non relues par des locuteurs natifs.
- **Documentation** : `all-apps.md` régénéré (41 pages, 263 éléments, type Flatpak (FlatPark)) et README mis à jour.

## v0.3.2 — 2026-12-22

- **Freebuff ajouté sur la page IA** : agent de codage IA gratuit dans le terminal, installé avec `npm install -g freebuff` (Node.js et npm installés si besoin). Aussi disponible sur freebuff.com (bureau, navigateur, mobile).
- **38 langues** dans le sélecteur de langue : français, anglais, allemand, espagnol, italien, portugais, russe, ukrainien, polonais, néerlandais, roumain, grec, turc, arabe, arabe marocain, hébreu, persan, ourdou, hindi, bengali, marathi, tamoul, télougou, gujarati, kannada, pendjabi, chinois simplifié, chinois traditionnel, japonais, coréen, vietnamien, thaï, indonésien, malais, filipino, swahili, haoussa et amharique. Repli automatique sur l'anglais si une clé manque.
- **Documentation complète `all-apps.md`** à la racine : toutes les pages et tous les éléments avec icône, format (RPM, Flatpak, AppImage, Docker, extension GNOME, script), liens et détail de Docker, Podman, Serveur web et Langages. Générée par `tools/gen_all_apps.py`.
- **Applications ajoutées depuis la v0.3.1** : Stamp (Email), LibreWolf (Navigateurs), Rufin, Shortwave et Tuner (Audio), GNOME Podcasts (Audio), Authenticator et Keyguard (Mots de passe), ytDownloader et AB Download Manager (Téléchargements), Moonfin et Jellyfin Server (Streaming), OpenCode, Jan et Freebuff (IA), Upscaler (Images), Mousam (Outils du bureau), RSS Guard Lite et Chaski (Lecture), Keet (Messagerie), ClamUI avec installation automatique de ClamAV (Sécurité).

## v0.3.1 — 2026-12-21

- **Composants réorganisés en plusieurs pages**, placées avant les langages : **Conteneurs Docker** (Docker CE, Portainer, Runtipi), **Conteneurs Podman** (Podman, Podman Desktop, Pods) et **Serveur web**.
- **Serveur web** : Apache (configuration complète), Nginx (configuration complète), LAMP, MariaDB, MySQL, PHP, phpMyAdmin, Nginx Proxy Manager (reverse proxy), Caddy, Cockpit, Webmin et Forgejo. Un **micro-assistant de configuration** règle le domaine, l'email, la racine du site et le reverse proxy optionnel (sous `/app/`) ; chaque script génère un vhost propre, active PHP-FPM, le pare-feu et une page de test.
- **Langages et outils** (Node.js, Python, Java, Go, Rust, Ruby, compilation) déplacés après les conteneurs et le serveur web.
- **Applications ajoutées** : Gradia et Pinta (Images), Halloy (Messagerie), FileZilla, Termius, SSH Studio et SSH Pilot (Réseau), JDownloader (Téléchargements), Kooha (Vidéo), AdwSteamGtk (Outils jeux vidéo), AppImage Pool, AppEditor, Ashy Terminal et Web Apps (Outils du bureau), Wardrobe (GNOME).
- **Personnalisation GNOME** : outils GNOME et extensions GNOME Shell regroupés sur une seule page, en deux sections.
- **fwupd retiré** de la page Entretien et mises à jour.
- **Icônes Dashboard Icons** (dashboardicons.com) pour Docker, Portainer, Podman, Apache, Nginx, MariaDB, MySQL, PHP, phpMyAdmin, Nginx Proxy Manager, Caddy, Cockpit, Webmin et Forgejo.
- Traductions FR / EN complétées (431 clés).

## v0.3.0 — 2026-12-21

- 23 nouvelles pages pour un assistant complet : **Composants système** (juste après Dépôts), Email, Messagerie, Mots de passe, Réseau et VPN, Téléchargements, Organisation et notes, Finances, Images, Audio, **Vidéo** (ex-Multimédia), Streaming, Lecture, **Outils jeux vidéo** (juste après Proton), IA, Virtualisation, Mobile, Personnalisation GNOME, Accessibilité, Périphériques et matériel, Sécurité, Sauvegarde, Entretien et mises à jour, Vérification finale (avant Fin).
- **Composants système** : Docker, Podman, Podman Desktop, Cockpit, Portainer, Runtipi, Forgejo, LAMP, Nginx, Caddy, Nginx Proxy Manager, phpMyAdmin, Node.js/npm, pnpm, Bun, Python, Java, Go, Rust, PHP, Ruby et outils de compilation. Plusieurs applications peuvent être cochées par page, sans limite.
- **Personnalisation GNOME** : GNOME Tweaks, dconf Editor, Onboard (clavier virtuel), thèmes adw-gtk3, Papirus et Bibata, polices de programmation, et les extensions GNOME Shell de `common_gnome_extra.yml` (Dash to Dock, Just Perfection, Tiling Shell, Vitals, Clipboard Indicator et Bluetooth Battery Monitor actives par défaut ; ArcMenu, Blur my Shell, Dhruva, EasyEffects Preset Selector, AppIndicator Support et GSConnect en option).
- **Outils jeux vidéo** : MangoHud, Goverlay, GameMode, gamescope, vkBasalt et AntiMicroX.
- **Vérification finale** : réseau, audio, carte graphique, manette PS5, ventilateur et boost, avec bouton de redémarrage.
- Traductions FR / EN complétées (394 clés).

## v0.2.7 — 2026-12-21

- Page **Applications recommandées par nexgen999** déplacée juste après **PS5 Essentiel** (avant Dépôts).
- Avatar GitHub de nexgen999 : bordure et ombre carrées retirées, la photo est maintenant une simple bulle ronde.
- Ajout de **PS5 Fedora System Manager** sur la page des applications recommandées (archive `main` + `app/install.sh`, icône du dépôt).
- PS5 Essentiel : icône PS5 pour **ps5-linux-tools** (logo blanc sur une petite tuile sombre, lisible en thème clair et sombre) et icône `ps5-hwcon` pour **PS5 Hardware Control**.
- Traductions FR / EN complétées.

## v0.2.6 — 2026-12-21

- Nouvelle page **PS5 Essentiel** (avant Dépôts) : installation obligatoire de **ps5-linux-tools** selon le wiki fan-boost (dépendances `git`, `make`, `gcc`, `zlib-devel`, compilation, `install.sh`), services `ps5fan.service` et `ps5boost.service` activés et service `ps5-performance.service` créé (ventilateur et boost sur on au démarrage) ; ajout de **PS5 Hardware Control** installé sans mot de passe (`--passwordless`). L'assistant vérifie l'état à l'affichage (binaire `ps5_control`, services actifs et activés) et installe automatiquement s'il manque quelque chose d'actif ou d'installé.
- Nouvelle page **Applications recommandées par nexgen999** (avant Fin du setup) : **PS5 Fedora Manager** et **PS5 Fedora Gaming Center** avec leurs icônes, et la photo de profil GitHub de nexgen999 centrée dans une bulle ronde.
- Traductions FR / EN complétées.

## v0.2.5 — 2026-12-21

- Changelog affiché **dans la fenêtre principale** (page interne) avec un bouton **Retour** pour revenir à la page précédente, au lieu d'une fenêtre séparée. Le texte n'est plus sélectionné.
- Jeux : **Steam (RPM)** recommandé (RPM Fusion) avec le choix **Steam (Flatpak)** ; **Lutris** et **Heroic** en **Flatpak** ou en **AppImage** (dernière release GitHub officielle, installée dans `/opt/appimages` avec lanceur au menu) ; ajout d'**Universe** (dépôt COPR `ilyasturki/universe`, icône du dépôt).
- Nouvelle page **Proton** (juste après Jeux) : **ProtonUp-Qt** et **ProtonPlus**.
- Traductions FR / EN complétées.

## v0.2.4 — 2026-12-21

- Multimédia : MPC-QT est remplacé par **mpv** (`io.mpv.Mpv`) ; ajout de **Cine** (`io.github.diegopvlk.Cine`).
- Bureautique : ajout de **Notepadqq** (`com.notepadqq.Notepadqq`), **Notepad Next** (`com.github.dail8859.NotepadNext`) et **Obsidian** (`md.obsidian.Obsidian`).
- Bouton **Retour** réparé : la transition `SLIDE_RIGHT_LEFT` n'existe pas dans GTK 4 et provoquait une exception. La page changeait en interne sans être affichée ; il fallait cliquer sur Retour puis Suivant pour revenir en arrière.
- Barre de titre : deux petites icônes, **Vérifier les mises à jour** et **Lire le changelog** (FR / EN dans l'application).
- Mise à jour automatique au lancement confirmée : l'application vérifie la dernière version (release GitHub et `app/version.txt` de `main`), l'installe seule puis redémarre.
- Changelog du dépôt disponible en français (`CHANGELOG.md`) et en anglais (`CHANGELOG.en.md`).

## v0.2.3 — 2026-12-21

- Correctif : le bouton « Désinstaller l'application » affichait une fenêtre d'erreur du lanceur car le script d'installation arrêtait l'application elle-même pendant sa propre désinstallation (et pendant sa propre mise à jour). Les processus parents sont maintenant épargnés.

## v0.2.2 — 2026-12-21

- Cause du « l'application ne se lance pas » corrigée : avec le mode « instance unique » de GTK, une ancienne instance bloquée sans fenêtre gardait l'identifiant de l'application et chaque nouveau lancement s'arrêtait aussitôt, sans message ni journal. Chaque lancement ouvre désormais sa propre fenêtre (`NON_UNIQUE`) et l'installation arrête les anciennes instances.

## v0.2.1 — 2026-12-21

- Le lanceur capture toute la sortie d'erreur de Python (même une erreur d'import), l'écrit dans `~/.local/state/ps5-first-run/launch-error.log` et l'affiche.
- Nouveau `install.sh` à la racine du dépôt pour installer depuis un clone dans le dossier personnel.

## v0.2.0 — 2026-12-21

- Lanceur bash : détection de Python + PyGObject + GTK 4.0 + Libadwaita 1, message clair si une bibliothèque manque, journal `launch-error.log`.
- `install.sh` vérifie la pile complète GTK4 / Libadwaita et le lanceur.
- `tools/bootstrap.sh` télécharge toujours l'archive de `main` (option `PS5FR_USE_RELEASE=1` pour une release).
- README : section « Aperçu » avec les captures d'écran de la maquette (`docs/screenshots/`).

## v0.1.0 — 2026-12-21

Première version de **PS5 Fedora - First Run Assistant**.

- Assistant GTK4 / Libadwaita en 12 pages ordonnées et modulaires : accueil, langue FR/EN, dépôts RPM et Flatpak, Bazaar, navigateurs, bureautique, multimédia, jeux, développement, outils du bureau, liens utiles, fin du setup.
- Terminal intégré avec journal coloré et barre de progression pour chaque installation.
- Mise à jour automatique au lancement, installation seule et relance de l'application.
- Démarrage automatique à l'ouverture de session, option « Ne plus afficher au démarrage ».
- Boutons « Relancer le setup » et « Désinstaller l'application » sur la dernière page.
- Installation à distance en une ligne (`tools/bootstrap.sh`).
- Maquette visuelle de l'interface (`mockup/index.html`).
