#!/usr/bin/env bash
# Print the debug port of a project's own Chromium, starting it when needed.
# The first run makes the profile, with Bitwarden copied from the default
# profile and a window colour derived from the project's name.
#
# Usage: open.sh REPO_NAME
set -euo pipefail

name=${1:?usage: open.sh REPO_NAME}
profile="$HOME/.t3/chromium-profiles/$name"
source="$HOME/Library/Application Support/Chromium/Default"
bitwarden=nngceckbapebfimnlniiiahkandclblb
port_file="$profile/DevToolsActivePort"

# Chromium leaves the port file behind when it quits, and another browser can
# take the port, so compare the browser id on its second line as well.
running() {
  [ -s "$port_file" ] &&
    curl -sf -m 2 "http://127.0.0.1:$(sed -n 1p "$port_file")/json/version" |
    grep -qF "$(sed -n 2p "$port_file")"
}

if ! running; then
  mkdir -p "$profile/Default"
  if [ ! -d "$profile/bitwarden" ]; then
    version=$(ls "$source/Extensions/$bitwarden" | sort -V | tail -1)
    for data in "Local Extension Settings" "Managed Extension Settings"; do
      [ -d "$profile/Default/$data/$bitwarden" ] && continue
      mkdir -p "$profile/Default/$data"
      cp -R "$source/$data/$bitwarden" "$profile/Default/$data/"
    done
    cp -R "$source/Extensions/$bitwarden/$version" "$profile/bitwarden"
  fi
  [ -f "$profile/Default/Preferences" ] || python3 -I - "$name" >"$profile/Default/Preferences" <<'PY'
import colorsys, json, sys, zlib
hue = zlib.crc32(sys.argv[1].encode()) % 360 / 360
r, g, b = (round(c * 255) for c in colorsys.hls_to_rgb(hue, 0.5, 0.65))
argb = (0xFF << 24 | r << 16 | g << 8 | b) - (1 << 32)  # signed 32-bit
print(json.dumps({"browser": {"theme": {"user_color": argb}}}))
PY
  rm -f "$port_file"
  open -g -n -a Chromium --args --user-data-dir="$profile" \
    --remote-debugging-port=0 --load-extension="$profile/bitwarden"
  for _ in $(seq 40); do running && break; sleep 0.5; done
  running || {
    echo "open.sh: Chromium gave no debug port for $profile. It may already be open without one: quit it and retry." >&2
    exit 1
  }
fi
sed -n 1p "$port_file"
