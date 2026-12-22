# Changelog

## v0.3.8 — 2026-12-22

- **“Recommended” badges removed** for Signal, qBittorrent, LibreOffice, GIMP, VLC, OBS Studio and Alpaca (not requested).
- **Multimedia codecs**: show “RPM Fusion required” again in addition to “Recommended” (an item can now have two badges).
- **GNOME**: Wardrobe gets the “Recommended” badge without being preselected; GNOME Shell extensions stay preselected.
- **Desktop tools**: Extension Manager, AppImage Pool, Web Apps and Ignition (new, `io.github.flattool.Ignition`) are recommended and preselected; Flatseal and Ashy Terminal stay recommended without being preselected.
- **Following pages** (accessibility, devices and hardware, security and privacy, backup and sync, maintenance and updates): no recommendation and no preselection (Cryptomator and Pika Backup badges removed; printers, Pika Backup and dnf-automatic no longer preselected).
- **Translations**: new `item.util-ignition.desc` key in the 38 languages (machine translation, not reviewed).
- **Documentation**: `all-apps.md` regenerated.

## v0.3.7 — 2026-12-22

- **Preselection and “Recommended” badges revised**:
  - **Repositories**: RPM Fusion Free, RPM Fusion Nonfree, Flatpak, Flathub and FlatPark checked by default; Fedora Cisco OpenH264 unchecked; refresh stays enabled. FlatPark gets the “Recommended” badge.
  - **Apps recommended by nexgen999**: PS5 Fedora Manager, Gaming Center and System Manager preselected.
  - **Languages and tools**: build tools, Python and Node.js preselected.
  - **Bazaar, Opera, Brave, Thunderbird**: “Recommended” badge but unchecked by default (Email page with no preselection).
  - **Messaging**: Discord, Halloy and Keet recommended, none preselected.
  - **Passwords**: KeePassXC and Bitwarden recommended, none preselected.
  - **Network and VPN**: RustDesk, FileZilla and Termius recommended, none preselected.
  - **Downloads**: Deluge, JDownloader, AB Download Manager and ytDownloader recommended, not preselected.
  - **Office**: Obsidian and Notepad Next recommended, not preselected.
  - **Organization and notes**: no recommendation and no preselection (Joplin badge removed).
  - **Finance, streaming, reading, virtualization**: no recommendation and no preselection.
  - **Images**: Gradia, Pinta and Upscaler recommended, none preselected.
  - **Audio**: EasyEffects preselected and recommended; Rufin recommended.
  - **Video**: mpv, Kooha and the multimedia codecs preselected and recommended.
  - **Games**: Steam (RPM), Lutris, Heroic and Universe preselected.
  - **Proton**: ProtonUp-Qt preselected and recommended.
  - **Game tools**: MangoHud, gamescope and Goverlay preselected and recommended; GameMode is no longer preselected.
  - **AI**: Ollama and Open WebUI (Docker and Podman) recommended, none preselected.
  - **Development**: VSCodium and Git preselected and recommended.
  - **Mobile**: LocalSend and KDE Connect preselected and recommended; Android tools (adb/fastboot) recommended, not preselected.
- **Documentation**: `all-apps.md` regenerated.

## v0.3.6 — 2026-12-22

- **Icons**: 55 items that used a plain white system icon now have a real icon:
  - Dashboard Icons: Ollama, Open WebUI (Docker and Podman), Proton VPN, Mullvad VPN, WireGuard, Tailscale, ZeroTier, VirtualBox, scrcpy, Android tools, Git, Python, Node.js, OpenJDK, Go, Rust, Ruby, Solaar, printers (CUPS), Bluetooth, rclone, Flatpak, Flathub, Runtipi, Apache OpenOffice.
  - Local icons added in `app/icons`: Freebuff, Nmap, ClamTk, Timeshift, Streamlink, virt-manager, Distrobox, KDE Connect, Waydroid, GNOME Tweaks, Onboard, Orca, KMagnifier, Piper, pnpm, Bun, Terra, FlatPark and 10 GNOME Shell extensions.
