# Changelog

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
