# Changelog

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