- **Icon size**: local icons are shown large (46 px), like Flathub, FlatPark and Dashboard Icons.
- 25 items keep a system icon (RPM Fusion, negativo17 and OpenH264 repos, codecs, build tools, MangoHud, GameMode, gamescope, vkBasalt, Toolbox, themes, fonts, Mousetweaks, BRLTTY, eSpeak NG, keyd, automatic DNF, SSD TRIM, etc.), because no suitable official icon was found.
- **Documentation**: `all-apps.md` regenerated with the new icons.

## v0.3.5 — 2026-12-22

- **Final verification page**: summary (installed applications, enabled systemd services, disk space), expandable "Installed" and "Not installed" lists (with each application's status), and a Docker + Podman check.
- **Update and cleanup before reboot**: checkbox and "Run" button on the verification page. Runs `dnf upgrade --refresh`, `dnf autoremove`, `dnf clean packages`, `flatpak uninstall --unused` and `podman image prune` / `docker image prune` when present. The result is shown in the log; rebooting stays separate.
- **Conflict detection before installation**: port already in use (3000, 8080, 9443…), existing Docker/Podman container, Docker and Podman both installed. A dialog asks for confirmation before continuing.
- **Crash recovery**: each successful application is saved to the configuration right away, and remaining items are kept. On the next launch, a banner offers "Resume".
- **Translations**: 30 new keys in the 38 languages (491 keys per file). Automatic translation, not reviewed.
- **Documentation**: `all-apps.md` regenerated.

## v0.3.4 — 2026-12-22

- **Open WebUI (Podman)** added to the AI page, next to the Docker version: installation from the PS5 Fedora guide (`podman pull ghcr.io/open-webui/open-webui:main`, `open-webui` container with `--network=host`, `open-webui` volume, `--restart always`, `podman-restart.service` enabled). Interface at `http://localhost:8080`.
- **Automatic update**: the `main` version is also read through the GitHub API, so it does not wait for the 5-minute cache of `raw.githubusercontent.com`.
- **Translations**: new key `item.ai-openwebui-podman.desc` in the 38 languages (461 keys per file). Automatic translation, not reviewed by native speakers.
- **Documentation**: `all-apps.md` regenerated (41 pages, 264 items).

## v0.3.3 — 2026-12-22

- **FlatPark repository** added to the Repositories page (checked by default): `flatpak remote-add --if-not-exists --system flatpark https://dl.flatpark.org/flatpark.flatpakrepo`.
- **Claude Desktop** (Anthropic) on the AI page, installed from the FlatPark repository (`com.anthropic.ClaudeDesktop`), with the FlatPark icon.
- **Proton and Deluge applications (Flathub)**: Deluge (Downloads), Proton Mail and Proton Mail Bridge (Email), Proton Meet (Messaging), Proton Authenticator (Passwords), Proton VPN as a Flatpak (Network and VPN). Proton Pass (`me.proton.Pass`) was already on the Passwords page.
- **Welcome page**: the blue category list (chips) is removed.
- **Translations**: 8 new keys in the 38 languages (460 keys per file, same keys everywhere). Automatic translations, not reviewed by native speakers.
- **Documentation**: `all-apps.md` regenerated (41 pages, 263 items, Flatpak (FlatPark) type) and README updated.

## v0.3.2 — 2026-12-22

- **Freebuff added to the AI page**: free AI coding agent in the terminal, installed with `npm install -g freebuff` (Node.js and npm installed if needed). Also available at freebuff.com (desktop, browser, mobile).
- **38 languages** in the language picker: French, English, German, Spanish, Italian, Portuguese, Russian, Ukrainian, Polish, Dutch, Romanian, Greek, Turkish, Arabic, Moroccan Arabic, Hebrew, Persian, Urdu, Hindi, Bengali, Marathi, Tamil, Telugu, Gujarati, Kannada, Punjabi, Simplified Chinese, Traditional Chinese, Japanese, Korean, Vietnamese, Thai, Indonesian, Malay, Filipino, Swahili, Hausa and Amharic. Automatic fallback to English when a key is missing.
- **Complete `all-apps.md` documentation** at the repository root: every page and item with icon, format (RPM, Flatpak, AppImage, Docker, GNOME extension, script), links and full details of Docker, Podman, Web server and Languages. Generated by `tools/gen_all_apps.py`.
- **Applications added since v0.3.1**: Stamp (Email), LibreWolf (Browsers), Rufin, Shortwave and Tuner (Audio), GNOME Podcasts (Audio), Authenticator and Keyguard (Passwords), ytDownloader and AB Download Manager (Downloads), Moonfin and Jellyfin Server (Streaming), OpenCode, Jan and Freebuff (AI), Upscaler (Images), Mousam (Desktop tools), RSS Guard Lite and Chaski (Reading), Keet (Messaging), ClamUI with automatic ClamAV install (Security).

## v0.3.1 — 2026-12-21

- **Components split into several pages**, placed before the languages: **Docker containers** (Docker CE, Portainer, Runtipi), **Podman containers** (Podman, Podman Desktop, Pods) and **Web server**.
- **Web server**: Apache (complete configuration), Nginx (complete configuration), LAMP, MariaDB, MySQL, PHP, phpMyAdmin, Nginx Proxy Manager (reverse proxy), Caddy, Cockpit, Webmin and Forgejo. A **configuration mini-assistant** sets the domain, email, site root and optional reverse proxy (under `/app/`); each script generates a clean virtual host, enables PHP-FPM, the firewall and a test page.
- **Languages and tools** (Node.js, Python, Java, Go, Rust, Ruby, build tools) moved after containers and the web server.
- **Added applications**: Gradia and Pinta (Images), Halloy (Messaging), FileZilla, Termius, SSH Studio and SSH Pilot (Network), JDownloader (Downloads), Kooha (Video), AdwSteamGtk (Gaming tools), AppImage Pool, AppEditor, Ashy Terminal and Web Apps (Desktop tools), Wardrobe (GNOME).
- **GNOME customization**: GNOME tools and GNOME Shell extensions grouped on a single page, in two sections.
- **fwupd removed** from the Maintenance and updates page.
- **Dashboard Icons** (dashboardicons.com) for Docker, Portainer, Podman, Apache, Nginx, MariaDB, MySQL, PHP, phpMyAdmin, Nginx Proxy Manager, Caddy, Cockpit, Webmin and Forgejo.
- French / English translations completed (431 keys).

## v0.3.0 — 2026-12-21

- 23 new pages for a complete assistant: **System components** (right after Repositories), Email, Messaging, Passwords, Network and VPN, Downloads, Organization and notes, Finance, Images, Audio, **Video** (former Multimedia), Streaming, Reading, **Gaming tools** (right after Proton), AI, Virtualization, Mobile, GNOME customization, Accessibility, Devices and hardware, Security, Backup, Maintenance and updates, Final check (before Finish).
- **System components**: Docker, Podman, Podman Desktop, Cockpit, Portainer, Runtipi, Forgejo, LAMP, Nginx, Caddy, Nginx Proxy Manager, phpMyAdmin, Node.js/npm, pnpm, Bun, Python, Java, Go, Rust, PHP, Ruby and build tools. Several applications can be selected on each page, with no limit.
- **GNOME customization**: GNOME Tweaks, dconf Editor, Onboard (virtual keyboard), adw-gtk3, Papirus and Bibata themes, programming fonts, and the GNOME Shell extensions from `common_gnome_extra.yml` (Dash to Dock, Just Perfection, Tiling Shell, Vitals, Clipboard Indicator and Bluetooth Battery Monitor on by default; ArcMenu, Blur my Shell, Dhruva, EasyEffects Preset Selector, AppIndicator Support and GSConnect optional).
- **Gaming tools**: MangoHud, Goverlay, GameMode, gamescope, vkBasalt and AntiMicroX.
- **Final check**: network, audio, graphics card, PS5 controller, fan and boost, with a reboot button.
- French / English translations completed (394 keys).

## v0.2.7 — 2026-12-21

- **Apps recommended by nexgen999** page moved right after **PS5 Essentials** (before Repositories).
- nexgen999's GitHub avatar: the square border and shadow are removed; the picture is now a simple round bubble.
- Added **PS5 Fedora System Manager** to the recommended apps page (`main` archive + `app/install.sh`, icon from the repository).
- PS5 Essentials: PS5 icon for **ps5-linux-tools** (white logo on a small dark tile, readable in light and dark themes) and `ps5-hwcon` icon for **PS5 Hardware Control**.
- French / English translations completed.

## v0.2.6 — 2026-12-21

- New **PS5 Essentials** page (before Repositories): **ps5-linux-tools** is installed for good, following the fan-boost wiki (dependencies `git`, `make`, `gcc`, `zlib-devel`, build, `install.sh`), `ps5fan.service` and `ps5boost.service` are enabled and `ps5-performance.service` is created (fan and boost on at boot); **PS5 Hardware Control** is added and installed without a password (`--passwordless`). The assistant checks the real state when the page is shown (`ps5_control` binary, services active and enabled) and installs automatically when something is missing or inactive.
- New **Apps recommended by nexgen999** page (before Finish): **PS5 Fedora Manager** and **PS5 Fedora Gaming Center** with their icons, and nexgen999's GitHub profile picture centred in a round bubble.
- French / English translations completed.

## v0.2.5 — 2026-12-21

- Changelog now shown **inside the main window** (internal page) with a **Back** button to return to the previous page, instead of a separate window. The text is no longer selected.
- Games: **Steam (RPM)** recommended (RPM Fusion) with the **Steam (Flatpak)** choice; **Lutris** and **Heroic** as **Flatpak** or **AppImage** (latest official GitHub release, installed in `/opt/appimages` with a menu entry); added **Universe** (COPR repository `ilyasturki/universe`, icon from the repository).
- New **Proton** page (right after Games): **ProtonUp-Qt** and **ProtonPlus**.
- FR / EN translations completed.

## v0.2.4 — 2026-12-21

- Multimedia: MPC-QT is replaced by **mpv** (`io.mpv.Mpv`); **Cine** (`io.github.diegopvlk.Cine`) is added.
- Office: **Notepadqq** (`com.notepadqq.Notepadqq`), **Notepad Next** (`com.github.dail8859.NotepadNext`) and **Obsidian** (`md.obsidian.Obsidian`) are added.
- **Back** button fixed: the `SLIDE_RIGHT_LEFT` transition does not exist in GTK 4 and raised an exception. The page changed internally but was not shown; users had to click Back then Next to go back.
- Title bar: two small icons, **Check for updates** and **Read the changelog** (FR / EN inside the application).
- Automatic update at launch confirmed: the app checks the latest version (GitHub release and `app/version.txt` on `main`), installs it alone and restarts.
- Repository changelog available in French (`CHANGELOG.md`) and English (`CHANGELOG.en.md`).

## v0.2.3 — 2026-12-21

- Fix: the "Uninstall the application" button showed an error window from the launcher because the install script stopped the application itself during its own uninstallation (and its own update). Parent processes are now spared.

## v0.2.2 — 2026-12-21

- Root cause of "the application does not start" fixed: with GTK's single-instance mode, an old stuck instance without a window kept the application ID and every new launch exited immediately, with no message and no log. Each launch now opens its own window (`NON_UNIQUE`) and the installer stops old instances.

## v0.2.1 — 2026-12-21

- The launcher captures all Python error output (even an import error), writes it to `~/.local/state/ps5-first-run/launch-error.log` and shows it.
- New `install.sh` at the repository root to install from a clone in the home folder.

## v0.2.0 — 2026-12-21

- Bash launcher: finds Python + PyGObject + GTK 4.0 + Libadwaita 1, clear message when a library is missing, `launch-error.log` journal.
- `install.sh` checks the full GTK4 / Libadwaita stack and the launcher.
- `tools/bootstrap.sh` always downloads the `main` archive (`PS5FR_USE_RELEASE=1` for a release).
- README: "Aperçu" section with the mockup screenshots (`docs/screenshots/`).

## v0.1.0 — 2026-12-21

First release of **PS5 Fedora - First Run Assistant**.

- GTK4 / Libadwaita assistant with 12 ordered, modular pages: welcome, FR/EN language, RPM and Flatpak repositories, Bazaar, browsers, office, multimedia, games, development, desktop tools, useful links, finish.
- Built-in terminal with coloured log and progress bar for each installation.
- Automatic update at launch, self-install and application restart.
- Autostart at login, "Don't show again" option.
- "Relaunch setup" and "Uninstall the application" buttons on the last page.
- One-line remote install (`tools/bootstrap.sh`).
- Visual mockup of the interface (`mockup/index.html`).
