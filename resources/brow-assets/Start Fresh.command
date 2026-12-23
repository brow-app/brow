#!/bin/zsh
# Copyright 2026 The brow Authors
# You can use, redistribute, and/or modify this source code under
# the terms of the GPL-3.0 license that can be found in the LICENSE file.

# Clears what brow keeps on this Mac, so that it starts like new. Everything
# goes to the Trash, not away for good. Double-click it.

data="$HOME/Library/Application Support/local.brow.browser"
cache="$HOME/Library/Caches/local.brow.browser"
settings="local.brow.browser"

clear
print "Start fresh with brow"
print
if [[ ! -e "$data" && ! -e "$cache" ]]; then
  print "There is nothing to clear: brow keeps nothing on this Mac."
  exit 0
fi
print "This clears your spaces, tabs, folders, history, passwords, sign-ins,"
print "extensions and settings in brow. The app itself stays, and so do your"
print "downloaded files."
print
print "It all goes to the Trash. Want to keep your passwords? Export them first:"
print "brow > Settings > Passwords."
print
read "answer?Type yes to start fresh: "
if [[ "${answer:l}" != "yes" ]]; then
  print "Nothing was changed."
  exit 0
fi

# brow writes its data back when it quits, so it must not be open.
is_open() {
  ps -axo args= | grep -E "/brow\.app/Contents/MacOS/brow( |$)" |
    grep -v -e "--user-data-dir=" | grep -qv grep
}
while is_open; do
  read "answer?brow is open. Quit it (Command-Q), then press Return: "
done

put_away() {
  [[ -e "$1" ]] || return 0
  /usr/bin/trash "$1" 2>/dev/null && return 0
  # Before macOS 15 there is no such command.
  local old="$1 (old, $(date +%Y-%m-%d %H.%M.%S))"
  mv "$1" "$old" && print "Kept as: $old"
}
if put_away "$data" && put_away "$cache"; then
  defaults delete "$settings" >/dev/null 2>&1
  print
  print "Done. The next time you open brow it is like new."
else
  print
  print "Something couldn't be moved. Nothing was deleted."
  exit 1
fi
