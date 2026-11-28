#!/usr/bin/env bash
# SPDX-License-Identifier: AGPL-3.0-or-later
# Copyright (C) 2026 Marco Merlin
# Part of the Claws of the Harpy tooling; see LICENSE-CODE.
#
# install-proofreading-tools.sh — install Vale, Harper, and LanguageTool
#
# Installs all three checkers used by proofread.sh (no sudo):
#   - Vale         https://vale.sh                (prebuilt GitHub release)
#   - harper-cli   https://writewithharper.com     (prebuilt GitHub release,
#                                                  or --from-source via cargo)
#   - LanguageTool https://languagetool.org        (standalone zip; needs Java 17+)
#
# Vale and harper-cli go into ~/.local/bin. LanguageTool is unpacked into
# ~/.local/share/languagetool, with a `languagetool-commandline` wrapper in
# ~/.local/bin so proofread.sh finds it on PATH (or in ~/.local/bin).
#
# Usage:
#   ./install-proofreading-tools.sh                 # install/update all three
#   ./install-proofreading-tools.sh --sync          # ... then run `vale sync`
#   ./install-proofreading-tools.sh --vale-only
#   ./install-proofreading-tools.sh --harper-only
#   ./install-proofreading-tools.sh --lt-only
#   ./install-proofreading-tools.sh --no-lt         # skip LanguageTool
#   ./install-proofreading-tools.sh --from-source   # build Harper with cargo
#   ./install-proofreading-tools.sh --bindir ~/bin  # install elsewhere
#
# The script is idempotent: tools already at the requested version are skipped.
# Re-run with --force (or --upgrade) to reinstall.
#
# After installation, from the repository root:
#   vale sync          # download the Microsoft style package from .vale.ini
#   ./proofread.sh --changed
#
set -Eeuo pipefail
IFS=$'\n\t'

REPO_VALE="vale-cli/vale"
REPO_HARPER="automattic/harper"

BINDIR="${BINDIR:-$HOME/.local/bin}"
VALE_VERSION="${VALE_VERSION:-latest}"
HARPER_VERSION="${HARPER_VERSION:-latest}"
LT_VERSION="${LT_VERSION:-latest}"
LT_HOME="${LT_HOME:-${XDG_DATA_HOME:-$HOME/.local/share}/languagetool}"

DO_VALE=1
DO_HARPER=1
DO_LT=1
FORCE=0
RUN_SYNC=0
HARPER_FROM_SOURCE=0

SCRIPT_DIR="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")" && pwd)"
TMPDIR_INSTALL=""
LT_STAGE=""

log()  { printf '==> %s\n' "$*"; }
warn() { printf 'WARNING: %s\n' "$*" >&2; }
die()  { printf 'ERROR: %s\n' "$*" >&2; exit 1; }

cleanup() {
  if [[ -n "$TMPDIR_INSTALL" && -d "$TMPDIR_INSTALL" ]]; then
    rm -rf -- "$TMPDIR_INSTALL"
  fi
  if [[ -n "$LT_STAGE" && -d "$LT_STAGE" ]]; then
    rm -rf -- "$LT_STAGE"
  fi
}
trap cleanup EXIT

usage() {
  cat <<EOF
Usage: $(basename "$0") [OPTIONS]

Install Vale, harper-cli, and LanguageTool without sudo.
Vale and harper-cli are installed into \${BINDIR:-~/.local/bin}.
LanguageTool is unpacked into \${LT_HOME:-~/.local/share/languagetool},
with a wrapper in \${BINDIR:-~/.local/bin}.

Options:
  --bindir DIR            Install directory for executables (default: ~/.local/bin).
  --vale-version VERSION  Vale version, e.g. 3.28.1 (default: latest).
  --harper-version VER    Harper version, e.g. 3.3.0 (default: latest).
  --lt-version VERSION    LanguageTool version, e.g. 6.6 (default: latest).
  --lt-home DIR           LanguageTool install directory (default: ~/.local/share/languagetool).
  --vale-only             Install Vale only.
  --harper-only           Install harper-cli only.
  --lt-only               Install LanguageTool only.
  --no-lt                 Skip LanguageTool (useful without Java).
  --from-source           Build harper-cli from source with cargo (slow).
  --sync                  Run 'vale sync' in this repository afterwards.
  --force, --upgrade      Reinstall even if the requested version is present.
  -h, --help              Show this help.

Environment:
  BINDIR, VALE_VERSION, HARPER_VERSION, LT_VERSION, LT_HOME are honoured
  as defaults. No sudo is used; ~/.local/bin is searched by proofread.sh.
  LanguageTool requires Java 17 or newer; install it first if missing.

Examples:
  ./install-proofreading-tools.sh
  ./install-proofreading-tools.sh --sync
  ./install-proofreading-tools.sh --harper-only --from-source
  ./install-proofreading-tools.sh --lt-only --lt-version 6.6
EOF
}

