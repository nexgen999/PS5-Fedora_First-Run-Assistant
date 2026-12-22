# Toutes les applications, composants et services du PS5 Fedora First Run Assistant

Documentation complète générée à partir du code source (version **0.3.8**) : **41 pages**, **265 éléments sélectionnables** (dont `repo-refresh`, interrupteur de la page Dépôts). Chaque élément est présenté avec son icône, son format (RPM, Flatpak, AppImage, Docker, extension GNOME ou script), ses liens et exactement ce que le setup installe.

L'interface est proposée en **38 langues** (français, anglais, allemand, espagnol, italien, portugais, russe, ukrainien, polonais, néerlandais, roumain, grec, turc, arabe, arabe marocain, hébreu, persan, ourdou, hindi, bengali, marathi, tamoul, télougou, gujarati, kannada, pendjabi, chinois simplifié, chinois traditionnel, japonais, coréen, vietnamien, thaï, indonésien, malais, filipino, swahili, haoussa, amharique) avec un repli automatique sur l'anglais : `app/langs/<code>.json` et `app/frun/i18n.py`.

## Légende

- **RPM (dnf)** : paquet installé par `dnf` depuis les dépôts Fedora, RPM Fusion, Terra, negativo17, COPR ou un dépôt tiers ajouté par le script.
- **Flatpak (Flathub)** : application installée par `flatpak install -y --system --noninteractive --or-update flathub <app-id>`. Le lien Flathub et l'icône Flathub sont donnés pour chaque application.
- **Flatpak (FlatPark)** : application installée depuis le dépôt FlatPark (`https://dl.flatpark.org/flatpark.flatpakrepo`) par `flatpak install -y --system --noninteractive --or-update flatpark <app-id>`. Le dépôt FlatPark doit être ajouté à la page Dépôts.
- **AppImage (dernière release GitHub)** : le script interroge l'API GitHub, télécharge l'AppImage `x86_64`, l'installe dans `/opt/appimages/<nom>.AppImage`, crée le lien `/usr/local/bin/<nom>` et l'entrée de menu `.desktop` avec l'icône Flathub.
- **Docker** : image de conteneur lancée avec `docker run` (l'élément Docker CE est requis).
- **Extension GNOME Shell** : téléchargement de la version compatible avec le shell depuis `extensions.gnome.org`, installation dans `/usr/share/gnome-shell/extensions/<uuid>` et activation via `dconf` (base système `/etc/dconf/db/local.d/00-ps5-extensions`).
- **Script shell** : suite de commandes exécutées avec les droits administrateur (dépôts, téléchargements, services systemd, fichiers de configuration). Le script complet est fourni quand il est utile.
- **Icônes** : `flathub:<app-id>` = icône téléchargée depuis Flathub (`dl.flathub.org`) ; `flatpark:<app-id>` = icône FlatPark (`flatpark.org/icons`) ; `dash:<nom>` = icône Dashboard Icons (`dashboardicons.com`) ; `file:<nom>` = icône locale de `app/icons` ; un nom symbolic = icône du thème GNOME.
- **Badges** : « Recommandé », « Obligatoire », « Optionnel », « Docker requis », « RPM Fusion requis », « Terra requis », « Codecs », « Actif par défaut ».

## Sommaire des pages

| N° | Ordre | Page | ID | Éléments | Sélectionnés par défaut |
| --- | --- | --- | --- | --- | --- |
| 1 | 10 | Bienvenue | `welcome` | 0 | aucun |
| 2 | 20 | Langue de l'interface | `language` | 0 | aucun |
| 3 | 25 | PS5 Essentiel | `essentials` | 2 | `essential-hwcon` |
| 4 | 27 | Applications recommandées par nexgen999 | `devapps` | 3 | `devrec-manager`, `devrec-gaming-center`, `devrec-system-manager` |
| 5 | 30 | Dépôts RPM et Flatpak | `repos` | 9 | `repo-rpmfusion-free`, `repo-rpmfusion-nonfree`, `repo-flatpak`, `repo-flathub`, `repo-flatpark`, `repo-refresh (interrupteur)` |
| 6 | 32 | Conteneurs Docker | `docker` | 3 | `sys-docker` |
| 7 | 33 | Conteneurs Podman | `podman` | 3 | `sys-podman`, `sys-podman-desktop` |
| 8 | 34 | Serveur web | `webserver` | 12 | aucun |
| 9 | 35 | Langages et outils | `syscomponents` | 9 | `sys-buildtools`, `sys-python`, `sys-node` |
| 10 | 40 | Boutique d'applications Bazaar | `bazaar` | 1 | aucun |
| 11 | 50 | Navigateurs web | `browsers` | 8 | `browser-firefox` |
| 12 | 55 | Email | `email` | 8 | aucun |
| 13 | 56 | Messagerie | `messaging` | 11 | aucun |
| 14 | 57 | Mots de passe | `passwords` | 8 | aucun |
| 15 | 58 | Réseau et VPN | `network` | 14 | aucun |
| 16 | 59 | Téléchargements | `downloads` | 9 | `dl-qbittorrent` |
| 17 | 60 | Bureautique | `office` | 6 | `office-libreoffice` |
| 18 | 61 | Organisation et notes | `organization` | 7 | aucun |
| 19 | 64 | Finances | `finance` | 2 | aucun |
| 20 | 65 | Images | `images` | 13 | aucun |
| 21 | 68 | Audio | `audio` | 14 | `aud-easyeffects` |
| 22 | 72 | Vidéo et films | `multimedia` | 12 | `media-mpv`, `vid-kooha`, `media-codecs` |
| 23 | 74 | Streaming et lecture | `streaming` | 7 | aucun |
| 24 | 76 | Lecture | `reading` | 5 | aucun |
| 25 | 80 | Jeux | `games` | 9 | `game-steam-rpm`, `game-lutris`, `game-heroic`, `game-universe` |
| 26 | 85 | Proton | `proton` | 2 | `proton-protonup` |
| 27 | 86 | Outils jeux vidéo | `gameextras` | 7 | `ge-mangohud`, `ge-gamescope`, `ge-goverlay` |
| 28 | 88 | IA | `ai` | 8 | aucun |
| 29 | 90 | Développement | `coding` | 4 | `dev-vscodium`, `dev-git` |
| 30 | 92 | Virtualisation | `virtualization` | 5 | aucun |
| 31 | 95 | Mobile | `mobile` | 5 | `mob-kdeconnect`, `mob-localsend` |
| 32 | 99 | Personnalisation GNOME | `gnome` | 20 | `gx-dock`, `gx-perfection`, `gx-tiling`, `gx-vitals`, `gx-clipboard`, `gx-btmon` |
| 33 | 100 | Outils du bureau | `utilities` | 11 | `util-extension-manager`, `util-appimagepool`, `util-webapps`, `util-ignition` |
| 34 | 102 | Accessibilité | `accessibility` | 5 | aucun |
| 35 | 104 | Périphériques et matériel | `hardware` | 7 | aucun |
| 36 | 106 | Sécurité et confidentialité | `security` | 6 | aucun |
| 37 | 108 | Sauvegarde et synchronisation | `backup` | 7 | aucun |
| 38 | 109 | Entretien et mises à jour | `maintenance` | 4 | aucun |
| 39 | 110 | Liens utiles | `links` | 0 | aucun |
| 40 | 120 | Vérification finale | `verify` | 0 | aucun |
| 41 | 130 | Setup terminé | `finish` | 0 | aucun |

## Détail par catégorie et par page

### 1. Bienvenue (`welcome`, ordre 10)

Page d'accueil (logo Fedora, présentation, version). Aucun élément à installer.

### 2. Langue de l'interface (`language`, ordre 20)

Choisissez la langue utilisée par l'assistant.

Choix de la langue de l'interface (français ou anglais). La langue est appliquée immédiatement et enregistrée dans la configuration.

### 3. PS5 Essentiel (`essentials`, ordre 25)

Réglages indispensables sur PS5 : ventilation et boost (ps5-linux-tools) et contrôle du matériel.

#### 3.1. ps5-linux-tools — Ventilation et boost (`essential-tools`)

<img src="app/icons/playstation5.png" width="32" height="32" alt="Icône ps5-linux-tools — Ventilation et boost"> icône locale `file:playstation5` ([app/icons/playstation5.png](app/icons/playstation5.png))

Installe ps5-linux-tools avec ses dépendances, active ps5fan.service et ps5boost.service et crée ps5-performance.service (ventilateur et boost sur on au démarrage).

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Obligatoire
- **Identifiant interne** : `essential-tools`
- **Liens** : Site ou code source : <https://github.com/ps5-linux/ps5-linux-tools> ; Site ou code source : <https://github.com/ps5-linux>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `git`, `make`, `gcc`, `zlib-devel`
   - URL appelées par le script : <https://github.com/ps5-linux/ps5-linux-tools>
   - Services activés : `ps5fan.service`, `ps5boost.service`, `ps5-performance.service`

<details>
<summary>Script complet</summary>

```bash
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
```

</details>

#### 3.2. PS5 Hardware Control (`essential-hwcon`)

<img src="app/icons/ps5-hwcon.png" width="32" height="32" alt="Icône PS5 Hardware Control"> icône locale `file:ps5-hwcon` ([app/icons/ps5-hwcon.png](app/icons/ps5-hwcon.png))

Contrôle du matériel PS5 : ventilateur, fréquences CPU/GPU, LED. Installation sans mot de passe.

- **Format / type d'installation** : Script (téléchargement et installation)
- **Sélection par défaut** : oui, coché par défaut
- **Identifiant interne** : `essential-hwcon`
- **Liens** : Site ou code source : <https://github.com/NotHavocc/ps5-hwcon-gui>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - URL appelées par le script : <https://raw.githubusercontent.com/NotHavocc/ps5-hwcon-gui/main/install.sh>

<details>
<summary>Script complet</summary>

```bash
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
```

</details>

---

### 4. Applications recommandées par nexgen999 (`devapps`, ordre 27)

Applications PS5 Fedora créées par le développeur de l'assistant.

#### 4.1. PS5 Fedora Manager (`devrec-manager`)

<img src="app/icons/ps5-manager.png" width="32" height="32" alt="Icône PS5 Fedora Manager"> icône locale `file:ps5-manager` ([app/icons/ps5-manager.png](app/icons/ps5-manager.png))

Gestionnaire tout-en-un pour PS5 Fedora : paquets, Flatpak, services, mises à jour et réglages système.

- **Format / type d'installation** : Script (téléchargement et installation)
- **Sélection par défaut** : oui, coché par défaut
- **Identifiant interne** : `devrec-manager`
- **Liens** : Site ou code source : <https://github.com/nexgen999/ps5-fedora-manager>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - URL appelées par le script : <https://github.com/nexgen999/ps5-fedora-manager/archive/refs/heads/main.tar.gz>

<details>
<summary>Script complet</summary>

```bash
set -e
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
curl -fsSL https://github.com/nexgen999/ps5-fedora-manager/archive/refs/heads/main.tar.gz -o "$TMP/manager.tar.gz"
tar -xzf "$TMP/manager.tar.gz" -C "$TMP"
SCRIPT="$(find "$TMP" -maxdepth 3 -type f -name install.sh | head -n 1)"
[ -n "$SCRIPT" ] || { echo "install.sh introuvable dans l'archive PS5 Fedora Manager"; exit 1; }
bash "$SCRIPT"
```

</details>

#### 4.2. PS5 Fedora Gaming Center (`devrec-gaming-center`)

<img src="app/icons/gaming-center.png" width="32" height="32" alt="Icône PS5 Fedora Gaming Center"> icône locale `file:gaming-center` ([app/icons/gaming-center.png](app/icons/gaming-center.png))

Centre de jeux : émulateurs, launchers et outils gaming regroupés dans une seule application.

- **Format / type d'installation** : Script (téléchargement et installation)
- **Sélection par défaut** : oui, coché par défaut
- **Identifiant interne** : `devrec-gaming-center`
- **Liens** : Site ou code source : <https://github.com/nexgen999/PS5-Fedora_Gaming-Center>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - URL appelées par le script : <https://github.com/nexgen999/PS5-Fedora_Gaming-Center/archive/refs/heads/main.tar.gz>

<details>
<summary>Script complet</summary>

```bash
set -e
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
curl -fsSL https://github.com/nexgen999/PS5-Fedora_Gaming-Center/archive/refs/heads/main.tar.gz -o "$TMP/gc.tar.gz"
tar -xzf "$TMP/gc.tar.gz" -C "$TMP"
SCRIPT="$(find "$TMP" -maxdepth 4 -type f -path '*/app/install.sh' | head -n 1)"
[ -n "$SCRIPT" ] || { echo "app/install.sh introuvable dans l'archive Gaming Center"; exit 1; }
bash "$SCRIPT" --source "$(dirname "$SCRIPT")"
```

</details>

#### 4.3. PS5 Fedora System Manager (`devrec-system-manager`)

<img src="app/icons/system-manager.png" width="32" height="32" alt="Icône PS5 Fedora System Manager"> icône locale `file:system-manager` ([app/icons/system-manager.png](app/icons/system-manager.png))

Maintenance complète de Fedora : DNF, Flatpak, Pacman, dépôts, AppImages et système.

- **Format / type d'installation** : Script (téléchargement et installation)
- **Sélection par défaut** : oui, coché par défaut
- **Identifiant interne** : `devrec-system-manager`
- **Liens** : Site ou code source : <https://github.com/nexgen999/PS5-Fedora_System-Manager>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - URL appelées par le script : <https://github.com/nexgen999/PS5-Fedora_System-Manager/archive/refs/heads/main.tar.gz>

<details>
<summary>Script complet</summary>

```bash
set -e
TMP="$(mktemp -d)"
trap 'rm -rf "$TMP"' EXIT
curl -fsSL https://github.com/nexgen999/PS5-Fedora_System-Manager/archive/refs/heads/main.tar.gz -o "$TMP/sm.tar.gz"
tar -xzf "$TMP/sm.tar.gz" -C "$TMP"
SCRIPT="$(find "$TMP" -maxdepth 4 -type f -path '*/app/install.sh' | head -n 1)"
[ -n "$SCRIPT" ] || { echo "app/install.sh introuvable dans l'archive System Manager"; exit 1; }
bash "$SCRIPT" --source "$(dirname "$SCRIPT")"
```

</details>

---

### 5. Dépôts RPM et Flatpak (`repos`, ordre 30)

Ajoutez les dépôts recommandés pour Fedora 45, les codecs et les applications Flatpak. Les dépôts sont ensuite actualisés.

#### 5.1. RPM Fusion Free (`repo-rpmfusion-free`)

icône système GNOME `network-server-symbolic`

Dépôt RPM Fusion Free : paquets libres, pilotes et multimédia.

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `repo-rpmfusion-free`
- **Liens** : Site ou code source : <https://rpmfusion.org> ; Site ou code source : <https://mirrors.rpmfusion.org/free/fedora/>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `%fedora).noarch.rpm`

<details>
<summary>Script complet</summary>

```bash
dnf install -y https://mirrors.rpmfusion.org/free/fedora/rpmfusion-free-release-$(rpm -E %fedora).noarch.rpm
```

</details>

#### 5.2. RPM Fusion Nonfree (`repo-rpmfusion-nonfree`)

icône système GNOME `network-server-symbolic`

Dépôt RPM Fusion Nonfree : pilotes propriétaires et logiciels non libres.

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `repo-rpmfusion-nonfree`
- **Liens** : Site ou code source : <https://rpmfusion.org> ; Site ou code source : <https://mirrors.rpmfusion.org/nonfree/fedora/>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `%fedora).noarch.rpm`

<details>
<summary>Script complet</summary>

```bash
dnf install -y https://mirrors.rpmfusion.org/nonfree/fedora/rpmfusion-nonfree-release-$(rpm -E %fedora).noarch.rpm
```

</details>

#### 5.3. Fedora Cisco OpenH264 (`repo-openh264`)

icône système GNOME `video-x-generic-symbolic`

Dépôt Fedora Cisco OpenH264 pour la lecture vidéo H.264.

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `repo-openh264`
- **Liens** : Site ou code source : <https://fedoraproject.org/wiki/OpenH264>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Configuration de dépôt : `dnf config-manager setopt fedora-cisco-openh264.enabled=1 || true; dnf makecache -y --repo fedora-cisco-openh264 || true`

<details>
<summary>Script complet</summary>

```bash
dnf config-manager setopt fedora-cisco-openh264.enabled=1 || true; dnf makecache -y --repo fedora-cisco-openh264 || true
```

</details>

#### 5.4. Flatpak (`repo-flatpak`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/flatpak.png" width="32" height="32" alt="Icône Flatpak"> icône Dashboard Icons (`dash:flatpak`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/flatpak.png — catalogue : https://dashboardicons.com

Installe Flatpak, la technologie d'applications isolées.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `repo-flatpak`
- **Liens** : Site ou code source : <https://flatpak.org> ; Site ou code source : <https://docs.flatpak.org>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable flatpak` (droits administrateur)

#### 5.5. Flathub (`repo-flathub`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/flathub.png" width="32" height="32" alt="Icône Flathub"> icône Dashboard Icons (`dash:flathub`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/flathub.png — catalogue : https://dashboardicons.com

Ajoute le magasin Flathub, source de la plupart des applications.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `repo-flathub`
- **Liens** : Site ou code source : <https://flathub.org>

**Installation exécutée par le setup :**

1. Commande : `flatpak remote-add --if-not-exists --system flathub https://flathub.org/repo/flathub.flatpakrepo` (droits administrateur)

#### 5.6. FlatPark (`repo-flatpark`)

<img src="app/icons/flatpark.png" width="32" height="32" alt="Icône FlatPark"> icône locale `file:flatpark` ([app/icons/flatpark.png](app/icons/flatpark.png))

Ajoute le dépôt Flatpak FlatPark : applications supplémentaires, dont Claude Desktop.

- **Format / type d'installation** : Flatpak (FlatPark)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `repo-flatpark`
- **Liens** : Site ou code source : <https://flatpark.org> ; Site ou code source : <https://flatpark.org/docs/users/setup/>

**Installation exécutée par le setup :**

1. Commande : `flatpak remote-add --if-not-exists --system flatpark https://dl.flatpark.org/flatpark.flatpakrepo` (droits administrateur)

#### 5.7. Terra (`repo-terra`)

<img src="app/icons/terra.svg" width="32" height="32" alt="Icône Terra"> icône locale `file:terra` ([app/icons/terra.svg](app/icons/terra.svg))

Dépôt tiers Terra : paquets récents et outils supplémentaires.

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Optionnel
- **Identifiant interne** : `repo-terra`
- **Liens** : Site ou code source : <https://developer.fyralabs.com/terra>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `'terra,'`, `terra-release`, `terra-gpg-keys`

<details>
<summary>Script complet</summary>

```bash
dnf install -y --nogpgcheck --repofrompath 'terra,https://repos.fyralabs.com/terra$releasever' terra-release terra-gpg-keys
```

</details>

#### 5.8. negativo17 Multimedia (`repo-negativo17`)

icône système GNOME `video-x-generic-symbolic`

Dépôt tiers negativo17 Multimedia : codecs et pilotes multimédias.

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Codecs
- **Identifiant interne** : `repo-negativo17`
- **Liens** : Site ou code source : <https://negativo17.org> ; Site ou code source : <https://negativo17.org/repos/fedora-multimedia.repo>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `dnf-plugins-core`, `dnf`, `config-manager`, `addrepo`
   - Configuration de dépôt : `dnf install -y dnf-plugins-core && dnf config-manager addrepo --from-repofile=https://negativo17.org/repos/fedora-multimedia.repo`
   - URL appelées par le script : <https://negativo17.org/repos/fedora-multimedia.repo>

<details>
<summary>Script complet</summary>

```bash
dnf install -y dnf-plugins-core && dnf config-manager addrepo --from-repofile=https://negativo17.org/repos/fedora-multimedia.repo
```

</details>

#### 5.9. Actualiser les dépôts après l'ajout (`repo-refresh`)

icône système GNOME `view-refresh-symbolic`

Met à jour la liste des paquets DNF et les informations Flatpak.

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : oui, activé par défaut
- **Identifiant interne** : `repo-refresh`

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
2. Script shell (droits administrateur)

<details>
<summary>Script complet 1</summary>

```bash
dnf makecache --refresh -y
```

</details>

<details>
<summary>Script complet 2</summary>

```bash
flatpak update --appstream -y --system || true
```

</details>

---

### 6. Conteneurs Docker (`docker`, ordre 32)

Docker CE, Docker Compose, Portainer et Runtipi pour lancer vos applications en conteneurs.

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

### Liste détaillée des éléments de la page

#### 6.1. Docker CE (`sys-docker`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/docker.png" width="32" height="32" alt="Icône Docker CE"> icône Dashboard Icons (`dash:docker`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/docker.png — catalogue : https://dashboardicons.com

Docker CE, Docker CLI, containerd, Buildx et Docker Compose depuis le dépôt officiel Docker. Ajoute votre compte au groupe docker.

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : oui, coché par défaut
- **Identifiant interne** : `sys-docker`
- **Liens** : Site ou code source : <https://docs.docker.com/engine/install/fedora/> ; Site ou code source : <https://download.docker.com/linux/fedora/docker-ce.repo> ; Site ou code source : <https://www.docker.com>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `dnf-plugins-core`
   - Configuration de dépôt : `dnf config-manager addrepo --from-repofile=https://download.docker.com/linux/fedora/docker-ce.repo`
   - Paquets RPM (dnf) : `docker-ce`, `docker-ce-cli`, `containerd.io`, `docker-buildx-plugin`, `docker-compose-plugin`
   - URL appelées par le script : <https://download.docker.com/linux/fedora/docker-ce.repo>
   - Services activés : `docker`

<details>
<summary>Script complet</summary>

```bash
set -e
dnf install -y dnf-plugins-core
dnf config-manager addrepo --from-repofile=https://download.docker.com/linux/fedora/docker-ce.repo
dnf install -y docker-ce docker-ce-cli containerd.io docker-buildx-plugin docker-compose-plugin
systemctl enable --now docker
REAL_USER="$(getent passwd "${PKEXEC_UID:-0}" | cut -d: -f1)"
if [ -n "$REAL_USER" ] && [ "$REAL_USER" != "root" ]; then
    usermod -aG docker "$REAL_USER" || true
fi
```

</details>

#### 6.2. Portainer (`sys-portainer`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/portainer.png" width="32" height="32" alt="Icône Portainer"> icône Dashboard Icons (`dash:portainer`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/portainer.png — catalogue : https://dashboardicons.com

Interface web pour gérer Docker et les piles de conteneurs (port 9443). Docker doit être installé.

- **Format / type d'installation** : Script + image Docker
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Docker requis
- **Identifiant interne** : `sys-portainer`
- **Liens** : Site ou code source : <https://www.portainer.io> ; Site ou code source : <https://hub.docker.com/r/portainer/portainer-ce>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Services activés : `docker`
   - Conteneur Docker : image `portainer/portainer-ce:lts`, ports `9443:9443, 8000:8000`, volumes `/var/run/docker.sock:/var/run/docker.sock, portainer_data:/data`

<details>
<summary>Script complet</summary>

```bash
set -e
systemctl enable --now docker 2>/dev/null || true
docker volume create portainer_data >/dev/null
docker run -d --name portainer --restart=always -p 9443:9443 -p 8000:8000 \
    -v /var/run/docker.sock:/var/run/docker.sock -v portainer_data:/data \
    portainer/portainer-ce:lts >/dev/null
```

</details>

#### 6.3. Runtipi (`sys-runtipi`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/tipi.png" width="32" height="32" alt="Icône Runtipi"> icône Dashboard Icons (`dash:tipi`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/tipi.png — catalogue : https://dashboardicons.com

Serveur d'applications auto-hébergées en un clic (Docker requis).

- **Format / type d'installation** : Script officiel + Docker
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Docker requis
- **Identifiant interne** : `sys-runtipi`
- **Liens** : Site ou code source : <https://runtipi.io> ; Site ou code source : <https://setup.runtipi.io>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - URL appelées par le script : <https://setup.runtipi.io>
   - Services activés : `docker`

<details>
<summary>Script complet</summary>

```bash
set -e
systemctl enable --now docker 2>/dev/null || true
curl -fsSL https://setup.runtipi.io | bash
```

</details>

---

### 7. Conteneurs Podman (`podman`, ordre 33)

Tout ce qui va avec Podman : moteur sans démon, Podman Desktop et Pods.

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

### Liste détaillée des éléments de la page

#### 7.1. Podman (`sys-podman`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/podman.png" width="32" height="32" alt="Icône Podman"> icône Dashboard Icons (`dash:podman`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/podman.png — catalogue : https://dashboardicons.com

Podman et podman-compose, moteur de conteneurs sans démon.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : oui, coché par défaut
- **Identifiant interne** : `sys-podman`
- **Liens** : Site ou code source : <https://podman.io> ; Site ou code source : <https://docs.podman.io> ; Site ou code source : <https://github.com/containers/podman>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable podman podman-compose` (droits administrateur)

#### 7.2. Podman Desktop (`sys-podman-desktop`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.podman_desktop.PodmanDesktop.png" width="32" height="32" alt="Icône Podman Desktop"> icône Flathub (`flathub:io.podman_desktop.PodmanDesktop`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.podman_desktop.PodmanDesktop.png

Interface graphique pour gérer Podman, les images et les conteneurs.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : oui, coché par défaut
- **Identifiant interne** : `sys-podman-desktop`
- **Liens** : Flathub : <https://flathub.org/apps/io.podman_desktop.PodmanDesktop> ; Site ou code source : <https://podman-desktop.io> ; Site ou code source : <https://github.com/containers/podman-desktop>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.podman_desktop.PodmanDesktop` (droits administrateur)

#### 7.3. Pods (`sys-pods`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.github.marhkb.Pods.png" width="32" height="32" alt="Icône Pods"> icône Flathub (`flathub:com.github.marhkb.Pods`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.github.marhkb.Pods.png

Pods : interface graphique simple pour gérer vos conteneurs Podman (images, volumes, réseaux).

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `sys-pods`
- **Liens** : Flathub : <https://flathub.org/apps/com.github.marhkb.Pods> ; Site ou code source : <https://github.com/marhkb/pods>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.github.marhkb.Pods` (droits administrateur)

---

### 8. Serveur web (`webserver`, ordre 34)

Apache, Nginx, bases de données, PHP, phpMyAdmin, reverse proxy et interfaces web d'administration.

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

### Liste détaillée des éléments de la page

#### 8.1. Apache (configuration complète) (`sys-apache`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/apache.png" width="32" height="32" alt="Icône Apache (configuration complète)"> icône Dashboard Icons (`dash:apache`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/apache.png — catalogue : https://dashboardicons.com

Apache avec configuration complète : PHP-FPM, vhost du micro-assistant (domaine, racine, email), reverse proxy optionnel, pare-feu et page de test.

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `sys-apache`
- **Liens** : Site ou code source : <https://httpd.apache.org> ; Site ou code source : <https://httpd.apache.org/docs/>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `httpd`, `mod_ssl`, `php`, `php-cli`, `php-fpm`, `php-mysqlnd`, `php-gd`, `php-mbstring`, `php-xml`, `php-zip`, `php-intl`
   - URL appelées par le script : <http://ps5.local/>
   - Services activés : `php-fpm`, `httpd`

<details>
<summary>Script complet</summary>

```bash
set -e
dnf install -y httpd mod_ssl php php-cli php-fpm php-mysqlnd php-gd php-mbstring php-xml php-zip php-intl
install -d -m 0755 "/var/www/ps5-site"
cat > "/var/www/ps5-site/index.html" <<'EOF'
<!doctype html>
<html lang="fr">
<head><meta charset="utf-8"><title>Serveur web prêt</title></head>
<body><h1>Serveur web prêt</h1><p>ps5.local — Apache</p></body>
</html>
EOF
cat > "/var/www/ps5-site/info.php" <<'EOF'
<?php phpinfo();
EOF
cat > /etc/httpd/conf.d/ps5-site.conf <<'EOF'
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

EOF
systemctl enable --now php-fpm
httpd -t
systemctl enable --now httpd
systemctl restart php-fpm httpd
chcon -R -t httpd_sys_content_t "/var/www/ps5-site" 2>/dev/null || true
setsebool -P httpd_can_network_connect 1 2>/dev/null || true
if systemctl is-active --quiet firewalld; then
    firewall-cmd --permanent --add-service=http --add-service=https >/dev/null
    firewall-cmd --reload >/dev/null
fi
echo "Apache configuré : http://ps5.local/ (racine /var/www/ps5-site)"
```

</details>

#### 8.2. Nginx (configuration complète) (`sys-nginx`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/nginx.png" width="32" height="32" alt="Icône Nginx (configuration complète)"> icône Dashboard Icons (`dash:nginx`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/nginx.png — catalogue : https://dashboardicons.com

Nginx avec configuration complète : PHP-FPM, site du micro-assistant (domaine, racine, reverse proxy optionnel), en-têtes de sécurité, pare-feu et page de test.

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `sys-nginx`
- **Liens** : Site ou code source : <https://nginx.org> ; Site ou code source : <https://nginx.org/en/docs/>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `nginx`, `php`, `php-cli`, `php-fpm`, `php-mysqlnd`, `php-gd`, `php-mbstring`, `php-xml`, `php-zip`, `php-intl`
   - URL appelées par le script : <http://ps5.local/>
   - Services activés : `php-fpm`, `nginx`

<details>
<summary>Script complet</summary>

```bash
set -e
dnf install -y nginx php php-cli php-fpm php-mysqlnd php-gd php-mbstring php-xml php-zip php-intl
install -d -m 0755 "/var/www/ps5-site"
cat > "/var/www/ps5-site/index.html" <<'EOF'
<!doctype html>
<html lang="fr">
<head><meta charset="utf-8"><title>Serveur web prêt</title></head>
<body><h1>Serveur web prêt</h1><p>ps5.local — Nginx</p></body>
</html>
EOF
cat > "/var/www/ps5-site/info.php" <<'EOF'
<?php phpinfo();
EOF
if [ -f /etc/php-fpm.d/www.conf ]; then
    sed -i 's/^user = .*/user = nginx/' /etc/php-fpm.d/www.conf
    sed -i 's/^group = .*/group = nginx/' /etc/php-fpm.d/www.conf
    sed -i 's/^listen.owner = .*/listen.owner = nginx/' /etc/php-fpm.d/www.conf
    sed -i 's/^listen.group = .*/listen.group = nginx/' /etc/php-fpm.d/www.conf
    sed -i 's/^listen.acl_users = .*/listen.acl_users = apache,nginx/' /etc/php-fpm.d/www.conf
fi
cat > /etc/nginx/conf.d/ps5-site.conf <<'EOF'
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

EOF
rm -f /etc/nginx/conf.d/default.conf
nginx -t
systemctl enable --now php-fpm nginx
systemctl restart php-fpm nginx
chcon -R -t httpd_sys_content_t "/var/www/ps5-site" 2>/dev/null || true
setsebool -P httpd_can_network_connect 1 2>/dev/null || true
if systemctl is-active --quiet firewalld; then
    firewall-cmd --permanent --add-service=http --add-service=https >/dev/null
    firewall-cmd --reload >/dev/null
fi
echo "Nginx configuré : http://ps5.local/ (racine /var/www/ps5-site)"
```

</details>

#### 8.3. LAMP (Apache, MariaDB, PHP) (`sys-lamp`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/apache.png" width="32" height="32" alt="Icône LAMP (Apache, MariaDB, PHP)"> icône Dashboard Icons (`dash:apache`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/apache.png — catalogue : https://dashboardicons.com

Apache, MariaDB et PHP configurés ensemble : vhost du micro-assistant, PHP-FPM, MariaDB activée, pare-feu et page de test.

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `sys-lamp`
- **Liens** : Site ou code source : <https://httpd.apache.org> ; Site ou code source : <https://mariadb.org> ; Site ou code source : <https://www.php.net>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `httpd`, `mod_ssl`, `mariadb-server`, `mariadb`, `php`, `php-cli`, `php-fpm`, `php-mysqlnd`, `php-gd`, `php-mbstring`, `php-xml`, `php-zip`, `php-intl`
   - URL appelées par le script : <http://ps5.local/>
   - Services activés : `php-fpm`, `mariadb`, `httpd`

<details>
<summary>Script complet</summary>

```bash
set -e
dnf install -y httpd mod_ssl mariadb-server mariadb php php-cli php-fpm php-mysqlnd php-gd php-mbstring php-xml php-zip php-intl
install -d -m 0755 "/var/www/ps5-site"
cat > "/var/www/ps5-site/index.html" <<'EOF'
<!doctype html>
<html lang="fr">
<head><meta charset="utf-8"><title>Serveur web prêt</title></head>
<body><h1>Serveur web prêt</h1><p>ps5.local — LAMP (Apache, MariaDB, PHP)</p></body>
</html>
EOF
cat > "/var/www/ps5-site/info.php" <<'EOF'
<?php phpinfo();
EOF
cat > /etc/httpd/conf.d/ps5-site.conf <<'EOF'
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

EOF
systemctl enable --now php-fpm mariadb
httpd -t
systemctl enable --now httpd
systemctl restart php-fpm httpd
chcon -R -t httpd_sys_content_t "/var/www/ps5-site" 2>/dev/null || true
setsebool -P httpd_can_network_connect 1 2>/dev/null || true
if systemctl is-active --quiet firewalld; then
    firewall-cmd --permanent --add-service=http --add-service=https >/dev/null
    firewall-cmd --reload >/dev/null
fi
echo "LAMP configuré : http://ps5.local/ (racine /var/www/ps5-site)"
```

</details>

#### 8.4. MariaDB (`sys-mariadb`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/mariadb.png" width="32" height="32" alt="Icône MariaDB"> icône Dashboard Icons (`dash:mariadb`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/mariadb.png — catalogue : https://dashboardicons.com

Serveur de bases de données MariaDB, activé au démarrage.

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `sys-mariadb`
- **Liens** : Site ou code source : <https://mariadb.org> ; Site ou code source : <https://mariadb.org/download/>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `mariadb-server`, `mariadb`
   - Services activés : `mariadb`

<details>
<summary>Script complet</summary>

```bash
set -e
dnf install -y mariadb-server mariadb
systemctl enable --now mariadb
```

</details>

#### 8.5. MySQL (`sys-mysql`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/mysql.png" width="32" height="32" alt="Icône MySQL"> icône Dashboard Icons (`dash:mysql`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/mysql.png — catalogue : https://dashboardicons.com

Serveur de bases de données MySQL (paquet community-mysql-server), activé au démarrage.

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `sys-mysql`
- **Liens** : Site ou code source : <https://dev.mysql.com/downloads/mysql/>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `community-mysql-server`, `community-mysql`
   - Services activés : `mysqld`

<details>
<summary>Script complet</summary>

```bash
set -e
dnf install -y community-mysql-server community-mysql
systemctl enable --now mysqld
```

</details>

#### 8.6. PHP et extensions (`sys-php`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/php.png" width="32" height="32" alt="Icône PHP et extensions"> icône Dashboard Icons (`dash:php`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/php.png — catalogue : https://dashboardicons.com

PHP 8, PHP-FPM et extensions MySQL, GD, mbstring, XML, ZIP et intl.

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `sys-php`
- **Liens** : Site ou code source : <https://www.php.net> ; Site ou code source : <https://www.php.net/manual/fr/install.fpm.php>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `php`, `php-cli`, `php-fpm`, `php-mysqlnd`, `php-gd`, `php-mbstring`, `php-xml`, `php-zip`, `php-intl`
   - Services activés : `php-fpm`

<details>
<summary>Script complet</summary>

```bash
set -e
dnf install -y php php-cli php-fpm php-mysqlnd php-gd php-mbstring php-xml php-zip php-intl
systemctl enable --now php-fpm
```

</details>

#### 8.7. phpMyAdmin (`sys-phpmyadmin`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/phpmyadmin.png" width="32" height="32" alt="Icône phpMyAdmin"> icône Dashboard Icons (`dash:phpmyadmin`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/phpmyadmin.png — catalogue : https://dashboardicons.com

Administration web de vos bases de données MariaDB et MySQL, servie par Apache ou Nginx.

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `sys-phpmyadmin`
- **Liens** : Site ou code source : <https://www.phpmyadmin.net> ; Site ou code source : <https://docs.phpmyadmin.net>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `phpmyadmin`, `php-mysqlnd`, `php-mbstring`, `php-json`

<details>
<summary>Script complet</summary>

```bash
set -e
dnf install -y phpmyadmin php-mysqlnd php-mbstring php-json
if systemctl is-active --quiet httpd; then systemctl restart httpd; fi
if systemctl is-active --quiet nginx; then systemctl restart nginx; fi
```

</details>

#### 8.8. Nginx Proxy Manager (reverse proxy) (`sys-npm`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/nginx-proxy-manager.png" width="32" height="32" alt="Icône Nginx Proxy Manager (reverse proxy)"> icône Dashboard Icons (`dash:nginx-proxy-manager`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/nginx-proxy-manager.png — catalogue : https://dashboardicons.com

Nginx Proxy Manager : reverse proxy, certificats SSL et redirections par interface web (port 81, Docker requis).

- **Format / type d'installation** : Script + image Docker
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Docker requis
- **Identifiant interne** : `sys-npm`
- **Liens** : Site ou code source : <https://nginxproxymanager.com> ; Site ou code source : <https://hub.docker.com/r/jc21/nginx-proxy-manager>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Services activés : `docker`
   - Conteneur Docker : image `jc21/nginx-proxy-manager:latest`, ports `80:80, 81:81, 443:443`, volumes `/opt/nginx-proxy-manager/data:/data, /opt/nginx-proxy-manager/letsencrypt:/etc/letsencrypt`

<details>
<summary>Script complet</summary>

```bash
set -e
systemctl enable --now docker 2>/dev/null || true
install -d /opt/nginx-proxy-manager/data /opt/nginx-proxy-manager/letsencrypt
docker run -d --name nginx-proxy-manager --restart=always \
    -p 80:80 -p 81:81 -p 443:443 \
    -v /opt/nginx-proxy-manager/data:/data \
    -v /opt/nginx-proxy-manager/letsencrypt:/etc/letsencrypt \
    jc21/nginx-proxy-manager:latest >/dev/null
```

</details>

#### 8.9. Caddy (`sys-caddy`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/caddy.png" width="32" height="32" alt="Icône Caddy"> icône Dashboard Icons (`dash:caddy`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/caddy.png — catalogue : https://dashboardicons.com

Serveur web Caddy avec HTTPS automatique, activé au démarrage.

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `sys-caddy`
- **Liens** : Site ou code source : <https://caddyserver.com> ; Site ou code source : <https://caddyserver.com/docs/>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `caddy`, `systemctl`, `enable`, `caddy`
   - Services activés : `caddy`

<details>
<summary>Script complet</summary>

```bash
dnf install -y caddy && systemctl enable --now caddy
```

</details>

#### 8.10. Cockpit (`sys-cockpit`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/cockpit.png" width="32" height="32" alt="Icône Cockpit"> icône Dashboard Icons (`dash:cockpit`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/cockpit.png — catalogue : https://dashboardicons.com

Console d'administration web pour le système, les services, les conteneurs Podman et les disques (port 9090).

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `sys-cockpit`
- **Liens** : Site ou code source : <https://cockpit-project.org>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `cockpit`, `cockpit-podman`, `cockpit-storaged`, `cockpit-networkmanager`
   - Services activés : `cockpit.socket`, `podman.socket`

<details>
<summary>Script complet</summary>

```bash
set -e
dnf install -y cockpit cockpit-podman cockpit-storaged cockpit-networkmanager
systemctl enable --now cockpit.socket
systemctl enable --now podman.socket 2>/dev/null || true
if systemctl is-active --quiet firewalld; then
    firewall-cmd --permanent --add-service=cockpit >/dev/null
    firewall-cmd --reload >/dev/null
fi
```

</details>

#### 8.11. Webmin (`sys-webmin`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/webmin.png" width="32" height="32" alt="Icône Webmin"> icône Dashboard Icons (`dash:webmin`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/webmin.png — catalogue : https://dashboardicons.com

Interface web d'administration (Webmin, port 10000) : utilisateurs, services, serveur web et bases de données.

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `sys-webmin`
- **Liens** : Site ou code source : <https://www.webmin.com> ; Site ou code source : <https://download.webmin.com>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Dépôt RPM : `/etc/yum.repos.d/webmin.repo`
   - Paquets RPM (dnf) : `webmin`
   - URL appelées par le script : <https://download.webmin.com/download/yum>, <https://download.webmin.com/download/yum/RPM-GPG-KEY-webmin>
   - Services activés : `webmin`

<details>
<summary>Script complet</summary>

```bash
set -e
cat > /etc/yum.repos.d/webmin.repo <<'EOF'
[Webmin]
name=Webmin Distribution Neutral
baseurl=https://download.webmin.com/download/yum
enabled=1
gpgcheck=1
gpgkey=https://download.webmin.com/download/yum/RPM-GPG-KEY-webmin
EOF
dnf install -y webmin
systemctl enable --now webmin
if systemctl is-active --quiet firewalld; then
    firewall-cmd --permanent --add-port=10000/tcp >/dev/null
    firewall-cmd --reload >/dev/null
fi
```

</details>

#### 8.12. Forgejo (`sys-forgejo`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/forgejo.png" width="32" height="32" alt="Icône Forgejo"> icône Dashboard Icons (`dash:forgejo`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/forgejo.png — catalogue : https://dashboardicons.com

Forge Git auto-hébergée : dépôts, tickets et pipelines. Service systemd sur le port 3000.

- **Format / type d'installation** : Script (téléchargement et installation)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `sys-forgejo`
- **Liens** : Site ou code source : <https://forgejo.org> ; Site ou code source : <https://codeberg.org/forgejo/forgejo>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - URL appelées par le script : <https://codeberg.org/api/v1/repos/forgejo/forgejo/releases/latest>, <http://localhost:3000/>
   - Services activés : `forgejo.service`

<details>
<summary>Script complet</summary>

```bash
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
```

</details>

---

### 9. Langages et outils (`syscomponents`, ordre 35)

Outils de compilation, Python, Node.js, Java, Go, Rust et Ruby, installés après les conteneurs et le serveur web.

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

### Liste détaillée des éléments de la page

#### 9.1. Outils de compilation (`sys-buildtools`)

icône système GNOME `applications-engineering-symbolic`

GCC, G++, make, cmake et Git pour compiler des logiciels.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : oui, coché par défaut
- **Identifiant interne** : `sys-buildtools`
- **Liens** : Site ou code source : <https://gcc.gnu.org> ; Site ou code source : <https://cmake.org> ; Site ou code source : <https://git-scm.com>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable gcc gcc-c++ make cmake git` (droits administrateur)

#### 9.2. Python 3 et pip (`sys-python`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/python.png" width="32" height="32" alt="Icône Python 3 et pip"> icône Dashboard Icons (`dash:python`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/python.png — catalogue : https://dashboardicons.com

Python 3, pip et virtualenv pour les scripts et les applications Python.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : oui, coché par défaut
- **Identifiant interne** : `sys-python`
- **Liens** : Site ou code source : <https://www.python.org> ; Site ou code source : <https://pip.pypa.io>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable python3 python3-pip python3-virtualenv` (droits administrateur)

#### 9.3. Node.js et npm (`sys-node`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/nodejs.png" width="32" height="32" alt="Icône Node.js et npm"> icône Dashboard Icons (`dash:nodejs`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/nodejs.png — catalogue : https://dashboardicons.com

Node.js et npm, nécessaires à de nombreux outils et applications web.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : oui, coché par défaut
- **Identifiant interne** : `sys-node`
- **Liens** : Site ou code source : <https://nodejs.org>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable nodejs npm` (droits administrateur)

#### 9.4. pnpm (`sys-pnpm`)

<img src="app/icons/pnpm.svg" width="32" height="32" alt="Icône pnpm"> icône locale `file:pnpm` ([app/icons/pnpm.svg](app/icons/pnpm.svg))

pnpm, gestionnaire de paquets rapide et économe en espace pour Node.js.

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `sys-pnpm`
- **Liens** : Site ou code source : <https://pnpm.io>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `nodejs`, `npm`

<details>
<summary>Script complet</summary>

```bash
set -e
dnf install -y nodejs npm
npm install -g pnpm
```

</details>

#### 9.5. Bun (`sys-bun`)

<img src="app/icons/bun.png" width="32" height="32" alt="Icône Bun"> icône locale `file:bun` ([app/icons/bun.png](app/icons/bun.png))

Bun, runtime JavaScript et gestionnaire de paquets rapide.

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `sys-bun`
- **Liens** : Site ou code source : <https://bun.sh>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `nodejs`, `npm`

<details>
<summary>Script complet</summary>

```bash
set -e
dnf install -y nodejs npm
npm install -g bun
```

</details>

#### 9.6. OpenJDK 21 (`sys-java`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/java.png" width="32" height="32" alt="Icône OpenJDK 21"> icône Dashboard Icons (`dash:java`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/java.png — catalogue : https://dashboardicons.com

OpenJDK 21, environnement d'exécution et de développement Java.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `sys-java`
- **Liens** : Site ou code source : <https://openjdk.org> ; Site ou code source : <https://adoptium.net>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable java-21-openjdk` (droits administrateur)

#### 9.7. Go (`sys-go`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/go.png" width="32" height="32" alt="Icône Go"> icône Dashboard Icons (`dash:go`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/go.png — catalogue : https://dashboardicons.com

Langage Go et ses outils de compilation.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `sys-go`
- **Liens** : Site ou code source : <https://go.dev>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable golang` (droits administrateur)

#### 9.8. Rust et Cargo (`sys-rust`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/rust.png" width="32" height="32" alt="Icône Rust et Cargo"> icône Dashboard Icons (`dash:rust`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/rust.png — catalogue : https://dashboardicons.com

Compilateur Rust, Cargo et bibliothèque standard.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `sys-rust`
- **Liens** : Site ou code source : <https://www.rust-lang.org> ; Site ou code source : <https://doc.rust-lang.org/cargo/>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable rust cargo` (droits administrateur)

#### 9.9. Ruby (`sys-ruby`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/ruby.png" width="32" height="32" alt="Icône Ruby"> icône Dashboard Icons (`dash:ruby`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/ruby.png — catalogue : https://dashboardicons.com

Ruby et ruby-devel pour les scripts et les gems.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `sys-ruby`
- **Liens** : Site ou code source : <https://www.ruby-lang.org>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable ruby ruby-devel` (droits administrateur)

---

### 10. Boutique d'applications Bazaar (`bazaar`, ordre 40)

Bazaar est une boutique moderne pour découvrir et installer des applications Flatpak depuis Flathub.

#### 10.1. Bazaar (`bazaar`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.kolunmi.Bazaar.png" width="32" height="32" alt="Icône Bazaar"> icône Flathub (`flathub:io.github.kolunmi.Bazaar`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.kolunmi.Bazaar.png

Boutique d'applications moderne pour installer des logiciels Flatpak depuis Flathub.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `bazaar`
- **Liens** : Flathub : <https://flathub.org/apps/io.github.kolunmi.Bazaar>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.github.kolunmi.Bazaar` (droits administrateur)

---

### 11. Navigateurs web (`browsers`, ordre 50)

Choisissez un ou plusieurs navigateurs. Les versions Flatpak incluent les codecs audio et vidéo.

#### 11.1. Opera (`browser-opera`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.opera.Opera.png" width="32" height="32" alt="Icône Opera"> icône Flathub (`flathub:com.opera.Opera`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.opera.Opera.png

Navigateur Opera avec blocage des publicités et VPN intégré.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `browser-opera`
- **Liens** : Flathub : <https://flathub.org/apps/com.opera.Opera>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.opera.Opera` (droits administrateur)

#### 11.2. Opera GX (`browser-operagx`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.opera.opera-gx.png" width="32" height="32" alt="Icône Opera GX"> icône Flathub (`flathub:com.opera.opera-gx`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.opera.opera-gx.png

Le navigateur Opera GX pensé pour les joueurs, avec limiteurs de réseau et de mémoire.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `browser-operagx`
- **Liens** : Flathub : <https://flathub.org/apps/com.opera.opera-gx>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.opera.opera-gx` (droits administrateur)

#### 11.3. Firefox (`browser-firefox`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.mozilla.firefox.png" width="32" height="32" alt="Icône Firefox"> icône Flathub (`flathub:org.mozilla.firefox`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.mozilla.firefox.png

Le navigateur libre de Mozilla, avec protection renforcée contre le pistage.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `browser-firefox`
- **Liens** : Flathub : <https://flathub.org/apps/org.mozilla.firefox>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.mozilla.firefox` (droits administrateur)

#### 11.4. LibreWolf (`browser-librewolf`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.gitlab.librewolf-community.png" width="32" height="32" alt="Icône LibreWolf"> icône Flathub (`flathub:io.gitlab.librewolf-community`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.gitlab.librewolf-community.png

Navigateur libre basé sur Firefox, axé sur la confidentialité (sans télémétrie).

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `browser-librewolf`
- **Liens** : Flathub : <https://flathub.org/apps/io.gitlab.librewolf-community>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.gitlab.librewolf-community` (droits administrateur)

#### 11.5. Brave (`browser-brave`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.brave.Browser.png" width="32" height="32" alt="Icône Brave"> icône Flathub (`flathub:com.brave.Browser`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.brave.Browser.png

Navigateur rapide axé sur la vie privée et le blocage des publicités.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `browser-brave`
- **Liens** : Flathub : <https://flathub.org/apps/com.brave.Browser>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.brave.Browser` (droits administrateur)

#### 11.6. Google Chrome (`browser-chrome`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.google.Chrome.png" width="32" height="32" alt="Icône Google Chrome"> icône Flathub (`flathub:com.google.Chrome`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.google.Chrome.png

Navigateur Google Chrome avec la synchronisation des comptes Google.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `browser-chrome`
- **Liens** : Flathub : <https://flathub.org/apps/com.google.Chrome>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.google.Chrome` (droits administrateur)

#### 11.7. Chromium (`browser-chromium`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.chromium.Chromium.png" width="32" height="32" alt="Icône Chromium"> icône Flathub (`flathub:org.chromium.Chromium`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.chromium.Chromium.png

Navigateur Chromium libre et open source, sans services Google.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `browser-chromium`
- **Liens** : Flathub : <https://flathub.org/apps/org.chromium.Chromium>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.chromium.Chromium` (droits administrateur)

#### 11.8. Vivaldi (`browser-vivaldi`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.vivaldi.Vivaldi.png" width="32" height="32" alt="Icône Vivaldi"> icône Flathub (`flathub:com.vivaldi.Vivaldi`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.vivaldi.Vivaldi.png

Navigateur Vivaldi très personnalisable, avec onglets empilés et panneaux latéraux.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `browser-vivaldi`
- **Liens** : Flathub : <https://flathub.org/apps/com.vivaldi.Vivaldi>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.vivaldi.Vivaldi` (droits administrateur)

---

### 12. Email (`email`, ordre 55)

Clients de messagerie pour lire et envoyer vos courriels.

#### 12.1. Thunderbird (`mail-thunderbird`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.mozilla.Thunderbird.png" width="32" height="32" alt="Icône Thunderbird"> icône Flathub (`flathub:org.mozilla.Thunderbird`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.mozilla.Thunderbird.png

Client de messagerie libre de Mozilla : comptes, calendrier, tâches et chiffrement.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `mail-thunderbird`
- **Liens** : Flathub : <https://flathub.org/apps/org.mozilla.Thunderbird>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.mozilla.Thunderbird` (droits administrateur)

#### 12.2. Betterbird (`mail-betterbird`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/eu.betterbird.Betterbird.png" width="32" height="32" alt="Icône Betterbird"> icône Flathub (`flathub:eu.betterbird.Betterbird`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/eu.betterbird.Betterbird.png

Version optimisée de Thunderbird avec des corrections et des fonctions en plus.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Optionnel
- **Identifiant interne** : `mail-betterbird`
- **Liens** : Flathub : <https://flathub.org/apps/eu.betterbird.Betterbird>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub eu.betterbird.Betterbird` (droits administrateur)

#### 12.3. Evolution (`mail-evolution`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.Evolution.png" width="32" height="32" alt="Icône Evolution"> icône Flathub (`flathub:org.gnome.Evolution`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.Evolution.png

Client de messagerie et d'organisation GNOME : courriel, calendrier et contacts.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `mail-evolution`
- **Liens** : Flathub : <https://flathub.org/apps/org.gnome.Evolution>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.gnome.Evolution` (droits administrateur)

#### 12.4. Geary (`mail-geary`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.Geary.png" width="32" height="32" alt="Icône Geary"> icône Flathub (`flathub:org.gnome.Geary`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.Geary.png

Client de messagerie léger et moderne pour GNOME.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `mail-geary`
- **Liens** : Flathub : <https://flathub.org/apps/org.gnome.Geary>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.gnome.Geary` (droits administrateur)

#### 12.5. Stamp (`mail-stamp`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.tabos.stamp.png" width="32" height="32" alt="Icône Stamp"> icône Flathub (`flathub:org.tabos.stamp`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.tabos.stamp.png

Client de messagerie moderne pour GNOME (courrier, contacts et calendrier), basé sur Evolution Data Server.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `mail-stamp`
- **Liens** : Flathub : <https://flathub.org/apps/org.tabos.stamp> ; Site ou code source : <https://www.tabos.org/projects/stamp/> ; Site ou code source : <https://gitlab.gnome.org/jbrummer/stamp>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.tabos.stamp` (droits administrateur)

#### 12.6. Mailspring (`mail-mailspring`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.getmailspring.Mailspring.png" width="32" height="32" alt="Icône Mailspring"> icône Flathub (`flathub:com.getmailspring.Mailspring`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.getmailspring.Mailspring.png

Client de messagerie moderne avec comptes unifiés et suivi des lectures.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `mail-mailspring`
- **Liens** : Flathub : <https://flathub.org/apps/com.getmailspring.Mailspring>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.getmailspring.Mailspring` (droits administrateur)

#### 12.7. Proton Mail (`mail-protonmail`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/me.proton.Mail.png" width="32" height="32" alt="Icône Proton Mail"> icône Flathub (`flathub:me.proton.Mail`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/me.proton.Mail.png

Client de messagerie Proton Mail chiffré de bout en bout (compte Proton requis).

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `mail-protonmail`
- **Liens** : Flathub : <https://flathub.org/apps/me.proton.Mail>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub me.proton.Mail` (droits administrateur)

#### 12.8. Proton Mail Bridge (`mail-protonbridge`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/ch.protonmail.protonmail-bridge.png" width="32" height="32" alt="Icône Proton Mail Bridge"> icône Flathub (`flathub:ch.protonmail.protonmail-bridge`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/ch.protonmail.protonmail-bridge.png

Passerelle Proton Mail Bridge : utilisez Proton Mail dans Thunderbird ou tout client IMAP/SMTP.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `mail-protonbridge`
- **Liens** : Flathub : <https://flathub.org/apps/ch.protonmail.protonmail-bridge>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub ch.protonmail.protonmail-bridge` (droits administrateur)

---

### 13. Messagerie (`messaging`, ordre 56)

Chat, appels et visioconférence.

#### 13.1. Signal (`msg-signal`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.signal.Signal.png" width="32" height="32" alt="Icône Signal"> icône Flathub (`flathub:org.signal.Signal`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.signal.Signal.png

Messagerie chiffrée de bout en bout, avec appels et groupes.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `msg-signal`
- **Liens** : Flathub : <https://flathub.org/apps/org.signal.Signal>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.signal.Signal` (droits administrateur)

#### 13.2. Telegram (`msg-telegram`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.telegram.desktop.png" width="32" height="32" alt="Icône Telegram"> icône Flathub (`flathub:org.telegram.desktop`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.telegram.desktop.png

Messagerie rapide dans le nuage, avec canaux et fichiers volumineux.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `msg-telegram`
- **Liens** : Flathub : <https://flathub.org/apps/org.telegram.desktop>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.telegram.desktop` (droits administrateur)

#### 13.3. Element (`msg-element`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/im.riot.Riot.png" width="32" height="32" alt="Icône Element"> icône Flathub (`flathub:im.riot.Riot`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/im.riot.Riot.png

Client Matrix pour discuter, passer des appels et rejoindre des salons.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `msg-element`
- **Liens** : Flathub : <https://flathub.org/apps/im.riot.Riot>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub im.riot.Riot` (droits administrateur)

#### 13.4. Discord (`msg-discord`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.discordapp.Discord.png" width="32" height="32" alt="Icône Discord"> icône Flathub (`flathub:com.discordapp.Discord`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.discordapp.Discord.png

Salons vocaux et textuels pour les communautés et les joueurs.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `msg-discord`
- **Liens** : Flathub : <https://flathub.org/apps/com.discordapp.Discord>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.discordapp.Discord` (droits administrateur)

#### 13.5. Fractal (`msg-fractal`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.Fractal.png" width="32" height="32" alt="Icône Fractal"> icône Flathub (`flathub:org.gnome.Fractal`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.Fractal.png

Client Matrix moderne et natif pour GNOME.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `msg-fractal`
- **Liens** : Flathub : <https://flathub.org/apps/org.gnome.Fractal>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.gnome.Fractal` (droits administrateur)

#### 13.6. Dino (`msg-dino`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/im.dino.Dino.png" width="32" height="32" alt="Icône Dino"> icône Flathub (`flathub:im.dino.Dino`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/im.dino.Dino.png

Client de messagerie XMPP simple et léger pour GNOME.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `msg-dino`
- **Liens** : Flathub : <https://flathub.org/apps/im.dino.Dino>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub im.dino.Dino` (droits administrateur)

#### 13.7. Halloy (`msg-halloy`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.squidowl.halloy.png" width="32" height="32" alt="Icône Halloy"> icône Flathub (`flathub:org.squidowl.halloy`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.squidowl.halloy.png

Client IRC moderne écrit en Rust, léger et personnalisable.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `msg-halloy`
- **Liens** : Flathub : <https://flathub.org/apps/org.squidowl.halloy>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.squidowl.halloy` (droits administrateur)

#### 13.8. Keet (`msg-keet`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.keet.Keet.png" width="32" height="32" alt="Icône Keet"> icône Flathub (`flathub:io.keet.Keet`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.keet.Keet.png

Messagerie pair à pair chiffrée : chat, appels et partage de fichiers, sans serveur central.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `msg-keet`
- **Liens** : Flathub : <https://flathub.org/apps/io.keet.Keet>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.keet.Keet` (droits administrateur)

#### 13.9. Zoom (`msg-zoom`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/us.zoom.Zoom.png" width="32" height="32" alt="Icône Zoom"> icône Flathub (`flathub:us.zoom.Zoom`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/us.zoom.Zoom.png

Visioconférences Zoom.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `msg-zoom`
- **Liens** : Flathub : <https://flathub.org/apps/us.zoom.Zoom>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub us.zoom.Zoom` (droits administrateur)

#### 13.10. Slack (`msg-slack`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.slack.Slack.png" width="32" height="32" alt="Icône Slack"> icône Flathub (`flathub:com.slack.Slack`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.slack.Slack.png

Messagerie d'équipe Slack.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `msg-slack`
- **Liens** : Flathub : <https://flathub.org/apps/com.slack.Slack>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.slack.Slack` (droits administrateur)

#### 13.11. Proton Meet (`msg-protonmeet`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/me.proton.Meet.png" width="32" height="32" alt="Icône Proton Meet"> icône Flathub (`flathub:me.proton.Meet`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/me.proton.Meet.png

Visioconférences chiffrées Proton Meet (compte Proton requis).

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `msg-protonmeet`
- **Liens** : Flathub : <https://flathub.org/apps/me.proton.Meet>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub me.proton.Meet` (droits administrateur)

---

### 14. Mots de passe (`passwords`, ordre 57)

Gestionnaires pour stocker vos mots de passe en sécurité.

#### 14.1. KeePassXC (`pw-keepassxc`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.keepassxc.KeePassXC.png" width="32" height="32" alt="Icône KeePassXC"> icône Flathub (`flathub:org.keepassxc.KeePassXC`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.keepassxc.KeePassXC.png

Coffre-fort de mots de passe hors ligne (fichier .kdbx), avec extensions, TOTP et intégration navigateur.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `pw-keepassxc`
- **Liens** : Flathub : <https://flathub.org/apps/org.keepassxc.KeePassXC>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.keepassxc.KeePassXC` (droits administrateur)

#### 14.2. Bitwarden (`pw-bitwarden`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.bitwarden.desktop.png" width="32" height="32" alt="Icône Bitwarden"> icône Flathub (`flathub:com.bitwarden.desktop`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.bitwarden.desktop.png

Gestionnaire de mots de passe multiplateforme avec synchronisation optionnelle.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `pw-bitwarden`
- **Liens** : Flathub : <https://flathub.org/apps/com.bitwarden.desktop>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.bitwarden.desktop` (droits administrateur)

#### 14.3. Proton Pass (`pw-protonpass`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/me.proton.Pass.png" width="32" height="32" alt="Icône Proton Pass"> icône Flathub (`flathub:me.proton.Pass`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/me.proton.Pass.png

Gestionnaire de mots de passe chiffré de Proton.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `pw-protonpass`
- **Liens** : Flathub : <https://flathub.org/apps/me.proton.Pass>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub me.proton.Pass` (droits administrateur)

#### 14.4. Secrets (`pw-secrets`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.World.Secrets.png" width="32" height="32" alt="Icône Secrets"> icône Flathub (`flathub:org.gnome.World.Secrets`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.World.Secrets.png

Gestionnaire de mots de passe GNOME basé sur les fichiers KeePassXC.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `pw-secrets`
- **Liens** : Flathub : <https://flathub.org/apps/org.gnome.World.Secrets>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.gnome.World.Secrets` (droits administrateur)

#### 14.5. 1Password (`pw-onepassword`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.onepassword.OnePassword.png" width="32" height="32" alt="Icône 1Password"> icône Flathub (`flathub:com.onepassword.OnePassword`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.onepassword.OnePassword.png

Gestionnaire de mots de passe 1Password (compte requis).

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `pw-onepassword`
- **Liens** : Flathub : <https://flathub.org/apps/com.onepassword.OnePassword>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.onepassword.OnePassword` (droits administrateur)

#### 14.6. Authenticator (`pw-authenticator`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.belmoussaoui.Authenticator.png" width="32" height="32" alt="Icône Authenticator"> icône Flathub (`flathub:com.belmoussaoui.Authenticator`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.belmoussaoui.Authenticator.png

Générateur de codes à deux facteurs (TOTP) pour GNOME.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `pw-authenticator`
- **Liens** : Flathub : <https://flathub.org/apps/com.belmoussaoui.Authenticator>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.belmoussaoui.Authenticator` (droits administrateur)

#### 14.7. Keyguard (`pw-keyguard`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.artemchep.keyguard.png" width="32" height="32" alt="Icône Keyguard"> icône Flathub (`flathub:com.artemchep.keyguard`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.artemchep.keyguard.png

Gestionnaire de mots de passe sécurisé, avec application pour ordinateur et mobile.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `pw-keyguard`
- **Liens** : Flathub : <https://flathub.org/apps/com.artemchep.keyguard>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.artemchep.keyguard` (droits administrateur)

#### 14.8. Proton Authenticator (`pw-protonauthenticator`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/me.proton.Authenticator.png" width="32" height="32" alt="Icône Proton Authenticator"> icône Flathub (`flathub:me.proton.Authenticator`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/me.proton.Authenticator.png

Générateur de codes à deux facteurs (TOTP) de Proton, chiffré et synchronisé.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `pw-protonauthenticator`
- **Liens** : Flathub : <https://flathub.org/apps/me.proton.Authenticator>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub me.proton.Authenticator` (droits administrateur)

---

### 15. Réseau et VPN (`network`, ordre 58)

VPN, accès distant, SSH, transfert de fichiers et outils réseau.

#### 15.1. Proton VPN (`net-protonvpn`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/proton-vpn.png" width="32" height="32" alt="Icône Proton VPN"> icône Dashboard Icons (`dash:proton-vpn`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/proton-vpn.png — catalogue : https://dashboardicons.com

VPN Proton avec interface GNOME, installé depuis le dépôt officiel Proton.

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `net-protonvpn`

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `"`, `%fedora)-stable/protonvpn-stable-release/protonvpn-stable-release-1.0.3-1.noarch.rpm"`
   - Paquets RPM (dnf) : `proton-vpn-gnome-desktop`

<details>
<summary>Script complet</summary>

```bash
set -e
dnf install -y "https://repo.protonvpn.com/fedora-$(rpm -E %fedora)-stable/protonvpn-stable-release/protonvpn-stable-release-1.0.3-1.noarch.rpm"
dnf install -y proton-vpn-gnome-desktop
```

</details>

#### 15.2. Proton VPN (Flatpak) (`net-protonvpn-flatpak`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.protonvpn.www.png" width="32" height="32" alt="Icône Proton VPN (Flatpak)"> icône Flathub (`flathub:com.protonvpn.www`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.protonvpn.www.png

Proton VPN en Flatpak depuis Flathub : alternative à la version RPM.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `net-protonvpn-flatpak`
- **Liens** : Flathub : <https://flathub.org/apps/com.protonvpn.www>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.protonvpn.www` (droits administrateur)

#### 15.3. Mullvad VPN (`net-mullvad`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/mullvad-vpn.png" width="32" height="32" alt="Icône Mullvad VPN"> icône Dashboard Icons (`dash:mullvad-vpn`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/mullvad-vpn.png — catalogue : https://dashboardicons.com

VPN Mullvad, installé depuis le dépôt RPM officiel.

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `net-mullvad`

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `mullvad-vpn`
   - URL appelées par le script : <https://repository.mullvad.net/rpm/mullvad.repo>

<details>
<summary>Script complet</summary>

```bash
set -e
curl -fsSL https://repository.mullvad.net/rpm/mullvad.repo -o /etc/yum.repos.d/mullvad.repo
dnf install -y mullvad-vpn
```

</details>

#### 15.4. WireGuard (`net-wireguard`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/wireguard.png" width="32" height="32" alt="Icône WireGuard"> icône Dashboard Icons (`dash:wireguard`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/wireguard.png — catalogue : https://dashboardicons.com

Outils WireGuard (wg, wg-quick) pour configurer vos propres VPN.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `net-wireguard`

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable wireguard-tools` (droits administrateur)

#### 15.5. Tailscale (`net-tailscale`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/tailscale.png" width="32" height="32" alt="Icône Tailscale"> icône Dashboard Icons (`dash:tailscale`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/tailscale.png — catalogue : https://dashboardicons.com

VPN maillé Tailscale pour accéder à vos appareils facilement.

- **Format / type d'installation** : Script (téléchargement et installation)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `net-tailscale`

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - URL appelées par le script : <https://tailscale.com/install.sh>

<details>
<summary>Script complet</summary>

```bash
curl -fsSL https://tailscale.com/install.sh | sh
```

</details>

#### 15.6. ZeroTier (`net-zerotier`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/zerotier.png" width="32" height="32" alt="Icône ZeroTier"> icône Dashboard Icons (`dash:zerotier`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/zerotier.png — catalogue : https://dashboardicons.com

Réseau virtuel ZeroTier pour relier vos machines.

- **Format / type d'installation** : Script (téléchargement et installation)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `net-zerotier`

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - URL appelées par le script : <https://install.zerotier.com>

<details>
<summary>Script complet</summary>

```bash
curl -fsSL https://install.zerotier.com | bash
```

</details>

#### 15.7. Remmina (`net-remmina`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.remmina.Remmina.png" width="32" height="32" alt="Icône Remmina"> icône Flathub (`flathub:org.remmina.Remmina`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.remmina.Remmina.png

Client de bureau à distance (RDP, VNC, SSH) pour dépanner ou piloter un autre PC.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `net-remmina`
- **Liens** : Flathub : <https://flathub.org/apps/org.remmina.Remmina>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.remmina.Remmina` (droits administrateur)

#### 15.8. RustDesk (`net-rustdesk`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.rustdesk.RustDesk.png" width="32" height="32" alt="Icône RustDesk"> icône Flathub (`flathub:com.rustdesk.RustDesk`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.rustdesk.RustDesk.png

Bureau à distance open source, alternative à TeamViewer.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `net-rustdesk`
- **Liens** : Flathub : <https://flathub.org/apps/com.rustdesk.RustDesk>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.rustdesk.RustDesk` (droits administrateur)

#### 15.9. FileZilla (`net-filezilla`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.filezillaproject.Filezilla.png" width="32" height="32" alt="Icône FileZilla"> icône Flathub (`flathub:org.filezillaproject.Filezilla`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.filezillaproject.Filezilla.png

Client FTP, FTPS et SFTP pour transférer des fichiers vers un serveur.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `net-filezilla`
- **Liens** : Flathub : <https://flathub.org/apps/org.filezillaproject.Filezilla>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.filezillaproject.Filezilla` (droits administrateur)

#### 15.10. Termius (`net-termius`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.termius.Termius.png" width="32" height="32" alt="Icône Termius"> icône Flathub (`flathub:com.termius.Termius`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.termius.Termius.png

Client SSH moderne avec sessions, authentification et synchronisation.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `net-termius`
- **Liens** : Flathub : <https://flathub.org/apps/com.termius.Termius>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.termius.Termius` (droits administrateur)

#### 15.11. SSH Studio (`net-sshstudio`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.BuddySirJava.SSH-Studio.png" width="32" height="32" alt="Icône SSH Studio"> icône Flathub (`flathub:io.github.BuddySirJava.SSH-Studio`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.BuddySirJava.SSH-Studio.png

Éditeur graphique pour gérer vos fichiers de configuration SSH.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `net-sshstudio`
- **Liens** : Flathub : <https://flathub.org/apps/io.github.BuddySirJava.SSH-Studio>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.github.BuddySirJava.SSH-Studio` (droits administrateur)

#### 15.12. SSH Pilot (`net-sshpilot`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.mfat.sshpilot.png" width="32" height="32" alt="Icône SSH Pilot"> icône Flathub (`flathub:io.github.mfat.sshpilot`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.mfat.sshpilot.png

Gestionnaire simple de serveurs et de connexions SSH.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `net-sshpilot`
- **Liens** : Flathub : <https://flathub.org/apps/io.github.mfat.sshpilot>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.github.mfat.sshpilot` (droits administrateur)

#### 15.13. Wireshark (`net-wireshark`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.wireshark.Wireshark.png" width="32" height="32" alt="Icône Wireshark"> icône Flathub (`flathub:org.wireshark.Wireshark`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.wireshark.Wireshark.png

Analyseur de trafic réseau pour diagnostiquer les connexions.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `net-wireshark`
- **Liens** : Flathub : <https://flathub.org/apps/org.wireshark.Wireshark>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.wireshark.Wireshark` (droits administrateur)

#### 15.14. Nmap (`net-nmap`)

<img src="app/icons/nmap.png" width="32" height="32" alt="Icône Nmap"> icône locale `file:nmap` ([app/icons/nmap.png](app/icons/nmap.png))

Scanner de ports et de réseau en ligne de commande.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `net-nmap`

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable nmap` (droits administrateur)

---

### 16. Téléchargements (`downloads`, ordre 59)

Clients BitTorrent et téléchargements directs, dont JDownloader.

#### 16.1. qBittorrent (`dl-qbittorrent`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.qbittorrent.qBittorrent.png" width="32" height="32" alt="Icône qBittorrent"> icône Flathub (`flathub:org.qbittorrent.qBittorrent`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.qbittorrent.qBittorrent.png

Client BitTorrent libre, rapide et complet (recherche, RSS, filtres).

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : oui, coché par défaut
- **Identifiant interne** : `dl-qbittorrent`
- **Liens** : Flathub : <https://flathub.org/apps/org.qbittorrent.qBittorrent>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.qbittorrent.qBittorrent` (droits administrateur)

#### 16.2. Deluge (`dl-deluge`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.deluge_torrent.deluge.png" width="32" height="32" alt="Icône Deluge"> icône Flathub (`flathub:org.deluge_torrent.deluge`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.deluge_torrent.deluge.png

Client BitTorrent léger et complet (interface GTK, plugins, mode serveur).

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `dl-deluge`
- **Liens** : Flathub : <https://flathub.org/apps/org.deluge_torrent.deluge>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.deluge_torrent.deluge` (droits administrateur)

#### 16.3. Transmission (`dl-transmission`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.transmissionbt.Transmission.png" width="32" height="32" alt="Icône Transmission"> icône Flathub (`flathub:com.transmissionbt.Transmission`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.transmissionbt.Transmission.png

Client BitTorrent léger et simple.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `dl-transmission`
- **Liens** : Flathub : <https://flathub.org/apps/com.transmissionbt.Transmission>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.transmissionbt.Transmission` (droits administrateur)

#### 16.4. Motrix (`dl-motrix`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/net.agalwood.Motrix.png" width="32" height="32" alt="Icône Motrix"> icône Flathub (`flathub:net.agalwood.Motrix`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/net.agalwood.Motrix.png

Gestionnaire de téléchargements moderne (HTTP, BitTorrent, Metalink).

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `dl-motrix`
- **Liens** : Flathub : <https://flathub.org/apps/net.agalwood.Motrix>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub net.agalwood.Motrix` (droits administrateur)

#### 16.5. Free Download Manager (`dl-fdm`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.freedownloadmanager.Manager.png" width="32" height="32" alt="Icône Free Download Manager"> icône Flathub (`flathub:org.freedownloadmanager.Manager`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.freedownloadmanager.Manager.png

Free Download Manager : téléchargements accélérés et reprise de fichiers.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `dl-fdm`
- **Liens** : Flathub : <https://flathub.org/apps/org.freedownloadmanager.Manager>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.freedownloadmanager.Manager` (droits administrateur)

#### 16.6. JDownloader (`dl-jdownloader`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.jdownloader.JDownloader.png" width="32" height="32" alt="Icône JDownloader"> icône Flathub (`flathub:org.jdownloader.JDownloader`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.jdownloader.JDownloader.png

Gestionnaire de téléchargements (hébergements, vidéos, archives) avec reprise et extraction automatique.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `dl-jdownloader`
- **Liens** : Flathub : <https://flathub.org/apps/org.jdownloader.JDownloader>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.jdownloader.JDownloader` (droits administrateur)

#### 16.7. ytDownloader (`dl-ytdn`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.aandrew_me.ytdn.png" width="32" height="32" alt="Icône ytDownloader"> icône Flathub (`flathub:io.github.aandrew_me.ytdn`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.aandrew_me.ytdn.png

Télécharge des vidéos et de l'audio depuis YouTube et des centaines d'autres sites.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `dl-ytdn`
- **Liens** : Flathub : <https://flathub.org/apps/io.github.aandrew_me.ytdn>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.github.aandrew_me.ytdn` (droits administrateur)

#### 16.8. AB Download Manager (`dl-abdownload`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.abdownloadmanager.abdownloadmanager.png" width="32" height="32" alt="Icône AB Download Manager"> icône Flathub (`flathub:com.abdownloadmanager.abdownloadmanager`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.abdownloadmanager.abdownloadmanager.png

Gestionnaire de téléchargements moderne avec téléchargements segmentés et reprise.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `dl-abdownload`
- **Liens** : Flathub : <https://flathub.org/apps/com.abdownloadmanager.abdownloadmanager>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.abdownloadmanager.abdownloadmanager` (droits administrateur)

#### 16.9. aria2 (`dl-aria2`)

icône système GNOME `folder-download-symbolic`

Outil de téléchargement en ligne de commande (HTTP, FTP, BitTorrent).

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `dl-aria2`

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable aria2` (droits administrateur)

---

### 17. Bureautique (`office`, ordre 60)

Suites bureautiques, éditeurs de texte et prise de notes pour vos documents.

#### 17.1. LibreOffice (`office-libreoffice`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.libreoffice.LibreOffice.png" width="32" height="32" alt="Icône LibreOffice"> icône Flathub (`flathub:org.libreoffice.LibreOffice`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.libreoffice.LibreOffice.png

Suite bureautique libre : Writer, Calc, Impress, Draw, Base et Math.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : oui, coché par défaut
- **Identifiant interne** : `office-libreoffice`
- **Liens** : Flathub : <https://flathub.org/apps/org.libreoffice.LibreOffice>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.libreoffice.LibreOffice` (droits administrateur)

#### 17.2. ONLYOFFICE (`office-onlyoffice`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.onlyoffice.desktopeditors.png" width="32" height="32" alt="Icône ONLYOFFICE"> icône Flathub (`flathub:org.onlyoffice.desktopeditors`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.onlyoffice.desktopeditors.png

Suite bureautique compatible avec les formats Microsoft Office.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `office-onlyoffice`
- **Liens** : Flathub : <https://flathub.org/apps/org.onlyoffice.desktopeditors>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.onlyoffice.desktopeditors` (droits administrateur)

#### 17.3. Apache OpenOffice (`office-openoffice`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/apache-openoffice.png" width="32" height="32" alt="Icône Apache OpenOffice"> icône Dashboard Icons (`dash:apache-openoffice`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/apache-openoffice.png — catalogue : https://dashboardicons.com

Suite Apache OpenOffice 4 : traitement de texte, tableur et présentations.

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `office-openoffice`
- **Liens** : Site ou code source : <https://www.openoffice.org/download/>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `"$TMP"/en-US/RPMS/*.rpm`
   - URL appelées par le script : <https://downloads.apache.org/openoffice>

<details>
<summary>Script complet</summary>

```bash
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
```

</details>

#### 17.4. Notepadqq (`office-notepadqq`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.notepadqq.Notepadqq.png" width="32" height="32" alt="Icône Notepadqq"> icône Flathub (`flathub:com.notepadqq.Notepadqq`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.notepadqq.Notepadqq.png

Éditeur de texte pour développeurs, aux nombreux langages de programmation.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `office-notepadqq`
- **Liens** : Flathub : <https://flathub.org/apps/com.notepadqq.Notepadqq>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.notepadqq.Notepadqq` (droits administrateur)

#### 17.5. Notepad Next (`office-notepadnext`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.github.dail8859.NotepadNext.png" width="32" height="32" alt="Icône Notepad Next"> icône Flathub (`flathub:com.github.dail8859.NotepadNext`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.github.dail8859.NotepadNext.png

Notepad Next : éditeur de texte à onglets, alternative libre à Notepad++.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `office-notepadnext`
- **Liens** : Flathub : <https://flathub.org/apps/com.github.dail8859.NotepadNext>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.github.dail8859.NotepadNext` (droits administrateur)

#### 17.6. Obsidian (`office-obsidian`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/md.obsidian.Obsidian.png" width="32" height="32" alt="Icône Obsidian"> icône Flathub (`flathub:md.obsidian.Obsidian`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/md.obsidian.Obsidian.png

Obsidian : prise de notes en Markdown et base de connaissances personnelle.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `office-obsidian`
- **Liens** : Flathub : <https://flathub.org/apps/md.obsidian.Obsidian>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub md.obsidian.Obsidian` (droits administrateur)

---

### 18. Organisation et notes (`organization`, ordre 61)

Notes, tâches et calendrier pour organiser votre quotidien.

#### 18.1. Joplin (`org-joplin`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/net.cozic.joplin_desktop.png" width="32" height="32" alt="Icône Joplin"> icône Flathub (`flathub:net.cozic.joplin_desktop`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/net.cozic.joplin_desktop.png

Prise de notes Markdown et tâches avec synchronisation et chiffrement.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `org-joplin`
- **Liens** : Flathub : <https://flathub.org/apps/net.cozic.joplin_desktop>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub net.cozic.joplin_desktop` (droits administrateur)

#### 18.2. Logseq (`org-logseq`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.logseq.Logseq.png" width="32" height="32" alt="Icône Logseq"> icône Flathub (`flathub:com.logseq.Logseq`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.logseq.Logseq.png

Base de connaissances avec notes liées et graphe de pages.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `org-logseq`
- **Liens** : Flathub : <https://flathub.org/apps/com.logseq.Logseq>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.logseq.Logseq` (droits administrateur)

#### 18.3. Super Productivity (`org-superproductivity`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.super_productivity.SuperProductivity.png" width="32" height="32" alt="Icône Super Productivity"> icône Flathub (`flathub:com.super_productivity.SuperProductivity`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.super_productivity.SuperProductivity.png

Gestionnaire de tâches avec suivi du temps et intégrations.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `org-superproductivity`
- **Liens** : Flathub : <https://flathub.org/apps/com.super_productivity.SuperProductivity>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.super_productivity.SuperProductivity` (droits administrateur)

#### 18.4. Notes (`org-notes`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.Notes.png" width="32" height="32" alt="Icône Notes"> icône Flathub (`flathub:org.gnome.Notes`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.Notes.png

Notes simples et rapides pour GNOME, synchronisées avec les comptes en ligne.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `org-notes`
- **Liens** : Flathub : <https://flathub.org/apps/org.gnome.Notes>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.gnome.Notes` (droits administrateur)

#### 18.5. Endeavour (`org-todo`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.Todo.png" width="32" height="32" alt="Icône Endeavour"> icône Flathub (`flathub:org.gnome.Todo`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.Todo.png

Listes de tâches GNOME (Endeavour) avec dates et rappels.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `org-todo`
- **Liens** : Flathub : <https://flathub.org/apps/org.gnome.Todo>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.gnome.Todo` (droits administrateur)

#### 18.6. Calendrier GNOME (`org-calendar`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.Calendar.png" width="32" height="32" alt="Icône Calendrier GNOME"> icône Flathub (`flathub:org.gnome.Calendar`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.Calendar.png

Calendrier GNOME pour vos événements et agendas en ligne.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `org-calendar`
- **Liens** : Flathub : <https://flathub.org/apps/org.gnome.Calendar>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.gnome.Calendar` (droits administrateur)

#### 18.7. Planify (`org-planify`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.alainm23.planify.png" width="32" height="32" alt="Icône Planify"> icône Flathub (`flathub:io.github.alainm23.planify`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.alainm23.planify.png

Gestionnaire de tâches moderne pour GNOME avec projets et étiquettes.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `org-planify`
- **Liens** : Flathub : <https://flathub.org/apps/io.github.alainm23.planify>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.github.alainm23.planify` (droits administrateur)

---

### 19. Finances (`finance`, ordre 64)

Gestion de vos comptes personnels.

#### 19.1. GnuCash (`fin-gnucash`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnucash.GnuCash.png" width="32" height="32" alt="Icône GnuCash"> icône Flathub (`flathub:org.gnucash.GnuCash`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnucash.GnuCash.png

Comptabilité personnelle et professionnelle : comptes, budgets et rapports.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `fin-gnucash`
- **Liens** : Flathub : <https://flathub.org/apps/org.gnucash.GnuCash>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.gnucash.GnuCash` (droits administrateur)

#### 19.2. KMyMoney (`fin-kmymoney`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.kde.kmymoney.png" width="32" height="32" alt="Icône KMyMoney"> icône Flathub (`flathub:org.kde.kmymoney`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.kde.kmymoney.png

Gestion de finances personnelles pour KDE.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `fin-kmymoney`
- **Liens** : Flathub : <https://flathub.org/apps/org.kde.kmymoney>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.kde.kmymoney` (droits administrateur)

---

### 20. Images (`images`, ordre 65)

Retouche photo, dessin vectoriel, gestion de photos et captures d'écran.

#### 20.1. GIMP (`img-gimp`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gimp.GIMP.png" width="32" height="32" alt="Icône GIMP"> icône Flathub (`flathub:org.gimp.GIMP`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gimp.GIMP.png

Retouche photo et création graphique avancée.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `img-gimp`
- **Liens** : Flathub : <https://flathub.org/apps/org.gimp.GIMP>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.gimp.GIMP` (droits administrateur)

#### 20.2. Krita (`img-krita`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.kde.krita.png" width="32" height="32" alt="Icône Krita"> icône Flathub (`flathub:org.kde.krita`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.kde.krita.png

Peinture numérique et illustration professionnelle.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `img-krita`
- **Liens** : Flathub : <https://flathub.org/apps/org.kde.krita>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.kde.krita` (droits administrateur)

#### 20.3. Inkscape (`img-inkscape`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.inkscape.Inkscape.png" width="32" height="32" alt="Icône Inkscape"> icône Flathub (`flathub:org.inkscape.Inkscape`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.inkscape.Inkscape.png

Dessin vectoriel avec SVG.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `img-inkscape`
- **Liens** : Flathub : <https://flathub.org/apps/org.inkscape.Inkscape>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.inkscape.Inkscape` (droits administrateur)

#### 20.4. Darktable (`img-darktable`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.darktable.Darktable.png" width="32" height="32" alt="Icône Darktable"> icône Flathub (`flathub:org.darktable.Darktable`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.darktable.Darktable.png

Développement de photos RAW avec un flux de travail complet.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `img-darktable`
- **Liens** : Flathub : <https://flathub.org/apps/org.darktable.Darktable>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.darktable.Darktable` (droits administrateur)

#### 20.5. RawTherapee (`img-rawtherapee`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.rawtherapee.RawTherapee.png" width="32" height="32" alt="Icône RawTherapee"> icône Flathub (`flathub:com.rawtherapee.RawTherapee`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.rawtherapee.RawTherapee.png

Développement RAW avancé et traitement par lots.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `img-rawtherapee`
- **Liens** : Flathub : <https://flathub.org/apps/com.rawtherapee.RawTherapee>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.rawtherapee.RawTherapee` (droits administrateur)

#### 20.6. digiKam (`img-digikam`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.kde.digikam.png" width="32" height="32" alt="Icône digiKam"> icône Flathub (`flathub:org.kde.digikam`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.kde.digikam.png

Gestion de grandes bibliothèques de photos avec albums et retouche.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `img-digikam`
- **Liens** : Flathub : <https://flathub.org/apps/org.kde.digikam>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.kde.digikam` (droits administrateur)

#### 20.7. Shotwell (`img-shotwell`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.Shotwell.png" width="32" height="32" alt="Icône Shotwell"> icône Flathub (`flathub:org.gnome.Shotwell`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.Shotwell.png

Visionneuse et gestionnaire de photos simple pour GNOME.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `img-shotwell`
- **Liens** : Flathub : <https://flathub.org/apps/org.gnome.Shotwell>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.gnome.Shotwell` (droits administrateur)

#### 20.8. Loupe (`img-loupe`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.Loupe.png" width="32" height="32" alt="Icône Loupe"> icône Flathub (`flathub:org.gnome.Loupe`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.Loupe.png

Visionneuse d'images rapide et légère pour GNOME.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `img-loupe`
- **Liens** : Flathub : <https://flathub.org/apps/org.gnome.Loupe>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.gnome.Loupe` (droits administrateur)

#### 20.9. Flameshot (`img-flameshot`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.flameshot.Flameshot.png" width="32" height="32" alt="Icône Flameshot"> icône Flathub (`flathub:org.flameshot.Flameshot`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.flameshot.Flameshot.png

Capture d'écran avec annotation, zones et envoi rapide.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `img-flameshot`
- **Liens** : Flathub : <https://flathub.org/apps/org.flameshot.Flameshot>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.flameshot.Flameshot` (droits administrateur)

#### 20.10. Gradia (`img-gradia`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/be.alexandervanhee.gradia.png" width="32" height="32" alt="Icône Gradia"> icône Flathub (`flathub:be.alexandervanhee.gradia`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/be.alexandervanhee.gradia.png

Annoter et mettre en forme vos captures d'écran avant de les partager.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `img-gradia`
- **Liens** : Flathub : <https://flathub.org/apps/be.alexandervanhee.gradia>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub be.alexandervanhee.gradia` (droits administrateur)

#### 20.11. Pinta (`img-pinta`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.github.PintaProject.Pinta.png" width="32" height="32" alt="Icône Pinta"> icône Flathub (`flathub:com.github.PintaProject.Pinta`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.github.PintaProject.Pinta.png

Éditeur d'images simple et léger : dessin, retouche et effets.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `img-pinta`
- **Liens** : Flathub : <https://flathub.org/apps/com.github.PintaProject.Pinta>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.github.PintaProject.Pinta` (droits administrateur)

#### 20.12. Upscayl (`img-upscayl`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.upscayl.Upscayl.png" width="32" height="32" alt="Icône Upscayl"> icône Flathub (`flathub:org.upscayl.Upscayl`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.upscayl.Upscayl.png

Agrandissement d'images par IA.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `img-upscayl`
- **Liens** : Flathub : <https://flathub.org/apps/org.upscayl.Upscayl>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.upscayl.Upscayl` (droits administrateur)

#### 20.13. Upscaler (`img-upscaler`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.gitlab.theevilskeleton.Upscaler.png" width="32" height="32" alt="Icône Upscaler"> icône Flathub (`flathub:io.gitlab.theevilskeleton.Upscaler`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.gitlab.theevilskeleton.Upscaler.png

Agrandissement d'images par IA.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `img-upscaler`
- **Liens** : Flathub : <https://flathub.org/apps/io.gitlab.theevilskeleton.Upscaler>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.gitlab.theevilskeleton.Upscaler` (droits administrateur)

---

### 21. Audio (`audio`, ordre 68)

Musique, lecteurs audio, effets et création sonore.

#### 21.1. Amberol (`aud-amberol`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.bassi.Amberol.png" width="32" height="32" alt="Icône Amberol"> icône Flathub (`flathub:io.bassi.Amberol`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.bassi.Amberol.png

Lecteur de musique simple et léger pour GNOME.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `aud-amberol`
- **Liens** : Flathub : <https://flathub.org/apps/io.bassi.Amberol>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.bassi.Amberol` (droits administrateur)

#### 21.2. Elisa (`aud-elisa`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.kde.elisa.png" width="32" height="32" alt="Icône Elisa"> icône Flathub (`flathub:org.kde.elisa`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.kde.elisa.png

Lecteur de musique KDE simple et organisé par albums.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `aud-elisa`
- **Liens** : Flathub : <https://flathub.org/apps/org.kde.elisa>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.kde.elisa` (droits administrateur)

#### 21.3. Audacious (`aud-audacious`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.atheme.audacious.png" width="32" height="32" alt="Icône Audacious"> icône Flathub (`flathub:org.atheme.audacious`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.atheme.audacious.png

Lecteur audio léger et personnalisable, avec listes et égaliseur.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `aud-audacious`
- **Liens** : Flathub : <https://flathub.org/apps/org.atheme.audacious>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.atheme.audacious` (droits administrateur)

#### 21.4. Strawberry (`aud-strawberry`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.strawberrymusicplayer.strawberry.png" width="32" height="32" alt="Icône Strawberry"> icône Flathub (`flathub:org.strawberrymusicplayer.strawberry`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.strawberrymusicplayer.strawberry.png

Lecteur de musique pour bibliothèques locales et streaming.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `aud-strawberry`
- **Liens** : Flathub : <https://flathub.org/apps/org.strawberrymusicplayer.strawberry>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.strawberrymusicplayer.strawberry` (droits administrateur)

#### 21.5. Lollypop (`aud-lollypop`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.Lollypop.png" width="32" height="32" alt="Icône Lollypop"> icône Flathub (`flathub:org.gnome.Lollypop`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.Lollypop.png

Lecteur de musique moderne pour GNOME avec paroles et radios.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `aud-lollypop`
- **Liens** : Flathub : <https://flathub.org/apps/org.gnome.Lollypop>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.gnome.Lollypop` (droits administrateur)

#### 21.6. Spotify (`media-spotify`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.spotify.Client.png" width="32" height="32" alt="Icône Spotify"> icône Flathub (`flathub:com.spotify.Client`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.spotify.Client.png

Écoutez de la musique en streaming avec Spotify.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `media-spotify`
- **Liens** : Flathub : <https://flathub.org/apps/com.spotify.Client>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.spotify.Client` (droits administrateur)

#### 21.7. EasyEffects (`aud-easyeffects`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.github.wwmm.easyeffects.png" width="32" height="32" alt="Icône EasyEffects"> icône Flathub (`flathub:com.github.wwmm.easyeffects`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.github.wwmm.easyeffects.png

Effets audio avancés pour PipeWire : égaliseur, réduction de bruit, compresseur.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `aud-easyeffects`
- **Liens** : Flathub : <https://flathub.org/apps/com.github.wwmm.easyeffects>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.github.wwmm.easyeffects` (droits administrateur)

#### 21.8. Audacity (`aud-audacity`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.audacityteam.Audacity.png" width="32" height="32" alt="Icône Audacity"> icône Flathub (`flathub:org.audacityteam.Audacity`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.audacityteam.Audacity.png

Édition et enregistrement audio multipistes.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `aud-audacity`
- **Liens** : Flathub : <https://flathub.org/apps/org.audacityteam.Audacity>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.audacityteam.Audacity` (droits administrateur)

#### 21.9. Ardour (`aud-ardour`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.ardour.Ardour.png" width="32" height="32" alt="Icône Ardour"> icône Flathub (`flathub:org.ardour.Ardour`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.ardour.Ardour.png

Station audio-numérique professionnelle pour l'enregistrement et le mixage.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `aud-ardour`
- **Liens** : Flathub : <https://flathub.org/apps/org.ardour.Ardour>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.ardour.Ardour` (droits administrateur)

#### 21.10. LMMS (`aud-lmms`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.lmms.LMMS.png" width="32" height="32" alt="Icône LMMS"> icône Flathub (`flathub:io.lmms.LMMS`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.lmms.LMMS.png

Création musicale : séquenceur, synthétiseurs et échantillons.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `aud-lmms`
- **Liens** : Flathub : <https://flathub.org/apps/io.lmms.LMMS>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.lmms.LMMS` (droits administrateur)

#### 21.11. Rufin (`aud-rufin`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/app.rufin.rufin.png" width="32" height="32" alt="Icône Rufin"> icône Flathub (`flathub:app.rufin.rufin`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/app.rufin.rufin.png

Lecteur de musique tout-en-un : dossiers locaux, partages réseau et serveurs Jellyfin, Plex, Navidrome ou Emby.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `aud-rufin`
- **Liens** : Flathub : <https://flathub.org/apps/app.rufin.rufin>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub app.rufin.rufin` (droits administrateur)

#### 21.12. Shortwave (`aud-shortwave`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/de.haeckerfelix.Shortwave.png" width="32" height="32" alt="Icône Shortwave"> icône Flathub (`flathub:de.haeckerfelix.Shortwave`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/de.haeckerfelix.Shortwave.png

Radio Internet : des milliers de stations du monde entier.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `aud-shortwave`
- **Liens** : Flathub : <https://flathub.org/apps/de.haeckerfelix.Shortwave>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub de.haeckerfelix.Shortwave` (droits administrateur)

#### 21.13. Tuner (`aud-tuner`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.tuner_labs.tuner.png" width="32" height="32" alt="Icône Tuner"> icône Flathub (`flathub:io.github.tuner_labs.tuner`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.tuner_labs.tuner.png

Découvrir et écouter des radios Internet au hasard, avec un catalogue communautaire.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `aud-tuner`
- **Liens** : Flathub : <https://flathub.org/apps/io.github.tuner_labs.tuner>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.github.tuner_labs.tuner` (droits administrateur)

#### 21.14. Podcasts (`aud-podcasts`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.Podcasts.png" width="32" height="32" alt="Icône Podcasts"> icône Flathub (`flathub:org.gnome.Podcasts`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.Podcasts.png

Écouter et gérer des podcasts (abonnements, téléchargements) pour GNOME.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `aud-podcasts`
- **Liens** : Flathub : <https://flathub.org/apps/org.gnome.Podcasts>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.gnome.Podcasts` (droits administrateur)

---

### 22. Vidéo et films (`multimedia`, ordre 72)

Lecteurs vidéo, montage, conversion, capture d'écran et codecs.

#### 22.1. VLC (`media-vlc`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.videolan.VLC.png" width="32" height="32" alt="Icône VLC"> icône Flathub (`flathub:org.videolan.VLC`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.videolan.VLC.png

Lecteur multimédia VLC, lit presque tous les formats audio et vidéo.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `media-vlc`
- **Liens** : Flathub : <https://flathub.org/apps/org.videolan.VLC>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.videolan.VLC` (droits administrateur)

#### 22.2. mpv (`media-mpv`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.mpv.Mpv.png" width="32" height="32" alt="Icône mpv"> icône Flathub (`flathub:io.mpv.Mpv`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.mpv.Mpv.png

Lecteur vidéo libre et léger (mpv), avec une excellente qualité de lecture.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `media-mpv`
- **Liens** : Flathub : <https://flathub.org/apps/io.mpv.Mpv>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.mpv.Mpv` (droits administrateur)

#### 22.3. Cine (`media-cine`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.diegopvlk.Cine.png" width="32" height="32" alt="Icône Cine"> icône Flathub (`flathub:io.github.diegopvlk.Cine`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.diegopvlk.Cine.png

Lecteur vidéo simple et moderne pour regarder vos films et vidéos.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `media-cine`
- **Liens** : Flathub : <https://flathub.org/apps/io.github.diegopvlk.Cine>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.github.diegopvlk.Cine` (droits administrateur)

#### 22.4. Kodi (`media-kodi`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/tv.kodi.Kodi.png" width="32" height="32" alt="Icône Kodi"> icône Flathub (`flathub:tv.kodi.Kodi`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/tv.kodi.Kodi.png

Centre multimédia Kodi pour films, séries, musique et photos.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `media-kodi`
- **Liens** : Flathub : <https://flathub.org/apps/tv.kodi.Kodi>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub tv.kodi.Kodi` (droits administrateur)

#### 22.5. Celluloid (`vid-celluloid`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.celluloid_player.Celluloid.png" width="32" height="32" alt="Icône Celluloid"> icône Flathub (`flathub:io.github.celluloid_player.Celluloid`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.celluloid_player.Celluloid.png

Lecteur vidéo moderne pour GNOME basé sur mpv.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `vid-celluloid`
- **Liens** : Flathub : <https://flathub.org/apps/io.github.celluloid_player.Celluloid>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.github.celluloid_player.Celluloid` (droits administrateur)

#### 22.6. HandBrake (`vid-handbrake`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/fr.handbrake.ghb.png" width="32" height="32" alt="Icône HandBrake"> icône Flathub (`flathub:fr.handbrake.ghb`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/fr.handbrake.ghb.png

Transcodeur vidéo pour convertir films et DVD.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `vid-handbrake`
- **Liens** : Flathub : <https://flathub.org/apps/fr.handbrake.ghb>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub fr.handbrake.ghb` (droits administrateur)

#### 22.7. Kdenlive (`vid-kdenlive`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.kde.kdenlive.png" width="32" height="32" alt="Icône Kdenlive"> icône Flathub (`flathub:org.kde.kdenlive`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.kde.kdenlive.png

Montage vidéo multipistes avec effets et transitions.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `vid-kdenlive`
- **Liens** : Flathub : <https://flathub.org/apps/org.kde.kdenlive>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.kde.kdenlive` (droits administrateur)

#### 22.8. Shotcut (`vid-shotcut`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.shotcut.Shotcut.png" width="32" height="32" alt="Icône Shotcut"> icône Flathub (`flathub:org.shotcut.Shotcut`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.shotcut.Shotcut.png

Montage vidéo ouvert, simple et rapide.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `vid-shotcut`
- **Liens** : Flathub : <https://flathub.org/apps/org.shotcut.Shotcut>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.shotcut.Shotcut` (droits administrateur)

#### 22.9. LosslessCut (`vid-losslesscut`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/no.mifi.losslesscut.png" width="32" height="32" alt="Icône LosslessCut"> icône Flathub (`flathub:no.mifi.losslesscut`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/no.mifi.losslesscut.png

Découpe de vidéos sans réencodage.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `vid-losslesscut`
- **Liens** : Flathub : <https://flathub.org/apps/no.mifi.losslesscut>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub no.mifi.losslesscut` (droits administrateur)

#### 22.10. OBS Studio (`vid-obs`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.obsproject.Studio.png" width="32" height="32" alt="Icône OBS Studio"> icône Flathub (`flathub:com.obsproject.Studio`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.obsproject.Studio.png

Enregistrement et diffusion en direct (streaming).

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `vid-obs`
- **Liens** : Flathub : <https://flathub.org/apps/com.obsproject.Studio>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.obsproject.Studio` (droits administrateur)

#### 22.11. Kooha (`vid-kooha`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.seadve.Kooha.png" width="32" height="32" alt="Icône Kooha"> icône Flathub (`flathub:io.github.seadve.Kooha`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.seadve.Kooha.png

Enregistre l'écran ou une zone avec le son, simplement.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `vid-kooha`
- **Liens** : Flathub : <https://flathub.org/apps/io.github.seadve.Kooha>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.github.seadve.Kooha` (droits administrateur)

#### 22.12. Codecs multimédias (`media-codecs`)

icône système GNOME `audio-x-generic-symbolic`

Installe les codecs vidéo et audio (FFmpeg, GStreamer) depuis RPM Fusion. Activez d'abord RPM Fusion à la page Dépôts.

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquettes affichées** : Recommandé, RPM Fusion requis
- **Identifiant interne** : `media-codecs`
- **Liens** : Site ou code source : <https://rpmfusion.org/Howto/Multimedia>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `ffmpeg`, `libavcodec-freeworld`, `gstreamer1-plugins-bad-freeworld`, `gstreamer1-plugins-ugly`, `gstreamer1-plugins-bad-free-extras`, `gstreamer1-plugin-openh264`

<details>
<summary>Script complet</summary>

```bash
dnf install -y --allowerasing --skip-unavailable ffmpeg libavcodec-freeworld gstreamer1-plugins-bad-freeworld gstreamer1-plugins-ugly gstreamer1-plugins-bad-free-extras gstreamer1-plugin-openh264
```

</details>

---

### 23. Streaming et lecture (`streaming`, ordre 74)

Serveurs multimédias et applications de vidéo en ligne.

#### 23.1. Jellyfin Media Player (`str-jellyfin`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.github.iwalton3.jellyfin-media-player.png" width="32" height="32" alt="Icône Jellyfin Media Player"> icône Flathub (`flathub:com.github.iwalton3.jellyfin-media-player`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.github.iwalton3.jellyfin-media-player.png

Client de bureau pour les serveurs multimédias Jellyfin.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `str-jellyfin`
- **Liens** : Flathub : <https://flathub.org/apps/com.github.iwalton3.jellyfin-media-player>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.github.iwalton3.jellyfin-media-player` (droits administrateur)

#### 23.2. Jellyfin Server (`str-jellyfinserver`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.jellyfin.JellyfinServer.png" width="32" height="32" alt="Icône Jellyfin Server"> icône Flathub (`flathub:org.jellyfin.JellyfinServer`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.jellyfin.JellyfinServer.png

Serveur multimédia Jellyfin : héberge et diffuse vos films, séries et musique.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `str-jellyfinserver`
- **Liens** : Flathub : <https://flathub.org/apps/org.jellyfin.JellyfinServer>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.jellyfin.JellyfinServer` (droits administrateur)

#### 23.3. Moonfin (`str-moonfin`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.moonfin.moonfin.png" width="32" height="32" alt="Icône Moonfin"> icône Flathub (`flathub:io.moonfin.moonfin`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.moonfin.moonfin.png

Client multimédia pour serveurs Jellyfin, Emby et Plex.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `str-moonfin`
- **Liens** : Flathub : <https://flathub.org/apps/io.moonfin.moonfin>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.moonfin.moonfin` (droits administrateur)

#### 23.4. Plex (`str-plex`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/tv.plex.PlexDesktop.png" width="32" height="32" alt="Icône Plex"> icône Flathub (`flathub:tv.plex.PlexDesktop`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/tv.plex.PlexDesktop.png

Application de bureau Plex.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `str-plex`
- **Liens** : Flathub : <https://flathub.org/apps/tv.plex.PlexDesktop>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub tv.plex.PlexDesktop` (droits administrateur)

#### 23.5. Stremio (`str-stremio`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.stremio.Stremio.png" width="32" height="32" alt="Icône Stremio"> icône Flathub (`flathub:com.stremio.Stremio`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.stremio.Stremio.png

Interface pour films, séries et chaînes en streaming.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `str-stremio`
- **Liens** : Flathub : <https://flathub.org/apps/com.stremio.Stremio>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.stremio.Stremio` (droits administrateur)

#### 23.6. FreeTube (`str-freetube`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.freetubeapp.FreeTube.png" width="32" height="32" alt="Icône FreeTube"> icône Flathub (`flathub:io.freetubeapp.FreeTube`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.freetubeapp.FreeTube.png

Client YouTube hors ligne et respectueux de la vie privée.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `str-freetube`
- **Liens** : Flathub : <https://flathub.org/apps/io.freetubeapp.FreeTube>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.freetubeapp.FreeTube` (droits administrateur)

#### 23.7. Streamlink (`str-streamlink`)

<img src="app/icons/streamlink.svg" width="32" height="32" alt="Icône Streamlink"> icône locale `file:streamlink` ([app/icons/streamlink.svg](app/icons/streamlink.svg))

Extraction de flux vidéo pour les lecteurs (Twitch, YouTube…).

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `str-streamlink`
- **Liens** : Site ou code source : <https://streamlink.github.io>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable streamlink` (droits administrateur)

---

### 24. Lecture (`reading`, ordre 76)

Livres numériques, bandes dessinées et documents.

#### 24.1. RSS Guard Lite (`read-rssguardlite`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.martinrotter.rssguardlite.png" width="32" height="32" alt="Icône RSS Guard Lite"> icône Flathub (`flathub:io.github.martinrotter.rssguardlite`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.martinrotter.rssguardlite.png

Lecteur de flux RSS et Atom léger, compatible avec de nombreux services de synchronisation.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `read-rssguardlite`
- **Liens** : Flathub : <https://flathub.org/apps/io.github.martinrotter.rssguardlite>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.github.martinrotter.rssguardlite` (droits administrateur)

#### 24.2. Chaski (`read-chaski`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.a_chacon.chaski.png" width="32" height="32" alt="Icône Chaski"> icône Flathub (`flathub:com.a_chacon.chaski`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.a_chacon.chaski.png

Lecteur de flux RSS et Atom moderne et privé : pas de publicité, lecture hors ligne et recherche plein texte.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `read-chaski`
- **Liens** : Flathub : <https://flathub.org/apps/com.a_chacon.chaski>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.a_chacon.chaski` (droits administrateur)

#### 24.3. Calibre (`read-calibre`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.calibre_ebook.calibre.png" width="32" height="32" alt="Icône Calibre"> icône Flathub (`flathub:com.calibre_ebook.calibre`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.calibre_ebook.calibre.png

Gestion et conversion de bibliothèques de livres numériques.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `read-calibre`
- **Liens** : Flathub : <https://flathub.org/apps/com.calibre_ebook.calibre>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.calibre_ebook.calibre` (droits administrateur)

#### 24.4. Foliate (`read-foliate`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.github.johnfactotum.Foliate.png" width="32" height="32" alt="Icône Foliate"> icône Flathub (`flathub:com.github.johnfactotum.Foliate`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.github.johnfactotum.Foliate.png

Lecteur de livres numériques EPUB et AZW3, mode sombre.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `read-foliate`
- **Liens** : Flathub : <https://flathub.org/apps/com.github.johnfactotum.Foliate>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.github.johnfactotum.Foliate` (droits administrateur)

#### 24.5. Okular (`read-okular`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.kde.okular.png" width="32" height="32" alt="Icône Okular"> icône Flathub (`flathub:org.kde.okular`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.kde.okular.png

Visionneuse de documents PDF, EPUB et bandes dessinées.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `read-okular`
- **Liens** : Flathub : <https://flathub.org/apps/org.kde.okular>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.kde.okular` (droits administrateur)

---

### 25. Jeux (`games`, ordre 80)

Magasins et lanceurs : Steam (RPM recommandé ou Flatpak), Lutris et Heroic (Flatpak ou AppImage), Universe, Bottles, RetroArch.

#### 25.1. Steam (RPM) (`game-steam-rpm`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.valvesoftware.Steam.png" width="32" height="32" alt="Icône Steam (RPM)"> icône Flathub (`flathub:com.valvesoftware.Steam`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.valvesoftware.Steam.png

Steam en RPM (RPM Fusion) : version recommandée, sans les limitations du Flatpak (performances, manettes, accès aux fichiers).

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `game-steam-rpm`
- **Liens** : Site ou code source : <https://store.steampowered.com> ; Site ou code source : <https://rpmfusion.org>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y steam` (droits administrateur)

#### 25.2. Steam (Flatpak) (`game-steam-flatpak`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.valvesoftware.Steam.png" width="32" height="32" alt="Icône Steam (Flatpak)"> icône Flathub (`flathub:com.valvesoftware.Steam`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.valvesoftware.Steam.png

Steam en Flatpak depuis Flathub : alternative isolée du système, utile si vous préférez les applications Flatpak.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `game-steam-flatpak`
- **Liens** : Flathub : <https://flathub.org/apps/com.valvesoftware.Steam>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.valvesoftware.Steam` (droits administrateur)

#### 25.3. Lutris (Flatpak) (`game-lutris`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/net.lutris.Lutris.png" width="32" height="32" alt="Icône Lutris (Flatpak)"> icône Flathub (`flathub:net.lutris.Lutris`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/net.lutris.Lutris.png

Lutris en Flatpak : lanceur qui regroupe Steam, GOG, Epic et émulateurs.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : oui, coché par défaut
- **Identifiant interne** : `game-lutris`
- **Liens** : Flathub : <https://flathub.org/apps/net.lutris.Lutris>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub net.lutris.Lutris` (droits administrateur)

#### 25.4. Lutris (AppImage) (`game-lutris-appimage`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/net.lutris.Lutris.png" width="32" height="32" alt="Icône Lutris (AppImage)"> icône Flathub (`flathub:net.lutris.Lutris`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/net.lutris.Lutris.png

Lutris en AppImage, téléchargé depuis les releases GitHub officielles (lutris/lutris).

- **Format / type d'installation** : AppImage (dernière release GitHub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `game-lutris-appimage`
- **Liens** : Site ou code source : <https://github.com/lutris/lutris>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `fuse-libs`

<details>
<summary>Script complet</summary>

```bash
set -e
REPO="lutris/lutris"
NAME="lutris-appimage"
TITLE="Lutris (AppImage)"
ICON_ID="net.lutris.Lutris"
DESKTOP_ID="lutris-appimage"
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
```

</details>

#### 25.5. Heroic (Flatpak) (`game-heroic`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.heroicgameslauncher.hgl.png" width="32" height="32" alt="Icône Heroic (Flatpak)"> icône Flathub (`flathub:com.heroicgameslauncher.hgl`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.heroicgameslauncher.hgl.png

Heroic Games Launcher en Flatpak : jeux Epic Games, GOG et Amazon Prime Gaming.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : oui, coché par défaut
- **Identifiant interne** : `game-heroic`
- **Liens** : Flathub : <https://flathub.org/apps/com.heroicgameslauncher.hgl>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.heroicgameslauncher.hgl` (droits administrateur)

#### 25.6. Heroic (AppImage) (`game-heroic-appimage`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.heroicgameslauncher.hgl.png" width="32" height="32" alt="Icône Heroic (AppImage)"> icône Flathub (`flathub:com.heroicgameslauncher.hgl`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.heroicgameslauncher.hgl.png

Heroic Games Launcher en AppImage, téléchargé depuis les releases GitHub officielles.

- **Format / type d'installation** : AppImage (dernière release GitHub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `game-heroic-appimage`
- **Liens** : Site ou code source : <https://github.com/Heroic-Games-Launcher/HeroicGamesLauncher>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `fuse-libs`

<details>
<summary>Script complet</summary>

```bash
set -e
REPO="Heroic-Games-Launcher/HeroicGamesLauncher"
NAME="heroic-appimage"
TITLE="Heroic (AppImage)"
ICON_ID="com.heroicgameslauncher.hgl"
DESKTOP_ID="heroic-appimage"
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
```

</details>

#### 25.7. Universe (`game-universe`)

<img src="app/icons/universe.svg" width="32" height="32" alt="Icône Universe"> icône locale `file:universe` ([app/icons/universe.svg](app/icons/universe.svg))

Lanceur de jeux piloté à la manette (styles PS5, Switch 2 ou Universe) : bibliothèque Steam, GOG, Epic, itch.io et émulateurs. Installé depuis le dépôt COPR Fedora ; lancez ensuite « universe setup » une fois.

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : oui, coché par défaut
- **Identifiant interne** : `game-universe`
- **Liens** : Site ou code source : <https://github.com/ilyasturki/universe>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `universe`, `universe-desktop`, `gamescope`
   - Dépôt COPR : `dnf copr enable -y ilyasturki/universe && dnf install -y universe universe-desktop gamescope`

<details>
<summary>Script complet</summary>

```bash
dnf copr enable -y ilyasturki/universe && dnf install -y universe universe-desktop gamescope
```

</details>

#### 25.8. Bottles (`game-bottles`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.usebottles.bottles.png" width="32" height="32" alt="Icône Bottles"> icône Flathub (`flathub:com.usebottles.bottles`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.usebottles.bottles.png

Gérez facilement des environnements Windows (Wine) pour vos jeux et logiciels.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `game-bottles`
- **Liens** : Flathub : <https://flathub.org/apps/com.usebottles.bottles>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.usebottles.bottles` (droits administrateur)

#### 25.9. RetroArch (`game-retroarch`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.libretro.RetroArch.png" width="32" height="32" alt="Icône RetroArch"> icône Flathub (`flathub:org.libretro.RetroArch`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.libretro.RetroArch.png

Frontend d'émulation multi-consoles basé sur libretro.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `game-retroarch`
- **Liens** : Flathub : <https://flathub.org/apps/org.libretro.RetroArch>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.libretro.RetroArch` (droits administrateur)

---

### 26. Proton (`proton`, ordre 85)

Outils pour installer et gérer les versions de Proton et de Wine de Steam.

#### 26.1. ProtonUp-Qt (`proton-protonup`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/net.davidotek.pupgui2.png" width="32" height="32" alt="Icône ProtonUp-Qt"> icône Flathub (`flathub:net.davidotek.pupgui2`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/net.davidotek.pupgui2.png

ProtonUp-Qt : installe et gère les versions de Proton (GE, Wine-GE, Luxtorpeda…) pour Steam et Lutris.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `proton-protonup`
- **Liens** : Flathub : <https://flathub.org/apps/net.davidotek.pupgui2>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub net.davidotek.pupgui2` (droits administrateur)

#### 26.2. ProtonPlus (`proton-protonplus`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.vysp3r.ProtonPlus.png" width="32" height="32" alt="Icône ProtonPlus"> icône Flathub (`flathub:com.vysp3r.ProtonPlus`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.vysp3r.ProtonPlus.png

ProtonPlus : gestionnaire simple des versions de Proton et de Wine pour Steam, Lutris, Heroic et Bottles.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `proton-protonplus`
- **Liens** : Flathub : <https://flathub.org/apps/com.vysp3r.ProtonPlus>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.vysp3r.ProtonPlus` (droits administrateur)

---

### 27. Outils jeux vidéo (`gameextras`, ordre 86)

Performances, affichage et manettes pour jouer dans les meilleures conditions.

#### 27.1. MangoHud (`ge-mangohud`)

icône système GNOME `applications-games-symbolic`

Affichage des performances en jeu (FPS, GPU, CPU, températures).

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `ge-mangohud`
- **Liens** : Site ou code source : <https://github.com/flightlessmango/MangoHud>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable mangohud` (droits administrateur)

#### 27.2. Goverlay (`ge-goverlay`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.benjamimgois.goverlay.png" width="32" height="32" alt="Icône Goverlay"> icône Flathub (`flathub:io.github.benjamimgois.goverlay`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.benjamimgois.goverlay.png

Interface graphique pour configurer MangoHud et vkBasalt.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `ge-goverlay`
- **Liens** : Flathub : <https://flathub.org/apps/io.github.benjamimgois.goverlay>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.github.benjamimgois.goverlay` (droits administrateur)

#### 27.3. GameMode (`ge-gamemode`)

icône système GNOME `applications-games-symbolic`

Priorité au jeu : optimise le processeur et le GPU pendant les parties.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `ge-gamemode`
- **Liens** : Site ou code source : <https://github.com/FeralInteractive/gamemode>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable gamemode` (droits administrateur)

#### 27.4. gamescope (`ge-gamescope`)

icône système GNOME `applications-games-symbolic`

Compositeur pour le jeu : mise à l'échelle, VRR et HDR.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `ge-gamescope`
- **Liens** : Site ou code source : <https://github.com/ValveSoftware/gamescope>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable gamescope` (droits administrateur)

#### 27.5. vkBasalt (`ge-vkbasalt`)

icône système GNOME `applications-games-symbolic`

Effets et filtres d'image Vulkan en jeu (anti-aliasing, netteté, couleurs).

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `ge-vkbasalt`
- **Liens** : Site ou code source : <https://github.com/ntcompatible/vkBasalt>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable vkBasalt` (droits administrateur)

#### 27.6. AntiMicroX (`ge-antimicrox`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.antimicrox.antimicrox.png" width="32" height="32" alt="Icône AntiMicroX"> icône Flathub (`flathub:io.github.antimicrox.antimicrox`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.antimicrox.antimicrox.png

Configuration de manettes pour les jeux sans support manette.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `ge-antimicrox`
- **Liens** : Flathub : <https://flathub.org/apps/io.github.antimicrox.antimicrox>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.github.antimicrox.antimicrox` (droits administrateur)

#### 27.7. AdwSteamGtk (`ge-adwsteam`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.Foldex.AdwSteamGtk.png" width="32" height="32" alt="Icône AdwSteamGtk"> icône Flathub (`flathub:io.github.Foldex.AdwSteamGtk`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.Foldex.AdwSteamGtk.png

Applique le thème Adwaita à Steam pour un rendu cohérent avec GNOME.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `ge-adwsteam`
- **Liens** : Flathub : <https://flathub.org/apps/io.github.Foldex.AdwSteamGtk>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.github.Foldex.AdwSteamGtk` (droits administrateur)

---

### 28. IA (`ai`, ordre 88)

Assistants et modèles d'intelligence artificielle locales.

#### 28.1. Alpaca (`ai-alpaca`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.jeffser.Alpaca.png" width="32" height="32" alt="Icône Alpaca"> icône Flathub (`flathub:com.jeffser.Alpaca`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.jeffser.Alpaca.png

Chat local avec des modèles d'IA (Ollama ou GGUF), sans compte en ligne.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `ai-alpaca`
- **Liens** : Flathub : <https://flathub.org/apps/com.jeffser.Alpaca>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.jeffser.Alpaca` (droits administrateur)

#### 28.2. Claude Desktop (`ai-claude`)

<img src="https://flatpark.org/icons/com.anthropic.ClaudeDesktop.png" width="32" height="32" alt="Icône Claude Desktop"> icône FlatPark (`flatpark:com.anthropic.ClaudeDesktop`)

Lien direct de l'icône : https://flatpark.org/icons/com.anthropic.ClaudeDesktop.png

Application de bureau Claude (Anthropic) pour discuter avec l'IA et suivre les flux de codage. Installée depuis le dépôt FlatPark.

- **Format / type d'installation** : Flatpak (FlatPark)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `ai-claude`
- **Liens** : Site ou code source : <https://flatpark.org/apps/com.anthropic.ClaudeDesktop/>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flatpark com.anthropic.ClaudeDesktop` (droits administrateur)

#### 28.3. OpenCode (`ai-opencode`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/ai.opencode.opencode.png" width="32" height="32" alt="Icône OpenCode"> icône Flathub (`flathub:ai.opencode.opencode`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/ai.opencode.opencode.png

Agent de programmation IA dans le terminal.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `ai-opencode`
- **Liens** : Flathub : <https://flathub.org/apps/ai.opencode.opencode>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub ai.opencode.opencode` (droits administrateur)

#### 28.4. Jan (`ai-jan`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/ai.jan.Jan.png" width="32" height="32" alt="Icône Jan"> icône Flathub (`flathub:ai.jan.Jan`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/ai.jan.Jan.png

Assistant IA local (modèles sur l'ordinateur), sans compte en ligne.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `ai-jan`
- **Liens** : Flathub : <https://flathub.org/apps/ai.jan.Jan>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub ai.jan.Jan` (droits administrateur)

#### 28.5. Freebuff (`ai-freebuff`)

<img src="app/icons/freebuff.png" width="32" height="32" alt="Icône Freebuff"> icône locale `file:freebuff` ([app/icons/freebuff.png](app/icons/freebuff.png))

Agent de codage IA gratuit dans le terminal (installation par npm) : lit le code, modifie les fichiers et exécute les commandes. Aussi disponible sur freebuff.com (bureau, navigateur et mobile).

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `ai-freebuff`
- **Liens** : Site ou code source : <https://freebuff.com> ; Site ou code source : <https://github.com/CodebuffAI/freebuff> ; Site ou code source : <https://docs.freebuff.page/install>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `nodejs`, `npm`

<details>
<summary>Script complet</summary>

```bash
set -e
dnf install -y nodejs npm
npm install -g freebuff
```

</details>

#### 28.6. Ollama (`ai-ollama`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/ollama.png" width="32" height="32" alt="Icône Ollama"> icône Dashboard Icons (`dash:ollama`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/ollama.png — catalogue : https://dashboardicons.com

Installe Ollama et le service de modèles locaux en ligne de commande.

- **Format / type d'installation** : Script (téléchargement et installation)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `ai-ollama`
- **Liens** : Site ou code source : <https://ollama.com>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - URL appelées par le script : <https://ollama.com/install.sh>

<details>
<summary>Script complet</summary>

```bash
curl -fsSL https://ollama.com/install.sh | sh
```

</details>

#### 28.7. Open WebUI (`ai-openwebui`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/open-webui.png" width="32" height="32" alt="Icône Open WebUI"> icône Dashboard Icons (`dash:open-webui`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/open-webui.png — catalogue : https://dashboardicons.com

Interface web de chat pour Ollama et les API d'IA (Docker requis, port 3000).

- **Format / type d'installation** : Script + image Docker
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `ai-openwebui`
- **Liens** : Site ou code source : <https://github.com/open-webui/open-webui> ; Site ou code source : <https://ghcr.io/open-webui/open-webui>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Services activés : `docker`
   - Conteneur Docker : image `ghcr.io/open-webui/open-webui:main`, ports `3000:8080`, volumes `open-webui:/app/backend/data`

<details>
<summary>Script complet</summary>

```bash
set -e
systemctl enable --now docker 2>/dev/null || true
docker run -d --name open-webui --restart=always -p 3000:8080 \
    -v open-webui:/app/backend/data ghcr.io/open-webui/open-webui:main >/dev/null
```

</details>

#### 28.8. Open WebUI (Podman) (`ai-openwebui-podman`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/open-webui.png" width="32" height="32" alt="Icône Open WebUI (Podman)"> icône Dashboard Icons (`dash:open-webui`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/open-webui.png — catalogue : https://dashboardicons.com

Interface web de chat pour Ollama et les API d'IA avec Podman : réseau hôte (port 8080), volume open-webui et redémarrage automatique.

- **Format / type d'installation** : Script + image Podman
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `ai-openwebui-podman`
- **Liens** : Site ou code source : <https://github.com/open-webui/open-webui> ; Site ou code source : <https://ghcr.io/open-webui/open-webui> ; Site ou code source : <https://nexgen999.github.io/PS5-Fedora-Wiki/applications/developpeur/open-webui/installation/>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `podman`
   - Conteneur Podman : image `ghcr.io/open-webui/open-webui:main`, réseau `host`, volumes `open-webui:/app/backend/data`

<details>
<summary>Script complet</summary>

```bash
set -e
command -v podman >/dev/null 2>&1 || dnf install -y podman
podman pull ghcr.io/open-webui/open-webui:main
podman rm -f open-webui >/dev/null 2>&1 || true
podman run -d --name open-webui --network=host \
    -v open-webui:/app/backend/data --restart always \
    ghcr.io/open-webui/open-webui:main >/dev/null
systemctl enable podman-restart.service 2>/dev/null || true
```

</details>

---

### 29. Développement (`coding`, ordre 90)

Éditeurs de code, Git et GitHub Desktop pour coder sereinement.

#### 29.1. VSCodium (`dev-vscodium`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.vscodium.codium.png" width="32" height="32" alt="Icône VSCodium"> icône Flathub (`flathub:com.vscodium.codium`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.vscodium.codium.png

Éditeur de code libre, sans télémétrie, basé sur VS Code.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `dev-vscodium`
- **Liens** : Flathub : <https://flathub.org/apps/com.vscodium.codium>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.vscodium.codium` (droits administrateur)

#### 29.2. Visual Studio Code (`dev-vscode`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.visualstudio.code.png" width="32" height="32" alt="Icône Visual Studio Code"> icône Flathub (`flathub:com.visualstudio.code`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.visualstudio.code.png

Éditeur Visual Studio Code de Microsoft avec ses extensions.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `dev-vscode`
- **Liens** : Flathub : <https://flathub.org/apps/com.visualstudio.code>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.visualstudio.code` (droits administrateur)

#### 29.3. GitHub Desktop (`dev-github-desktop`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.shiftey.Desktop.png" width="32" height="32" alt="Icône GitHub Desktop"> icône Flathub (`flathub:io.github.shiftey.Desktop`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.shiftey.Desktop.png

Client graphique Git pour GitHub : commits, branches et pull requests.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `dev-github-desktop`
- **Liens** : Flathub : <https://flathub.org/apps/io.github.shiftey.Desktop>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.github.shiftey.Desktop` (droits administrateur)

#### 29.4. Git (`dev-git`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/git.png" width="32" height="32" alt="Icône Git"> icône Dashboard Icons (`dash:git`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/git.png — catalogue : https://dashboardicons.com

Système de contrôle de version Git en ligne de commande.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `dev-git`
- **Liens** : Site ou code source : <https://git-scm.com>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable git` (droits administrateur)

---

### 30. Virtualisation (`virtualization`, ordre 92)

Machines virtuelles et conteneurs de bureau.

#### 30.1. GNOME Boxes (`virt-boxes`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.Boxes.png" width="32" height="32" alt="Icône GNOME Boxes"> icône Flathub (`flathub:org.gnome.Boxes`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.Boxes.png

Machines virtuelles simples pour GNOME (QEMU/KVM).

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `virt-boxes`
- **Liens** : Flathub : <https://flathub.org/apps/org.gnome.Boxes>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.gnome.Boxes` (droits administrateur)

#### 30.2. virt-manager (`virt-virtmanager`)

<img src="app/icons/virt-manager.png" width="32" height="32" alt="Icône virt-manager"> icône locale `file:virt-manager` ([app/icons/virt-manager.png](app/icons/virt-manager.png))

Gestion avancée de machines virtuelles libvirt (KVM).

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `virt-virtmanager`
- **Liens** : Site ou code source : <https://virt-manager.org>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable virt-manager` (droits administrateur)

#### 30.3. VirtualBox (`virt-virtualbox`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/virtualbox.png" width="32" height="32" alt="Icône VirtualBox"> icône Dashboard Icons (`dash:virtualbox`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/virtualbox.png — catalogue : https://dashboardicons.com

Machines virtuelles VirtualBox (nécessite RPM Fusion).

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `virt-virtualbox`
- **Liens** : Site ou code source : <https://www.virtualbox.org>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable VirtualBox` (droits administrateur)

#### 30.4. Distrobox (`virt-distrobox`)

<img src="app/icons/distrobox.svg" width="32" height="32" alt="Icône Distrobox"> icône locale `file:distrobox` ([app/icons/distrobox.svg](app/icons/distrobox.svg))

Lance des distributions Linux dans des conteneurs, intégrées au bureau.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `virt-distrobox`
- **Liens** : Site ou code source : <https://distrobox.it>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable distrobox` (droits administrateur)

#### 30.5. Toolbox (`virt-toolbox`)

icône système GNOME `system-run-symbolic`

Conteneurs de développement pour Fedora CoreOS/Toolbox.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `virt-toolbox`
- **Liens** : Site ou code source : <https://github.com/containers/toolbox>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable toolbox` (droits administrateur)

---

### 31. Mobile (`mobile`, ordre 95)

Lien entre le PC et le téléphone : notifications, fichiers et applications Android.

#### 31.1. KDE Connect (`mob-kdeconnect`)

<img src="app/icons/kdeconnect.svg" width="32" height="32" alt="Icône KDE Connect"> icône locale `file:kdeconnect` ([app/icons/kdeconnect.svg](app/icons/kdeconnect.svg))

Notifications, fichiers, presse-papier et télécommande entre PC et téléphone.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `mob-kdeconnect`
- **Liens** : Site ou code source : <https://kdeconnect.kde.org>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable kde-connect` (droits administrateur)

#### 31.2. LocalSend (`mob-localsend`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.localsend.localsend_app.png" width="32" height="32" alt="Icône LocalSend"> icône Flathub (`flathub:org.localsend.localsend_app`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.localsend.localsend_app.png

Partage rapide de fichiers avec Android, iOS et ordinateurs sur le réseau local.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `mob-localsend`
- **Liens** : Flathub : <https://flathub.org/apps/org.localsend.localsend_app>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.localsend.localsend_app` (droits administrateur)

#### 31.3. scrcpy (`mob-scrcpy`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/scrcpy.png" width="32" height="32" alt="Icône scrcpy"> icône Dashboard Icons (`dash:scrcpy`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/scrcpy.png — catalogue : https://dashboardicons.com

Affichage et contrôle du téléphone Android depuis le PC.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `mob-scrcpy`
- **Liens** : Site ou code source : <https://github.com/Genymobile/scrcpy>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable scrcpy` (droits administrateur)

#### 31.4. Outils Android (adb/fastboot) (`mob-androidtools`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/android.png" width="32" height="32" alt="Icône Outils Android (adb/fastboot)"> icône Dashboard Icons (`dash:android`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/android.png — catalogue : https://dashboardicons.com

Outils Android : adb et fastboot pour le débogage et la réparation.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `mob-androidtools`
- **Liens** : Site ou code source : <https://developer.android.com/tools/releases/platform-tools>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable android-tools` (droits administrateur)

#### 31.5. Waydroid (`mob-waydroid`)

<img src="app/icons/waydroid.png" width="32" height="32" alt="Icône Waydroid"> icône locale `file:waydroid` ([app/icons/waydroid.png](app/icons/waydroid.png))

Exécute des applications Android dans un conteneur (COPR).

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Optionnel
- **Identifiant interne** : `mob-waydroid`
- **Liens** : Site ou code source : <https://waydro.id>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Dépôt COPR : `dnf copr enable -y aleasto/waydroid`
   - Paquets RPM (dnf) : `waydroid`
   - Services activés : `waydroid-container.service`

<details>
<summary>Script complet</summary>

```bash
set -e
dnf copr enable -y aleasto/waydroid
dnf install -y waydroid
systemctl enable --now waydroid-container.service
```

</details>

---

### 32. Personnalisation GNOME (`gnome`, ordre 99)

Outils GNOME, thèmes et extensions GNOME Shell regroupés sur une seule page.

La page est divisée en deux groupes : **Outils GNOME** (thèmes, curseurs, polices, clavier virtuel, Wardrobe) puis **Extensions GNOME Shell**. Toutes les extensions utilisent le même mécanisme d'installation décrit dans la légende.

#### 32.1. GNOME Tweaks (`gn-tweaks`)

<img src="app/icons/tweaks.svg" width="32" height="32" alt="Icône GNOME Tweaks"> icône locale `file:tweaks` ([app/icons/tweaks.svg](app/icons/tweaks.svg))

Options avancées de GNOME : thèmes, boutons, barre supérieure et polices.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `gn-tweaks`
- **Liens** : Site ou code source : <https://gitlab.gnome.org/GNOME/gnome-tweaks>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable gnome-tweaks` (droits administrateur)

#### 32.2. dconf Editor (`gn-dconf`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/ca.desrt.dconf-editor.png" width="32" height="32" alt="Icône dconf Editor"> icône Flathub (`flathub:ca.desrt.dconf-editor`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/ca.desrt.dconf-editor.png

Éditeur de configuration GNOME (dconf).

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `gn-dconf`
- **Liens** : Flathub : <https://flathub.org/apps/ca.desrt.dconf-editor> ; Site ou code source : <https://gitlab.gnome.org/GNOME/dconf-editor>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub ca.desrt.dconf-editor` (droits administrateur)

#### 32.3. Onboard (clavier virtuel) (`gn-onboard`)

<img src="app/icons/onboard.svg" width="32" height="32" alt="Icône Onboard (clavier virtuel)"> icône locale `file:onboard` ([app/icons/onboard.svg](app/icons/onboard.svg))

Clavier virtuel à l'écran pour la saisie tactile ou à la souris.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `gn-onboard`
- **Liens** : Site ou code source : <https://launchpad.net/onboard>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable onboard` (droits administrateur)

#### 32.4. adw-gtk3 (thème) (`gn-adwgtk3`)

icône système GNOME `preferences-desktop-theme-symbolic`

Thème GTK3 pour uniformiser les applications avec GNOME (Adwaita).

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `gn-adwgtk3`
- **Liens** : Site ou code source : <https://github.com/lassekongo83/adw-gtk3>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable adw-gtk3-theme` (droits administrateur)

#### 32.5. Papirus (icônes) (`gn-papirus`)

icône système GNOME `preferences-desktop-theme-symbolic`

Jeu d'icônes complet et cohérent.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `gn-papirus`
- **Liens** : Site ou code source : <https://github.com/PapirusDevelopmentTeam/papirus-icon-theme>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable papirus-icon-theme` (droits administrateur)

#### 32.6. Bibata (curseurs) (`gn-bibata`)

icône système GNOME `preferences-desktop-theme-symbolic`

Jeux de curseurs modernes et lisibles.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `gn-bibata`
- **Liens** : Site ou code source : <https://github.com/ful1e5/Bibata_Cursor>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable bibata-cursor-theme` (droits administrateur)

#### 32.7. Polices de programmation (`gn-fonts`)

icône système GNOME `preferences-desktop-font-symbolic`

Polices JetBrains Mono, Fira Code et Inter pour le code et l'interface.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `gn-fonts`
- **Liens** : Site ou code source : <https://www.jetbrains.com/lp/mono/> ; Site ou code source : <https://github.com/tonsky/FiraCode> ; Site ou code source : <https://rsms.me/inter/>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable jetbrains-mono-fonts fira-code-fonts rsms-inter-fonts` (droits administrateur)

#### 32.8. Wardrobe (`gn-wardrobe`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.swordpuffin.wardrobe.png" width="32" height="32" alt="Icône Wardrobe"> icône Flathub (`flathub:io.github.swordpuffin.wardrobe`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.swordpuffin.wardrobe.png

Télécharge et active thèmes GNOME Shell, GTK, icônes, curseurs et fonds d'écran.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `gn-wardrobe`
- **Liens** : Flathub : <https://flathub.org/apps/io.github.swordpuffin.wardrobe>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.github.swordpuffin.wardrobe` (droits administrateur)

#### 32.9. Dash to Dock (`gx-dock`)

<img src="app/icons/gx-dock.png" width="32" height="32" alt="Icône Dash to Dock"> icône locale `file:gx-dock` ([app/icons/gx-dock.png](app/icons/gx-dock.png))

Barre de lancement (dock) en bas de l'écran.

- **Format / type d'installation** : Extension GNOME Shell (téléchargement automatique sur extensions.gnome.org)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Actif par défaut
- **Identifiant interne** : `gx-dock`
- **UUID de l'extension** : `dash-to-dock@micxgx.gmail.com` (recherche sur <https://extensions.gnome.org/extension-query/?search=dash-to-dock@micxgx.gmail.com>)

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `unzip`
   - Paquets RPM (dnf) : `dconf`

#### 32.10. Just Perfection (`gx-perfection`)

<img src="app/icons/gx-perfection.png" width="32" height="32" alt="Icône Just Perfection"> icône locale `file:gx-perfection` ([app/icons/gx-perfection.png](app/icons/gx-perfection.png))

Personnalise la barre supérieure : masquer, redimensionner, déplacer.

- **Format / type d'installation** : Extension GNOME Shell (téléchargement automatique sur extensions.gnome.org)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Actif par défaut
- **Identifiant interne** : `gx-perfection`
- **UUID de l'extension** : `just-perfection-desktop@just-perfection` (recherche sur <https://extensions.gnome.org/extension-query/?search=just-perfection-desktop@just-perfection>)

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `unzip`
   - Paquets RPM (dnf) : `dconf`

#### 32.11. Tiling Shell (`gx-tiling`)

<img src="app/icons/gx-tiling.png" width="32" height="32" alt="Icône Tiling Shell"> icône locale `file:gx-tiling` ([app/icons/gx-tiling.png](app/icons/gx-tiling.png))

Aide au rangement des fenêtres côte à côte.

- **Format / type d'installation** : Extension GNOME Shell (téléchargement automatique sur extensions.gnome.org)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Actif par défaut
- **Identifiant interne** : `gx-tiling`
- **UUID de l'extension** : `tilingshell@ferrarodomenico.com` (recherche sur <https://extensions.gnome.org/extension-query/?search=tilingshell@ferrarodomenico.com>)

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `unzip`
   - Paquets RPM (dnf) : `dconf`

#### 32.12. Vitals (`gx-vitals`)

<img src="app/icons/gx-vitals.png" width="32" height="32" alt="Icône Vitals"> icône locale `file:gx-vitals` ([app/icons/gx-vitals.png](app/icons/gx-vitals.png))

Températures, charge CPU, mémoire et réseau dans la barre supérieure.

- **Format / type d'installation** : Extension GNOME Shell (téléchargement automatique sur extensions.gnome.org)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Actif par défaut
- **Identifiant interne** : `gx-vitals`
- **UUID de l'extension** : `Vitals@CoreCoding.com` (recherche sur <https://extensions.gnome.org/extension-query/?search=Vitals@CoreCoding.com>)

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `unzip`
   - Paquets RPM (dnf) : `dconf`

#### 32.13. Clipboard Indicator (`gx-clipboard`)

<img src="app/icons/gx-clipboard.png" width="32" height="32" alt="Icône Clipboard Indicator"> icône locale `file:gx-clipboard` ([app/icons/gx-clipboard.png](app/icons/gx-clipboard.png))

Historique du presse-papier dans la barre supérieure.

- **Format / type d'installation** : Extension GNOME Shell (téléchargement automatique sur extensions.gnome.org)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Actif par défaut
- **Identifiant interne** : `gx-clipboard`
- **UUID de l'extension** : `clipboard-indicator@tudmotu.com` (recherche sur <https://extensions.gnome.org/extension-query/?search=clipboard-indicator@tudmotu.com>)

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `unzip`
   - Paquets RPM (dnf) : `dconf`

#### 32.14. Bluetooth Battery Monitor (`gx-btmon`)

icône système GNOME `preferences-system-symbolic`

Affiche la batterie des appareils Bluetooth dans la barre supérieure.

- **Format / type d'installation** : Extension GNOME Shell (téléchargement automatique sur extensions.gnome.org)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Actif par défaut
- **Identifiant interne** : `gx-btmon`
- **UUID de l'extension** : `bluetooth-battery-monitor@v8v88v8v88.com` (recherche sur <https://extensions.gnome.org/extension-query/?search=bluetooth-battery-monitor@v8v88v8v88.com>)

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `unzip`
   - Paquets RPM (dnf) : `dconf`

#### 32.15. Blur my Shell (`gx-blur`)

<img src="app/icons/gx-blur.png" width="32" height="32" alt="Icône Blur my Shell"> icône locale `file:gx-blur` ([app/icons/gx-blur.png](app/icons/gx-blur.png))

Flou sur le tableau de bord, la barre supérieure et les menus.

- **Format / type d'installation** : Extension GNOME Shell (téléchargement automatique sur extensions.gnome.org)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `gx-blur`
- **UUID de l'extension** : `blur-my-shell@aunetx` (recherche sur <https://extensions.gnome.org/extension-query/?search=blur-my-shell@aunetx>)

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `unzip`
   - Paquets RPM (dnf) : `dconf`

#### 32.16. ArcMenu (`gx-arcmenu`)

<img src="app/icons/gx-arcmenu.png" width="32" height="32" alt="Icône ArcMenu"> icône locale `file:gx-arcmenu` ([app/icons/gx-arcmenu.png](app/icons/gx-arcmenu.png))

Menu d'applications à la Windows, avec recherche et raccourcis.

- **Format / type d'installation** : Extension GNOME Shell (téléchargement automatique sur extensions.gnome.org)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `gx-arcmenu`
- **UUID de l'extension** : `arcmenu@arcmenu.com` (recherche sur <https://extensions.gnome.org/extension-query/?search=arcmenu@arcmenu.com>)

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `unzip`
   - Paquets RPM (dnf) : `dconf`

#### 32.17. Dhruva (`gx-dhruva`)

<img src="app/icons/gx-dhruva.png" width="32" height="32" alt="Icône Dhruva"> icône locale `file:gx-dhruva` ([app/icons/gx-dhruva.png](app/icons/gx-dhruva.png))

Extension pour widgets et fonctionnalités du bureau.

- **Format / type d'installation** : Extension GNOME Shell (téléchargement automatique sur extensions.gnome.org)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `gx-dhruva`
- **UUID de l'extension** : `dhruva@narkagni` (recherche sur <https://extensions.gnome.org/extension-query/?search=dhruva@narkagni>)

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `unzip`
   - Paquets RPM (dnf) : `dconf`

#### 32.18. EasyEffects Preset Selector (`gx-eepreset`)

<img src="app/icons/gx-eepreset.png" width="32" height="32" alt="Icône EasyEffects Preset Selector"> icône locale `file:gx-eepreset` ([app/icons/gx-eepreset.png](app/icons/gx-eepreset.png))

Sélecteur rapide de préréglages EasyEffects.

- **Format / type d'installation** : Extension GNOME Shell (téléchargement automatique sur extensions.gnome.org)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `gx-eepreset`
- **UUID de l'extension** : `eepresetselector@ulville.github.io` (recherche sur <https://extensions.gnome.org/extension-query/?search=eepresetselector@ulville.github.io>)

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `unzip`
   - Paquets RPM (dnf) : `dconf`

#### 32.19. AppIndicator Support (`gx-appindicator`)

icône système GNOME `preferences-system-symbolic`

Icônes de la barre système pour les applications (fourni par RPM).

- **Format / type d'installation** : Extension GNOME Shell (téléchargement automatique sur extensions.gnome.org) + paquet RPM
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `gx-appindicator`
- **UUID de l'extension** : `appindicatorsupport@rgcjonas.gmail.com` (recherche sur <https://extensions.gnome.org/extension-query/?search=appindicatorsupport@rgcjonas.gmail.com>)

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable gnome-shell-extension-appindicator` (droits administrateur)
2. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `unzip`
   - Paquets RPM (dnf) : `dconf`

#### 32.20. GSConnect (`gx-gsconnect`)

<img src="app/icons/gx-gsconnect.png" width="32" height="32" alt="Icône GSConnect"> icône locale `file:gx-gsconnect` ([app/icons/gx-gsconnect.png](app/icons/gx-gsconnect.png))

Relie l'ordinateur au téléphone Android : notifications, fichiers, appels.

- **Format / type d'installation** : Extension GNOME Shell (téléchargement automatique sur extensions.gnome.org) + paquet RPM
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `gx-gsconnect`
- **UUID de l'extension** : `gsconnect@andyholmes.github.io` (recherche sur <https://extensions.gnome.org/extension-query/?search=gsconnect@andyholmes.github.io>)

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable gnome-shell-extension-gsconnect` (droits administrateur)
2. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `unzip`
   - Paquets RPM (dnf) : `dconf`

---

### 33. Outils du bureau (`utilities`, ordre 100)

Utilitaires pratiques pour gérer Flatpak, les extensions GNOME et le système.

#### 33.1. Flatseal (`util-flatseal`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.github.tchx84.Flatseal.png" width="32" height="32" alt="Icône Flatseal"> icône Flathub (`flathub:com.github.tchx84.Flatseal`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.github.tchx84.Flatseal.png

Gérez les permissions des applications Flatpak.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `util-flatseal`
- **Liens** : Flathub : <https://flathub.org/apps/com.github.tchx84.Flatseal>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.github.tchx84.Flatseal` (droits administrateur)

#### 33.2. Extension Manager (`util-extension-manager`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.mattjakeman.ExtensionManager.png" width="32" height="32" alt="Icône Extension Manager"> icône Flathub (`flathub:com.mattjakeman.ExtensionManager`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.mattjakeman.ExtensionManager.png

Parcourez et installez des extensions pour GNOME.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `util-extension-manager`
- **Liens** : Flathub : <https://flathub.org/apps/com.mattjakeman.ExtensionManager>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.mattjakeman.ExtensionManager` (droits administrateur)

#### 33.3. Warehouse (`util-warehouse`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.flattool.Warehouse.png" width="32" height="32" alt="Icône Warehouse"> icône Flathub (`flathub:io.github.flattool.Warehouse`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.flattool.Warehouse.png

Gérez les applications Flatpak, leurs données et leurs paramètres.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `util-warehouse`
- **Liens** : Flathub : <https://flathub.org/apps/io.github.flattool.Warehouse>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.github.flattool.Warehouse` (droits administrateur)

#### 33.4. Ignition (`util-ignition`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.flattool.Ignition.png" width="32" height="32" alt="Icône Ignition"> icône Flathub (`flathub:io.github.flattool.Ignition`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.flattool.Ignition.png

Ajoutez, modifiez et désactivez les applications lancées au démarrage de la session.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `util-ignition`
- **Liens** : Flathub : <https://flathub.org/apps/io.github.flattool.Ignition>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.github.flattool.Ignition` (droits administrateur)

#### 33.5. Gear Lever (`util-gearlever`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/it.mijorus.gearlever.png" width="32" height="32" alt="Icône Gear Lever"> icône Flathub (`flathub:it.mijorus.gearlever`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/it.mijorus.gearlever.png

Intégrez et gérez facilement les applications AppImage.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `util-gearlever`
- **Liens** : Flathub : <https://flathub.org/apps/it.mijorus.gearlever>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub it.mijorus.gearlever` (droits administrateur)

#### 33.6. AppImage Pool (`util-appimagepool`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.prateekmedia.appimagepool.png" width="32" height="32" alt="Icône AppImage Pool"> icône Flathub (`flathub:io.github.prateekmedia.appimagepool`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.prateekmedia.appimagepool.png

Parcourez et installez des applications AppImage depuis une interface simple.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `util-appimagepool`
- **Liens** : Flathub : <https://flathub.org/apps/io.github.prateekmedia.appimagepool>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.github.prateekmedia.appimagepool` (droits administrateur)

#### 33.7. Mission Center (`util-missioncenter`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.missioncenter.MissionCenter.png" width="32" height="32" alt="Icône Mission Center"> icône Flathub (`flathub:io.missioncenter.MissionCenter`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.missioncenter.MissionCenter.png

Surveillez l'utilisation du processeur, de la mémoire, du disque et du réseau.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `util-missioncenter`
- **Liens** : Flathub : <https://flathub.org/apps/io.missioncenter.MissionCenter>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.missioncenter.MissionCenter` (droits administrateur)

#### 33.8. Ashy Terminal (`util-ashyterm`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.communitybig.ashyterm.png" width="32" height="32" alt="Icône Ashy Terminal"> icône Flathub (`flathub:org.communitybig.ashyterm`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.communitybig.ashyterm.png

Terminal graphique pour gérer vos terminaux, sessions SSH et fichiers.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `util-ashyterm`
- **Liens** : Flathub : <https://flathub.org/apps/org.communitybig.ashyterm>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.communitybig.ashyterm` (droits administrateur)

#### 33.9. AppEditor (`util-appeditor`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.github.donadigo.appeditor.png" width="32" height="32" alt="Icône AppEditor"> icône Flathub (`flathub:com.github.donadigo.appeditor`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.github.donadigo.appeditor.png

Modifie les entrées du menu des applications (.desktop) sans éditer le fichier.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `util-appeditor`
- **Liens** : Flathub : <https://flathub.org/apps/com.github.donadigo.appeditor>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.github.donadigo.appeditor` (droits administrateur)

#### 33.10. Web Apps (`util-webapps`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/net.codelogistics.webapps.png" width="32" height="32" alt="Icône Web Apps"> icône Flathub (`flathub:net.codelogistics.webapps`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/net.codelogistics.webapps.png

Installe des sites web comme des applications du bureau, avec leur propre fenêtre.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : oui, coché par défaut
- **Étiquette affichée** : Recommandé
- **Identifiant interne** : `util-webapps`
- **Liens** : Flathub : <https://flathub.org/apps/net.codelogistics.webapps>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub net.codelogistics.webapps` (droits administrateur)

#### 33.11. Mousam (`util-mousam`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.amit9838.mousam.png" width="32" height="32" alt="Icône Mousam"> icône Flathub (`flathub:io.github.amit9838.mousam`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.amit9838.mousam.png

Météo : conditions actuelles et prévisions sur plusieurs jours.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `util-mousam`
- **Liens** : Flathub : <https://flathub.org/apps/io.github.amit9838.mousam>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.github.amit9838.mousam` (droits administrateur)

---

### 34. Accessibilité (`accessibility`, ordre 102)

Lecteur d'écran, loupe, braille, synthèse vocale et options d'accessibilité.

#### 34.1. Orca (lecteur d'écran) (`acc-orca`)

<img src="app/icons/orca.png" width="32" height="32" alt="Icône Orca (lecteur d'écran)"> icône locale `file:orca` ([app/icons/orca.png](app/icons/orca.png))

Lecteur d'écran qui décrit l'interface à voix haute.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `acc-orca`

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable orca` (droits administrateur)

#### 34.2. KMagnifier (loupe) (`acc-kmag`)

<img src="app/icons/kmag.svg" width="32" height="32" alt="Icône KMagnifier (loupe)"> icône locale `file:kmag` ([app/icons/kmag.svg](app/icons/kmag.svg))

Loupe de l'écran pour agrandir une zone.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `acc-kmag`

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable kmag` (droits administrateur)

#### 34.3. Mousetweaks (`acc-mousetweaks`)

icône système GNOME `input-mouse-symbolic`

Aide au clic pour les personnes qui ne peuvent pas appuyer longtemps.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `acc-mousetweaks`

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable mousetweaks` (droits administrateur)

#### 34.4. BRLTTY (plage braille) (`acc-brltty`)

icône système GNOME `preferences-desktop-accessibility-symbolic`

Support des plages braille USB et Bluetooth.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `acc-brltty`

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable brltty` (droits administrateur)

#### 34.5. eSpeak NG (synthèse vocale) (`acc-espeak`)

icône système GNOME `audio-x-generic-symbolic`

Synthèse vocale légère pour les lecteurs d'écran et les applications.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `acc-espeak`

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable espeak-ng` (droits administrateur)

---

### 35. Périphériques et matériel (`hardware`, ordre 104)

Imprimantes, scanners, Bluetooth, webcam, souris et claviers.

#### 35.1. Pilotes d'imprimante et scanner (`hw-printers`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/cups.png" width="32" height="32" alt="Icône Pilotes d'imprimante et scanner"> icône Dashboard Icons (`dash:cups`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/cups.png — catalogue : https://dashboardicons.com

CUPS, HPLIP, SANE et Simple Scan pour imprimantes et scanners.

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `hw-printers`

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `cups`, `hplip`, `sane-airscan`, `simple-scan`, `system-config-printer`
   - Services activés : `cups`

<details>
<summary>Script complet</summary>

```bash
set -e
dnf install -y cups hplip sane-airscan simple-scan system-config-printer
systemctl enable --now cups
```

</details>

#### 35.2. Blueman (`hw-blueman`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/bluetooth.png" width="32" height="32" alt="Icône Blueman"> icône Dashboard Icons (`dash:bluetooth`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/bluetooth.png — catalogue : https://dashboardicons.com

Gestion Bluetooth graphique, utile hors de GNOME.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `hw-blueman`

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable blueman` (droits administrateur)

#### 35.3. Cheese (webcam) (`hw-cheese`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.Cheese.png" width="32" height="32" alt="Icône Cheese (webcam)"> icône Flathub (`flathub:org.gnome.Cheese`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.Cheese.png

Application webcam pour photo et vidéo.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `hw-cheese`
- **Liens** : Flathub : <https://flathub.org/apps/org.gnome.Cheese> ; Site ou code source : <https://gitlab.gnome.org/GNOME/cheese>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.gnome.Cheese` (droits administrateur)

#### 35.4. Solaar (Logitech) (`hw-solaar`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/solaar.png" width="32" height="32" alt="Icône Solaar (Logitech)"> icône Dashboard Icons (`dash:solaar`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/solaar.png — catalogue : https://dashboardicons.com

Configuration des souris et claviers Logitech (batterie, boutons).

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `hw-solaar`
- **Liens** : Site ou code source : <https://github.com/pwr-Solaar/Solaar>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable solaar` (droits administrateur)

#### 35.5. Piper (souris) (`hw-piper`)

<img src="app/icons/piper.svg" width="32" height="32" alt="Icône Piper (souris)"> icône locale `file:piper` ([app/icons/piper.svg](app/icons/piper.svg))

Configuration des souris gaming (DPI, boutons).

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `hw-piper`
- **Liens** : Site ou code source : <https://github.com/libratbag/piper>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable piper` (droits administrateur)

#### 35.6. keyd (clavier) (`hw-keyd`)

icône système GNOME `input-keyboard-symbolic`

Remappage de clavier au niveau système.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `hw-keyd`
- **Liens** : Site ou code source : <https://github.com/rvaiya/keyd>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable keyd` (droits administrateur)

#### 35.7. OpenRGB (`hw-openrgb`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.openrgb.OpenRGB.png" width="32" height="32" alt="Icône OpenRGB"> icône Flathub (`flathub:org.openrgb.OpenRGB`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.openrgb.OpenRGB.png

Contrôle de l'éclairage RGB des composants et périphériques.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `hw-openrgb`
- **Liens** : Flathub : <https://flathub.org/apps/org.openrgb.OpenRGB> ; Site ou code source : <https://openrgb.org>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.openrgb.OpenRGB` (droits administrateur)

---

### 36. Sécurité et confidentialité (`security`, ordre 106)

Chiffrement, navigation privée et outils de protection.

#### 36.1. Cryptomator (`sec-cryptomator`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.cryptomator.Cryptomator.png" width="32" height="32" alt="Icône Cryptomator"> icône Flathub (`flathub:org.cryptomator.Cryptomator`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.cryptomator.Cryptomator.png

Chiffrement de fichiers dans le cloud (dossiers sécurisés).

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `sec-cryptomator`
- **Liens** : Flathub : <https://flathub.org/apps/org.cryptomator.Cryptomator>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.cryptomator.Cryptomator` (droits administrateur)

#### 36.2. Kleopatra (GnuPG) (`sec-kleopatra`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.kde.kleopatra.png" width="32" height="32" alt="Icône Kleopatra (GnuPG)"> icône Flathub (`flathub:org.kde.kleopatra`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.kde.kleopatra.png

Gestion de clés et de certificats GnuPG, chiffrement et signatures.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `sec-kleopatra`
- **Liens** : Flathub : <https://flathub.org/apps/org.kde.kleopatra>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.kde.kleopatra` (droits administrateur)

#### 36.3. Tor Browser (`sec-tor`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.torproject.torbrowser-launcher.png" width="32" height="32" alt="Icône Tor Browser"> icône Flathub (`flathub:org.torproject.torbrowser-launcher`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.torproject.torbrowser-launcher.png

Navigateur Tor pour naviguer de façon anonyme.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `sec-tor`
- **Liens** : Flathub : <https://flathub.org/apps/org.torproject.torbrowser-launcher>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.torproject.torbrowser-launcher` (droits administrateur)

#### 36.4. OnionShare (`sec-onionshare`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.onionshare.OnionShare.png" width="32" height="32" alt="Icône OnionShare"> icône Flathub (`flathub:org.onionshare.OnionShare`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.onionshare.OnionShare.png

Partage de fichiers et hébergement de sites via Tor.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `sec-onionshare`
- **Liens** : Flathub : <https://flathub.org/apps/org.onionshare.OnionShare>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.onionshare.OnionShare` (droits administrateur)

#### 36.5. ClamTk (`sec-clamtk`)

<img src="app/icons/clamtk.png" width="32" height="32" alt="Icône ClamTk"> icône locale `file:clamtk` ([app/icons/clamtk.png](app/icons/clamtk.png))

Interface graphique pour l'anti-virus ClamAV.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `sec-clamtk`
- **Liens** : Site ou code source : <https://github.com/dave-theunsub/clamtk>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable clamtk` (droits administrateur)

#### 36.6. ClamUI (`sec-clamui`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.linx_systems.ClamUI.png" width="32" height="32" alt="Icône ClamUI"> icône Flathub (`flathub:io.github.linx_systems.ClamUI`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/io.github.linx_systems.ClamUI.png

Interface graphique moderne pour l'anti-virus ClamAV. ClamAV est installé automatiquement avec l'interface.

- **Format / type d'installation** : Flatpak (Flathub) + script d'installation
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `sec-clamui`
- **Liens** : Flathub : <https://flathub.org/apps/io.github.linx_systems.ClamUI> ; Site ou code source : <https://clamui.com> ; Site ou code source : <https://github.com/linx-systems/clamui> ; Site ou code source : <https://www.clamav.net>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `clamav`, `clamav-freshclam`, `clamd`
   - Services activés : `clamav-freshclam`, `clamd@scan`
2. Commande : `flatpak install -y --system --noninteractive --or-update flathub io.github.linx_systems.ClamUI` (droits administrateur)

<details>
<summary>Script complet</summary>

```bash
set -e
dnf install -y --skip-unavailable clamav clamav-freshclam clamd
freshclam || true
systemctl enable --now clamav-freshclam 2>/dev/null || true
if [ -f /etc/clamd.d/scan.conf ]; then
    sed -i 's/^#LocalSocket /LocalSocket /' /etc/clamd.d/scan.conf
fi
systemctl enable --now clamd@scan 2>/dev/null || true
```

</details>

---

### 37. Sauvegarde et synchronisation (`backup`, ordre 108)

Points de restauration, sauvegardes et synchronisation de fichiers.

#### 37.1. Timeshift (`bak-timeshift`)

<img src="app/icons/timeshift.png" width="32" height="32" alt="Icône Timeshift"> icône locale `file:timeshift` ([app/icons/timeshift.png](app/icons/timeshift.png))

Points de restauration du système avant une mise à jour (activez le dépôt Terra à la page Dépôts).

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Étiquette affichée** : Terra requis
- **Identifiant interne** : `bak-timeshift`
- **Liens** : Site ou code source : <https://github.com/linuxmint/timeshift>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable timeshift` (droits administrateur)

#### 37.2. Pika Backup (`bak-pika`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.World.PikaBackup.png" width="32" height="32" alt="Icône Pika Backup"> icône Flathub (`flathub:org.gnome.World.PikaBackup`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.World.PikaBackup.png

Sauvegardes planifiées et chiffrées avec Borg.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `bak-pika`
- **Liens** : Flathub : <https://flathub.org/apps/org.gnome.World.PikaBackup>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.gnome.World.PikaBackup` (droits administrateur)

#### 37.3. Vorta (`bak-vorta`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.borgbase.Vorta.png" width="32" height="32" alt="Icône Vorta"> icône Flathub (`flathub:com.borgbase.Vorta`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.borgbase.Vorta.png

Interface pour BorgBackup : sauvegardes locales, SSH et cloud.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `bak-vorta`
- **Liens** : Flathub : <https://flathub.org/apps/com.borgbase.Vorta>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.borgbase.Vorta` (droits administrateur)

#### 37.4. Syncthing (`bak-syncthing`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/me.kozec.syncthingtk.png" width="32" height="32" alt="Icône Syncthing"> icône Flathub (`flathub:me.kozec.syncthingtk`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/me.kozec.syncthingtk.png

Synchronisation continue de dossiers entre vos appareils (interface GTK).

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `bak-syncthing`
- **Liens** : Flathub : <https://flathub.org/apps/me.kozec.syncthingtk>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub me.kozec.syncthingtk` (droits administrateur)

#### 37.5. Nextcloud Desktop (`bak-nextcloud`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.nextcloud.desktopclient.nextcloud.png" width="32" height="32" alt="Icône Nextcloud Desktop"> icône Flathub (`flathub:com.nextcloud.desktopclient.nextcloud`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/com.nextcloud.desktopclient.nextcloud.png

Client Nextcloud pour synchroniser vos fichiers et calendriers.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `bak-nextcloud`
- **Liens** : Flathub : <https://flathub.org/apps/com.nextcloud.desktopclient.nextcloud>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub com.nextcloud.desktopclient.nextcloud` (droits administrateur)

#### 37.6. rclone (`bak-rclone`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/rclone.png" width="32" height="32" alt="Icône rclone"> icône Dashboard Icons (`dash:rclone`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/rclone.png — catalogue : https://dashboardicons.com

Synchronisation et sauvegarde vers de nombreux services cloud en ligne de commande.

- **Format / type d'installation** : RPM (dnf)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `bak-rclone`
- **Liens** : Site ou code source : <https://rclone.org>

**Installation exécutée par le setup :**

1. Commande : `dnf install -y --skip-unavailable rclone` (droits administrateur)

#### 37.7. Déjà Dup (`bak-dejadup`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.DejaDup.png" width="32" height="32" alt="Icône Déjà Dup"> icône Flathub (`flathub:org.gnome.DejaDup`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.gnome.DejaDup.png

Sauvegarde simple des fichiers personnels et du dossier Documents.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `bak-dejadup`
- **Liens** : Flathub : <https://flathub.org/apps/org.gnome.DejaDup>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.gnome.DejaDup` (droits administrateur)

---

### 38. Entretien et mises à jour (`maintenance`, ordre 109)

Mises à jour automatiques, nettoyage et entretien du SSD.

#### 38.1. Mises à jour automatiques DNF (`mnt-dnfauto`)

icône système GNOME `software-update-available-symbolic`

Installe dnf-automatic et active le minuteur de mises à jour systèmes.

- **Format / type d'installation** : RPM (script d'installation)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `mnt-dnfauto`
- **Liens** : Site ou code source : <https://dnf.readthedocs.io/en/latest/automatic.html>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Paquets RPM (dnf) : `dnf-automatic`
   - Services activés : `dnf-automatic.timer`

<details>
<summary>Script complet</summary>

```bash
set -e
dnf install -y dnf-automatic
systemctl enable --now dnf-automatic.timer
```

</details>

#### 38.2. Mises à jour automatiques Flatpak (`mnt-flatpak`)

<img src="https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/flatpak.png" width="32" height="32" alt="Icône Mises à jour automatiques Flatpak"> icône Dashboard Icons (`dash:flatpak`)

Lien direct de l'icône : https://cdn.jsdelivr.net/gh/homarr-labs/dashboard-icons/png/flatpak.png — catalogue : https://dashboardicons.com

Mise à jour quotidienne automatique des applications Flatpak (minuteur systemd).

- **Format / type d'installation** : Script shell
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `mnt-flatpak`

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Services activés : `flatpak-update.timer`

<details>
<summary>Script complet</summary>

```bash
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
```

</details>

#### 38.3. BleachBit (`mnt-bleachbit`)

<img src="https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.bleachbit.BleachBit.png" width="32" height="32" alt="Icône BleachBit"> icône Flathub (`flathub:org.bleachbit.BleachBit`)

Lien direct de l'icône : https://dl.flathub.org/repo/appstream/x86_64/icons/128x128/org.bleachbit.BleachBit.png

Nettoyage des caches, fichiers temporaires et traces.

- **Format / type d'installation** : Flatpak (Flathub)
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `mnt-bleachbit`
- **Liens** : Flathub : <https://flathub.org/apps/org.bleachbit.BleachBit>

**Installation exécutée par le setup :**

1. Commande : `flatpak install -y --system --noninteractive --or-update flathub org.bleachbit.BleachBit` (droits administrateur)

#### 38.4. TRIM SSD (`mnt-trim`)

icône système GNOME `drive-harddisk-symbolic`

Active le TRIM SSD (fstrim.timer) pour garder les disques rapides.

- **Format / type d'installation** : Script shell
- **Sélection par défaut** : non (optionnel)
- **Identifiant interne** : `mnt-trim`
- **Liens** : Site ou code source : <https://man7.org/linux/man-pages/man8/fstrim.8.html>

**Installation exécutée par le setup :**

1. Script shell (droits administrateur)
   - Services activés : `fstrim.timer`

<details>
<summary>Script complet</summary>

```bash
systemctl enable --now fstrim.timer
```

</details>

---

### 39. Liens utiles (`links`, ordre 110)

Retrouvez les dépôts GitHub PS5 Fedora, le wiki, la documentation et les dépôts recommandés. Chaque ligne ouvre le lien dans votre navigateur.

Liens utiles vers les dépôts GitHub PS5 Fedora, le wiki, Fedora, GNOME Extensions, Flathub, RPM Fusion, Terra et negativo17. Aucun élément à installer.

### 40. Vérification finale (`verify`, ordre 120)

Vérifiez l'essentiel avant de terminer, puis redémarrez si besoin.

Vérification finale : état du réseau, de l'audio, du GPU, de la manette et du ventilateur, puis bouton de redémarrage.

### 41. Setup terminé (`finish`, ordre 130)

Récapitulatif des éléments installés, option pour masquer le démarrage automatique, relance du setup et désinstallation de l'assistant.
