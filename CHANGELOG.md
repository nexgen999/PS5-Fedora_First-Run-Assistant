# Changelog

## v0.2.3 — 2026-12-21

- Correctif : le bouton « Désinstaller l'application » affichait une fenêtre
  d'erreur du lanceur (« L'assistant s'est arrêté avec le code … ») car
  `stop_instances` arrêtait l'application elle-même pendant sa propre
  désinstallation (et pendant sa propre mise à jour). Les processus parents
  de l'installation sont maintenant épargnés : l'application se ferme
  proprement après la désinstallation.
- Nouvelle version dans `version.txt`, la maquette et les captures.

## v0.2.2 — 2026-12-21

Cause du « l'application ne se lance pas » trouvée et corrigée.

- Avec le mode « instance unique » de GTK, une ancienne instance bloquée sans
  fenêtre (version 0.1.0 lancée au démarrage automatique, plantée avant
  d'afficher sa fenêtre) gardait l'identifiant de l'application : chaque
  nouveau lancement transmettait la demande à cette instance et s'arrêtait
  aussitôt avec le code 0, sans fenêtre, sans message et sans journal.
  L'application utilise maintenant `Gio.ApplicationFlags.NON_UNIQUE` : chaque
  lancement ouvre sa propre fenêtre.
- `install.sh` (installation et désinstallation) arrête les instances en cours,
  y compris les anciennes bloquées.
- Vérifié dans une vraie session D-Bus : avant correctif, 2e lancement = code 0
  en 0,7 s sans message ; après correctif, la 2e instance reste ouverte.

## v0.2.1 — 2026-12-21

Diagnostic de lancement complet et installation depuis un clone.

- Lanceur : la sortie d'erreur de Python est toujours capturée, ajoutée à
  `~/.local/state/ps5-first-run/launch-error.log` et affichée (Zenity ou
  notification) avec le code de sortie, même pour une erreur avant le
  démarrage de l'interface.
- `frun/__main__.py` : une erreur d'import écrit elle-même le journal.
- Nouveau `install.sh` à la racine du dépôt : `sudo bash install.sh` depuis un
  clone installe `app/` dans `/opt/ps5-first-run`.
- README : section « Installation depuis un dossier dans ton répertoire
  (clone) » et lancement direct `./app/ps5-first-run`.

## v0.2.0 — 2026-12-21

Fiabilisation du lancement et aperçu dans le README.

- Lanceur `app/ps5-first-run` réécrit en bash : cherche un Python qui possède
  PyGObject + GTK 4.0 + Libadwaita 1, affiche un message clair (terminal,
  Zenity ou notification) si une bibliothèque manque, et écrit les erreurs
  dans `~/.local/state/ps5-first-run/launch-error.log`.
- `frun/app.py` : capture et journalise toute exception au lancement ou dans
  `do_activate` (au lieu de laisser un processus sans fenêtre), puis quitte
  avec un code d'erreur.
- `install.sh` : teste la pile complète `gi` + GTK 4.0 + Adw 1 (et non plus
  seulement `import gi`), installe les paquets attendus si besoin, et vérifie
  que le lanceur répond bien avec le numéro de version.
- `tools/bootstrap.sh` : télécharge toujours l'archive de `main` (la plus
  récente), `PS5FR_USE_RELEASE=1` pour préférer la dernière release.
- Nouvelle entrée `frun/__main__.py` (`python3 -m frun`).
- README : section « Aperçu » avec les captures d'écran des sept écrans de la
  maquette (`docs/screenshots/`).
- Maquette : logo Fedora affiché en entier (viewBox ajouté) et version
  lue depuis `app/version.txt`.

## v0.1.0 — 2026-12-21

Première version de **PS5 Fedora - First Run Assistant**.

- Assistant GTK4 / Libadwaita en 12 pages ordonnées et modulaires.
- Pages : accueil (logo officiel Fedora), langue FR/EN, dépôts RPM et Flatpak, Bazaar, navigateurs, bureautique, multimédia, jeux, développement, outils du bureau, liens utiles, fin du setup.
- Terminal intégré avec journal coloré et barre de progression pour chaque installation.
- Mise à jour automatique au lancement, installation seule et relance de l'application.
- Numéro de version affiché dans le coin de la barre de titre.
- Démarrage automatique à l'ouverture de session, option « Ne plus afficher au démarrage ».
- Boutons « Relancer le setup » et « Désinstaller l'application » sur la dernière page.
- Installation à distance en une ligne (`tools/bootstrap.sh`), archive de release limitée aux fichiers de l'application.
- Maquette visuelle de l'interface (`mockup/index.html`).