while (($#)); do
  case "$1" in
    --bindir)
      (($# >= 2)) || die "--bindir requires a directory argument."
      BINDIR="$2"
      shift 2
      ;;
    --bindir=*)
      BINDIR="${1#*=}"
      shift
      ;;
    --vale-version)
      (($# >= 2)) || die "--vale-version requires a version argument."
      VALE_VERSION="$2"
      shift 2
      ;;
    --vale-version=*)
      VALE_VERSION="${1#*=}"
      shift
      ;;
    --harper-version)
      (($# >= 2)) || die "--harper-version requires a version argument."
      HARPER_VERSION="$2"
      shift 2
      ;;
    --harper-version=*)
      HARPER_VERSION="${1#*=}"
      shift
      ;;
    --lt-version)
      (($# >= 2)) || die "--lt-version requires a version argument."
      LT_VERSION="$2"
      shift 2
      ;;
    --lt-version=*)
      LT_VERSION="${1#*=}"
      shift
      ;;
    --lt-home)
      (($# >= 2)) || die "--lt-home requires a directory argument."
      LT_HOME="$2"
      shift 2
      ;;
    --lt-home=*)
      LT_HOME="${1#*=}"
      shift
      ;;
    --vale-only)
      DO_HARPER=0
      DO_LT=0
      shift
      ;;
    --harper-only)
      DO_VALE=0
      DO_LT=0
      shift
      ;;
    --lt-only)
      DO_VALE=0
      DO_HARPER=0
      shift
      ;;
    --no-lt)
      DO_LT=0
      shift
      ;;
    --from-source)
      HARPER_FROM_SOURCE=1
      shift
      ;;
    --sync)
      RUN_SYNC=1
      shift
      ;;
    --force|--upgrade)
      FORCE=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      die "Unknown option: $1 (try --help)"
      ;;
  esac
done

# ---------------------------------------------------------------- preflight

[[ "$(uname -s)" == "Linux" ]] \
  || die "This script installs Linux binaries; detected $(uname -s)."

case "$(uname -m)" in
  x86_64|amd64)  ARCH="amd64" ;;
  aarch64|arm64) ARCH="arm64" ;;
  *) die "Unsupported architecture: $(uname -m) (need x86_64 or aarch64)." ;;
esac

if command -v curl >/dev/null 2>&1; then
  DOWNLOADER="curl"
elif command -v wget >/dev/null 2>&1; then
  DOWNLOADER="wget"
else
  die "Need curl or wget to download the releases."
fi

for tool in tar mktemp install; do
  command -v "$tool" >/dev/null 2>&1 || die "Missing required tool: $tool"
done

if ((DO_VALE)); then
  command -v sha256sum >/dev/null 2>&1 \
    || die "Need sha256sum (coreutils) to verify the Vale download."
fi

if ((DO_LT)); then
  command -v unzip >/dev/null 2>&1 \
    || die "Need unzip to extract the LanguageTool archive."
  command -v java >/dev/null 2>&1 \
    || die "LanguageTool needs Java 17 or newer (e.g. sudo apt install openjdk-17-jre-headless)."
  JAVA_BIN="$(command -v java)"

  java_version="$("$JAVA_BIN" -version 2>&1 | awk -F'"' '/version/ {print $2; exit}')"
  if [[ -n "$java_version" ]]; then
    case "$java_version" in
      1.*) java_major="${java_version#1.}"; java_major="${java_major%%.*}" ;;
      *)   java_major="${java_version%%.*}" ;;
    esac
    if [[ "$java_major" =~ ^[0-9]+$ ]] && ((java_major < 17)); then
      die "Java $java_version is too old; LanguageTool 6.x requires Java 17 or newer."
    fi
  fi
