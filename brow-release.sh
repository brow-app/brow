#!/usr/bin/env bash
# brow: an optimised release build, for daily use.
#
# Builds into build/src/out/Release, next to the developer build
# (out/Default), and never touches the developer build. While it builds, the
# leftover Google addresses in the sources are dead ones (brow-domains.py);
# they're put back when it ends or is stopped. Don't edit sources, use quilt or
# make a developer build meanwhile.
# (Helium's own build.sh starts by deleting build/src/out: don't use it.)
#
#   ./brow-release.sh configure   write the settings (gn gen)
#   ./brow-release.sh build [-j N] build brow.app (hours)
#   ./brow-release.sh package     sign it for this Mac and make a .dmg
#   ./brow-release.sh             all three
set -euo pipefail

_root_dir="$(dirname "$(greadlink -f "$0")")"
source "$_root_dir/devutils/shared.sh"
_out_dir="$_src_dir/out/Release"
_app="$_out_dir/brow.app"

brow_configure() {
  # Helium's release settings (official build, speed-tuning profile), and:
  write_gn_args arm64 release
  # brow: no debug symbols (faster, smaller; crash dumps stay local anyway).
  # (Chromium sizes the number of parallel links by memory by itself.)
  sed -i '' 's/^symbol_level=1$/symbol_level=0/' "$_out_dir/args.gn"
  gn_gen
}

# One at a time: a second start would overwrite the backup of the sources.
brow_only_one() {
  local running="$_root_dir/build/brow-release.pid" other
  if (set -C; echo $$ > "$running") 2>/dev/null; then return 0; fi
  other="$(cat "$running" 2>/dev/null || true)"
  if ps -o command= -p "${other:-0}" 2>/dev/null | grep -q brow-release; then
    echo "brow: a release build is running already (process $other)." \
      "Nothing was started." >&2
    return 1
  fi
  # Left behind by a build that was cut off.
  rm -f "$running"
  (set -C; echo $$ > "$running") 2>/dev/null
}

brow_build() {
  brow_only_one || return 1
  trap 'python3 "$_root_dir/brow-domains.py" unsub; rm -f "$_root_dir/build/brow-release.pid"' EXIT
  trap 'exit 130' INT TERM HUP
  python3 "$_root_dir/brow-domains.py" sub || return 1
  cd "$_src_dir"
  SISO_PATH="${SISO_PATH:-$_siso_path}" \
    python3 "$_depot_tools_dir/autoninja.py" -C "$_out_dir" chrome "$@" \
    || return 1
  brow_check_addresses
}

# Stops if the addresses in the finished app are still alive.
brow_check_addresses() {
  local framework dead alive
  framework="$(find "$_app/Contents/Frameworks" -type f -name 'brow Framework' | head -1)"
  dead="$(strings -a "$framework" | grep -c 'qjz9zk' || true)"
  alive="$(strings -a "$framework" | grep -c 'googleapis\.com' || true)"
  echo "brow: $dead dead addresses in the app, $alive googleapis.com ones left"
  if [ "$dead" -lt 100 ]; then
    echo "brow: the Google addresses weren't replaced" >&2
    return 1
  fi
  # These only stand in files that get dead addresses: if one is still there,
  # old pieces were left in the app.
  local address
  for address in optimizationguide-pa footprints-pa memex-pa safesearch \
    webpermissionpredictions confection.pa cryptauthvault; do
    if strings -a "$framework" | grep -F "$address.googleapis.com" >/dev/null
    then
      echo "brow: $address.googleapis.com is still in the app" >&2
      return 1
    fi
  done
}

brow_package() {
  cd "$_src_dir"
  # Apple Intelligence (Swift) is a library of its own, not part of the build's
  # own bundle.
  local ai="$_app/../libbrow_apple_intelligence.dylib"
  if [ ! -f "$ai" ]; then
    echo "brow: libbrow_apple_intelligence.dylib wasn't built" >&2
    return 1
  fi
  cp "$ai" "$_app/Contents/Frameworks/"
  # Signed for this Mac only (no Apple developer account).
  codesign --force --deep --sign - "$_app"
  local version dmg
  # brow's own version, e.g. brow-0.2.3.1.dmg.
  version="$(sed -n 's/^#define HELIUM_PRODUCT_VERSION "\(.*\)"$/\1/p' \
    "$_src_dir/base/version_info/version_info_values.h.version")"
  dmg="$_root_dir/build/brow-${version}.dmg"
  rm -f "$dmg"
  # APFS, not HFS (Chromium's pkg-dmg): on HFS macOS's protected
  # com.apple.provenance tag turns into FinderInfo, which breaks the signature
  # ("brow is damaged and can't be opened").
  local stage
  stage="$(mktemp -d)"
  ditto "$_app" "$stage/brow.app"
  ln -s /Applications "$stage/Applications"
  # Clears brow's data, for whoever wants to begin again with this version.
  ditto "$_root_dir/resources/brow-assets/Start Fresh.command" \
    "$stage/Start Fresh.command"
  hdiutil create -quiet -volname brow -srcfolder "$stage" -fs APFS \
    -format ULMO "$dmg"
  rm -rf "$stage"
  echo "brow: $dmg"
  # Goes into the release notes, so people can check their download.
  local sum notes
  sum="$(shasum -a 256 "$dmg" | cut -d' ' -f1)"
  echo "brow: SHA-256 $sum"
  notes="$_root_dir/build/release-notes-${version}.md"
  if [ -f "$notes" ]; then
    sed -i '' "s/^\`SHA-256: .*\`\$/\`SHA-256: $sum\`/" "$notes"
  fi
}

case "${1:-all}" in
  configure) brow_configure ;;
  build) shift; brow_build "$@" ;;
  package) brow_package ;;
  all) brow_configure && brow_build && brow_package ;;
  *) sed -n 2,15p "$0" >&2; exit 2 ;;
esac
