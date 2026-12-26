# DiskMan

[![Latest release](https://img.shields.io/github/v/release/fxerkan/diskman?label=latest)](https://github.com/fxerkan/diskman/releases/latest)
[![Container](https://img.shields.io/badge/ghcr.io-fxerkan%2Fdiskman-blue)](https://github.com/fxerkan/diskman/pkgs/container/diskman)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

**See what fills your disks and clean up safely.** A local web app for macOS, Linux, Windows and home servers
(Docker, CasaOS, unRAID). One Python file, standard library only, nothing to `pip install`.

![DiskMan overview: disk usage, quick clean, file types, file ages, heatmap, largest items](docs/overview.png)

![DiskMan treemap of /Applications](docs/treemap.png)

## Features

- **Analyze**: overview dashboard, treemap, sunburst, charts, file explorer, relationship graph (folders, file types, Docker containers, apps)
- **Many disks**: scans several disks in parallel, one by one or merged; incremental rescans from a cache
- **Find**: instant name search over every file, large files, duplicates (full content hash), old files, empty folders, growth over time
- **Clean up**: suggestions (incl. Claude Code session transcripts, forgotten `~/.cache` temp folders, Gradle/Android `build`), cleanup rules, browser caches (Chrome, Edge, Brave, Chromium, Vivaldi, Firefox), Docker prune (Docker Desktop, Kiri, Colima, OrbStack, Rancher), per-disk trash with restore
- **Automate**: scheduled auto-clean (daily, weekly, monthly, yearly), age-based trash auto-clean
- **AI assistant** (optional, Claude): explains usage and runs cleanups, with a persistent allowlist and ignore memory
- **Remote**: LAN mode with a login, works on phones

## Install

Download the [latest release](https://github.com/fxerkan/diskman/releases/latest) or clone the repo. Requires Python 3.12+.

**macOS / Linux**: install the `diskman` command:

```bash
curl -fsSL https://raw.githubusercontent.com/fxerkan/diskman/main/install.sh | sh
# or, from a clone:
./install.sh
```

This links `diskman.py` to `~/.local/bin/diskman` (`BIN=/usr/local/bin ./install.sh` for another folder).
Remove it with `rm ~/.local/bin/diskman`.

**Windows**: add the DiskMan folder to `PATH`; `diskman.cmd` makes `diskman` work in cmd and PowerShell.

## Usage

```bash
diskman                    # opens in your browser, exits after 30 min unused
diskman --serve 8791       # headless server; add --host 0.0.0.0 for LAN
diskman --install --lan    # background service; open the LAN address once to set a login
diskman --uninstall
diskman --set-password     # or --clear-password
diskman --version
diskman --help
```

Without installing: `python3 diskman.py …`

## Docker / CasaOS

```bash
docker run -d --name diskman --network host \
  --mount type=bind,source=/,target=/host,bind-propagation=rslave \
  -v /var/run/docker.sock:/var/run/docker.sock \
  -e DISKMAN_HOSTFS=/host \
  ghcr.io/fxerkan/diskman:latest        # http://<server>:8791
```

Or `docker compose up -d` with [docker-compose.yml](docker-compose.yml) (CasaOS app). The host's `/` is mounted at
`/host`, the UI shows paths without the `/host` prefix.

> Bind `/` with **`rslave`**, not `slave`: Docker refuses `slave` for `/` because it contains its own data folder
> (`invalid mount config: must use either propagation mode "rslave" or "rshared"`).

## unRAID

unRAID's path picker only offers `slave`, which fails for `/` ([#2](https://github.com/fxerkan/diskman/issues/2)).
Use the template, which binds `/` with `rslave` in **Extra Parameters**:

```bash
wget -O /boot/config/plugins/dockerMan/templates-user/my-diskman.xml \
  https://raw.githubusercontent.com/fxerkan/diskman/main/unraid/diskman.xml
```

Then **Docker → Add Container → Template: diskman → Apply**. The UI is at `http://<unraid>:8791`; settings are kept
in `/mnt/user/appdata/diskman`.

Setting it up by hand: leave out the `/` path mapping, add
`--mount type=bind,source=/,target=/host,bind-propagation=rslave` to Extra Parameters and the variable
`DISKMAN_HOSTFS=/host`. Or map only `/mnt` (container path `/host/mnt`); `slave` works there.

## Repository layout

```
diskman.py        app: scanner, HTTP server, CLI
cleaner.py        cleanup rules, trash, scheduling
assistant.py      AI assistant
index.html        UI
install.sh        installs the `diskman` command; diskman.cmd for Windows
tests/            self-check scripts
docs/             screenshots, icon
unraid/           unRAID template
Dockerfile, docker-compose.yml
```

## Tests

```bash
for t in tests/test_*.py; do python3 "$t" || break; done
```

## Releases

Push a `v*` tag: GitHub Actions publishes a release with `diskman.tar.gz` and the container image
(`ghcr.io/fxerkan/diskman:<version>` and `:latest`). The version is `VERSION` in `diskman.py`.

## License

[MIT](LICENSE)
