#!/bin/sh
# Installs the `diskman` command (macOS / Linux).
#   from a clone:  ./install.sh
#   without one:   curl -fsSL https://raw.githubusercontent.com/fxerkan/diskman/main/install.sh | sh
# Puts a symlink to diskman.py in ~/.local/bin (override with BIN=/usr/local/bin). Uninstall: rm ~/.local/bin/diskman
set -e
BIN="${BIN:-$HOME/.local/bin}"
DIR="$(cd "$(dirname "$0")" 2>/dev/null && pwd)"
if [ ! -f "$DIR/diskman.py" ]; then  # piped from curl: fetch the latest release
  DIR="$HOME/.local/share/diskman"
  mkdir -p "$DIR"
  curl -fsSL https://github.com/fxerkan/diskman/releases/latest/download/diskman.tar.gz | tar -xz -C "$DIR"
fi
chmod +x "$DIR/diskman.py"
mkdir -p "$BIN"
ln -sf "$DIR/diskman.py" "$BIN/diskman"
echo "Installed: $BIN/diskman -> $DIR/diskman.py"
case ":$PATH:" in *":$BIN:"*) ;; *) echo "Add $BIN to your PATH:  echo 'export PATH=\"$BIN:\$PATH\"' >> ~/.zshrc  (or ~/.bashrc)";; esac