fi

if ((HARPER_FROM_SOURCE)); then
  command -v cargo >/dev/null 2>&1 \
    || die "--from-source needs Rust: install it from https://rustup.rs"
  command -v git >/dev/null 2>&1 || die "--from-source needs git."
fi

[[ -n "$BINDIR" ]] || die "Install directory is empty."
mkdir -p -- "$BINDIR" || die "Cannot create $BINDIR"
[[ -w "$BINDIR" ]] || die "$BINDIR is not writable (set --bindir to a writable path)."
BINDIR="$(cd -- "$BINDIR" && pwd)"

if ((DO_LT)); then
  [[ -n "$LT_HOME" ]] || die "LanguageTool install directory is empty."
  mkdir -p -- "$LT_HOME" || die "Cannot create $LT_HOME"
  [[ -w "$LT_HOME" ]] || die "$LT_HOME is not writable (set --lt-home to a writable path)."
  LT_HOME="$(cd -- "$LT_HOME" && pwd)"

  # The installer replaces LT_HOME wholesale; never let that remove BINDIR
  # or a directory as broad as $HOME.
  case "$BINDIR/" in
    "$LT_HOME"/*) die "LT_HOME ($LT_HOME) must not contain BINDIR ($BINDIR)." ;;
  esac
  case "$LT_HOME" in
    /|"$HOME"|"$BINDIR") die "Refusing unsafe LT_HOME: $LT_HOME" ;;
  esac
fi

TMPDIR_INSTALL="$(mktemp -d "${TMPDIR:-/tmp}/proofreading-tools.XXXXXX")" \
  || die "Cannot create a temporary directory."

# ---------------------------------------------------------------- helpers

download() { # URL DEST
  local url="$1" dest="$2"
  log "Downloading $(basename "$url")"
  if [[ "$DOWNLOADER" == "curl" ]]; then
    local opts=(-fL --retry 3 --retry-delay 2 --connect-timeout 15)
    if [[ -t 2 ]]; then opts+=(--progress-bar); else opts+=(-sS); fi
    curl "${opts[@]}" -o "$dest" "$url"
  else
    local opts=(-q)
    if [[ -t 2 ]]; then opts+=(--show-progress); fi
    wget "${opts[@]}" -O "$dest" "$url"
  fi
}

resolve_latest_tag() { # REPO
  local repo="$1" out
  if [[ "$DOWNLOADER" == "curl" ]]; then
    out="$(curl -fsSL --max-time 30 -o /dev/null -w '%{url_effective}' \
      "https://github.com/$repo/releases/latest")" || return 1
    out="${out##*/}" # .../releases/tag/v3.28.1 -> v3.28.1
  else
    out="$(wget -qO- --timeout=30 \
      "https://api.github.com/repos/$repo/releases/latest")" || return 1
    out="$(printf '%s\n' "$out" \
      | sed -n 's/.*"tag_name"[[:space:]]*:[[:space:]]*"\([^"]*\)".*/\1/p' \
      | head -n 1)"
  fi
  [[ -n "$out" && "$out" != */* ]] || return 1
  printf '%s\n' "$out"
}

normalize_version() { # TAG|VERSION -> bare x.y.z
  local v="${1#v}"
  [[ "$v" =~ ^[0-9]+\.[0-9]+\.[0-9]+$ ]] || return 1
  printf '%s\n' "$v"
}

normalize_lt_version() { # TAG|VERSION -> bare x.y or x.y.z
  local v="${1#v}"
  [[ "$v" =~ ^[0-9]+(\.[0-9]+)*[a-z]?$ ]] || return 1
  printf '%s\n' "$v"
}

resolve_latest_lt_version() {
  local html version
  if [[ "$DOWNLOADER" == "curl" ]]; then
    html="$(curl -fsSL --max-time 30 "https://languagetool.org/download/")" || return 1
  else
    html="$(wget -qO- --timeout=30 "https://languagetool.org/download/")" || return 1
  fi
  version="$(printf '%s\n' "$html" \
    | grep -oE 'LanguageTool-[0-9]+(\.[0-9]+)*[a-z]?\.zip' \
    | sed -e 's/^LanguageTool-//' -e 's/\.zip$//' \
    | sort -V | tail -n 1)"
  [[ -n "$version" ]] || return 1
  printf '%s\n' "$version"
}

installed_vale_version() {
  [[ -x "$BINDIR/vale" ]] || return 1
  "$BINDIR/vale" --version 2>/dev/null | awk '{print $NF}'
}

installed_harper_version() {
  [[ -x "$BINDIR/harper-cli" ]] || return 1
  "$BINDIR/harper-cli" --version 2>/dev/null | awk '{print $NF}'
}

installed_lt_version() {
  [[ -x "$BINDIR/languagetool-commandline" ]] || return 1
  [[ -f "$LT_HOME/languagetool-commandline.jar" ]] || return 1
  [[ -f "$LT_HOME/.version" ]] || return 1
  cat "$LT_HOME/.version"
}

lt_help_works() { # COMMAND...
  local output
  # LanguageTool's CLI exits non-zero for --help, so inspect the output
  # instead of the exit status. The usage text proves the JAR loaded.
  output="$("$@" --help 2>&1 || true)"
  [[ "$output" == *Usage* || "$output" == *usage* ]]
}

# ---------------------------------------------------------------- Vale

install_vale() {
  local version="$1"
  local tag="v$version" asset checksums url

  if [[ "$ARCH" == "amd64" ]]; then
    asset="vale_${version}_Linux_64-bit.tar.gz"
  else
    asset="vale_${version}_Linux_arm64.tar.gz"
  fi
  checksums="vale_${version}_checksums.txt"
  url="https://github.com/$REPO_VALE/releases/download/$tag/$asset"

  download "$url" "$TMPDIR_INSTALL/$asset"
  log "Verifying checksum"
  download "https://github.com/$REPO_VALE/releases/download/$tag/$checksums" \
    "$TMPDIR_INSTALL/$checksums"
  if ! (cd "$TMPDIR_INSTALL" && grep -F "  $asset" "$checksums" | sha256sum -c -); then
    die "Checksum verification failed for $asset — download may be corrupt."
  fi

  tar -xzf "$TMPDIR_INSTALL/$asset" -C "$TMPDIR_INSTALL" vale
  install -m 0755 "$TMPDIR_INSTALL/vale" "$BINDIR/vale"

  if ! "$BINDIR/vale" --version >/dev/null 2>&1; then
    die "Vale installed but does not run (check glibc/architecture compatibility)."
  fi
  log "Vale $("$BINDIR/vale" --version | awk '{print $NF}') installed at $BINDIR/vale"
}

# ---------------------------------------------------------------- Harper

harper_asset() { # VARIANT (gnu|musl)
  local triple
  case "$ARCH" in
    amd64) triple="x86_64" ;;
    arm64) triple="aarch64" ;;
  esac
  printf 'harper-cli-%s-unknown-linux-%s.tar.gz\n' "$triple" "$1"
}

install_harper_binary() { # VERSION VARIANT
  local version="$1" variant="$2" asset url
  asset="$(harper_asset "$variant")"
  url="https://github.com/$REPO_HARPER/releases/download/v$version/$asset"

  download "$url" "$TMPDIR_INSTALL/$asset"
  tar -xzf "$TMPDIR_INSTALL/$asset" -C "$TMPDIR_INSTALL" harper-cli
  install -m 0755 "$TMPDIR_INSTALL/harper-cli" "$BINDIR/harper-cli"
}

install_harper() {
  local version="$1"

  if ((HARPER_FROM_SOURCE)); then
    log "Building harper-cli $version from source (this can take several minutes)"
    local root="$TMPDIR_INSTALL/cargo-root"
    cargo install --locked --quiet \
      --git "https://github.com/$REPO_HARPER" \
      --root "$root" harper-cli
    install -m 0755 "$root/bin/harper-cli" "$BINDIR/harper-cli"
  else
    # Ubuntu uses glibc; fall back to the static musl build if the GNU one
    # cannot execute (older glibc, unusual container, etc.).
    install_harper_binary "$version" gnu
    if ! "$BINDIR/harper-cli" --version >/dev/null 2>&1; then
      warn "GNU build failed to run; trying the static musl build."
      install_harper_binary "$version" musl
    fi
  fi

  if ! "$BINDIR/harper-cli" --version >/dev/null 2>&1; then
    die "harper-cli installed but does not run."
  fi
  log "harper-cli $("$BINDIR/harper-cli" --version | awk '{print $NF}') installed at $BINDIR/harper-cli"
}

# ---------------------------------------------------------------- LanguageTool

install_languagetool() { # VERSION
  local version="$1"
  local zip="LanguageTool-$version.zip"
  local url="https://languagetool.org/download/$zip"
  local staged unpacked root jar candidate wrapper

  mkdir -p -- "$(dirname -- "$LT_HOME")" \
    || die "Cannot create the parent directory of $LT_HOME."
  staged="$(mktemp -d "$(dirname -- "$LT_HOME")/.languagetool.install.XXXXXX")" \
    || die "Cannot create a staging directory next to $LT_HOME."
  LT_STAGE="$staged"

  log "Downloading LanguageTool $version (about 250 MB)"
  download "$url" "$staged/$zip"

  # LanguageTool publishes no checksum file, so at least verify the archive
  # structure before extracting it.
  log "Verifying LanguageTool archive"
  unzip -tq "$staged/$zip" >/dev/null \
    || die "LanguageTool archive failed its integrity check."

  unpacked="$staged/unpacked"
  mkdir -p -- "$unpacked"
  unzip -q "$staged/$zip" -d "$unpacked" \
    || die "Could not extract $zip."
  rm -f -- "$staged/$zip"

  root=""
  if [[ -d "$unpacked/LanguageTool-$version" ]]; then
    root="$unpacked/LanguageTool-$version"
  else
    for candidate in "$unpacked"/LanguageTool-*; do
      if [[ -d "$candidate" ]]; then
        root="$candidate"
        break
      fi
    done
  fi
  [[ -n "$root" ]] || root="$unpacked"

  jar="$root/languagetool-commandline.jar"
  if [[ ! -f "$jar" ]]; then
    for candidate in "$root"/*/languagetool-commandline.jar; do
      if [[ -f "$candidate" ]]; then
        jar="$candidate"
        root="$(dirname -- "$candidate")"
        break
      fi
    done
  fi
  [[ -f "$jar" ]] \
    || die "The LanguageTool archive does not contain languagetool-commandline.jar."

  log "Checking that LanguageTool starts"
  lt_help_works "$JAVA_BIN" -jar "$jar" \
    || die "LanguageTool does not start with $("$JAVA_BIN" -version 2>&1 | head -n 1)."

  printf '%s\n' "$version" > "$root/.version"

  wrapper="$staged/languagetool-commandline"
  cat > "$wrapper" <<EOF
#!/usr/bin/env bash
exec $(printf '%q' "$JAVA_BIN") -jar $(printf '%q' "$LT_HOME/languagetool-commandline.jar") "\$@"
EOF
  install -m 0755 "$wrapper" "$BINDIR/languagetool-commandline"

  # Stage next to LT_HOME so this final swap stays on one filesystem.
  rm -rf -- "$LT_HOME"
  mv -- "$root" "$LT_HOME"

  rm -rf -- "$LT_STAGE"
  LT_STAGE=""

  if ! lt_help_works "$BINDIR/languagetool-commandline"; then
    die "LanguageTool installed but does not run."
  fi
  log "LanguageTool $version installed at $LT_HOME"
  log "Command-line wrapper: $BINDIR/languagetool-commandline"
}

# ---------------------------------------------------------------- main

log "Install directory: $BINDIR"
if ((DO_LT)); then
  log "LanguageTool directory: $LT_HOME"
fi

if ((DO_VALE)); then
  if [[ "$VALE_VERSION" == "latest" ]]; then
    tag="$(resolve_latest_tag "$REPO_VALE")" \
      || die "Could not resolve the latest Vale release (network/GitHub issue)."
    VALE_VERSION="$(normalize_version "$tag")" \
      || die "Unexpected Vale release tag: $tag"
  else
    VALE_VERSION="$(normalize_version "$VALE_VERSION")" \
      || die "Invalid Vale version: $VALE_VERSION"
  fi

  current="$(installed_vale_version || true)"
  if ((!FORCE)) && [[ "$current" == "$VALE_VERSION" ]]; then
    log "Vale $VALE_VERSION already installed; skipping (use --force to reinstall)."
  else
    install_vale "$VALE_VERSION"
  fi
fi

if ((DO_HARPER)); then
  if [[ "$HARPER_VERSION" == "latest" ]]; then
    tag="$(resolve_latest_tag "$REPO_HARPER")" \
      || die "Could not resolve the latest Harper release (network/GitHub issue)."
    HARPER_VERSION="$(normalize_version "$tag")" \
      || die "Unexpected Harper release tag: $tag"
  else
    HARPER_VERSION="$(normalize_version "$HARPER_VERSION")" \
      || die "Invalid Harper version: $HARPER_VERSION"
  fi

  current="$(installed_harper_version || true)"
  if ((!FORCE)) && [[ "$current" == "$HARPER_VERSION" ]]; then
    log "harper-cli $HARPER_VERSION already installed; skipping (use --force to reinstall)."
  else
    install_harper "$HARPER_VERSION"
  fi
fi

if ((DO_LT)); then
  if [[ "$LT_VERSION" == "latest" ]]; then
    tag="$(resolve_latest_lt_version)" \
      || die "Could not resolve the latest LanguageTool release (network issue)."
    LT_VERSION="$(normalize_lt_version "$tag")" \
      || die "Unexpected LanguageTool release version: $tag"
  else
    LT_VERSION="$(normalize_lt_version "$LT_VERSION")" \
      || die "Invalid LanguageTool version: $LT_VERSION"
  fi

  current="$(installed_lt_version || true)"
  if ((!FORCE)) && [[ "$current" == "$LT_VERSION" ]]; then
    log "LanguageTool $LT_VERSION already installed; skipping (use --force to reinstall)."
  else
    install_languagetool "$LT_VERSION"
  fi
fi

if ((RUN_SYNC)); then
  if [[ ! -f "$SCRIPT_DIR/.vale.ini" ]]; then
    warn "No .vale.ini in $SCRIPT_DIR; skipping 'vale sync'."
  elif ! "$BINDIR/vale" --version >/dev/null 2>&1; then
    warn "Vale is not installed in $BINDIR; skipping 'vale sync'."
  else
    log "Syncing Vale style packages"
    ( cd "$SCRIPT_DIR" && "$BINDIR/vale" sync )
  fi
fi

# ---------------------------------------------------------------- summary

echo
log "Installed:"
if [[ -x "$BINDIR/vale" ]]; then
  printf '    %s\n' "$("$BINDIR/vale" --version)"
fi
if [[ -x "$BINDIR/harper-cli" ]]; then
  printf '    %s\n' "$("$BINDIR/harper-cli" --version)"
fi
if [[ -x "$BINDIR/languagetool-commandline" && -f "$LT_HOME/.version" ]]; then
  if [[ -n "${JAVA_BIN:-}" ]]; then
    printf '    LanguageTool %s (Java: %s)\n' \
      "$(cat "$LT_HOME/.version")" \
      "$("$JAVA_BIN" -version 2>&1 | head -n 1)"
  else
    printf '    LanguageTool %s\n' "$(cat "$LT_HOME/.version")"
  fi
fi

case ":$PATH:" in
  *":$BINDIR:"*) ;;
  *)
    warn "$BINDIR is not on your PATH."
    printf '    Add this to ~/.bashrc:\n\nexport PATH="%s:$PATH"\n\n' "$BINDIR"
    ;;
esac

if [[ ! -d "$SCRIPT_DIR/.vale/styles/Microsoft" && -f "$SCRIPT_DIR/.vale.ini" ]]; then
  printf 'Next: download the Microsoft style package with:\n    cd %q && vale sync\n' "$SCRIPT_DIR"
fi
printf 'Then run: ./proofread.sh --changed\n'
