#!/usr/bin/env python3
# Copyright 2026 The brow Authors
# You can use, redistribute, and/or modify this source code under
# the terms of the GPL-3.0 license that can be found in the LICENSE file.
"""
Turns leftover Google (and similar) addresses in the sources into dead ones,
with ungoogled-chromium's rules and list of files (helium-chromium/
domain_regex.list, domain_substitution.list).

  brow-domains.py sub     back the files up, then change them
  brow-domains.py unsub   put them back exactly (contents, times, permissions)
  brow-domains.py status  prints "on" or "off"

Same outcome as Helium's utils/domain_substitution.py, but the backup is
complete before the first file changes, so it can be stopped at any moment and
undone, and scripts stay executable. ./brow-release.sh does both by itself:
patches can only be worked on while it's off.
"""

import multiprocessing
import os
import sys
import time
import zipfile
import zlib
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'build' / 'src'
LISTS = ROOT / 'helium-chromium'
BACKUP = ROOT / 'build' / 'brow_domains.zip'
# When the release build first got dead addresses (nanoseconds).
SINCE = ROOT / 'build' / 'brow_domains.since'
SECOND = 10**9

sys.path.insert(0, str(LISTS / 'utils'))
from domain_substitution import DomainRegexList, TREE_ENCODINGS  # noqa: E402

RULES = DomainRegexList(LISTS / 'domain_regex.list').regex_pairs


def substitute(original):
    """The changed contents, or None if there is nothing to change."""
    for encoding in TREE_ENCODINGS:
        try:
            text = original.decode(encoding)
            break
        except UnicodeDecodeError:
            continue
    count = 0
    for rule in RULES:
        text, found = rule.pattern.subn(rule.replacement, text)
        count += found
    return text.encode(encoding) if count else None


def look(name):
    path = SRC / name
    if path.is_symlink() or not path.is_file():
        return name, None, None
    original = path.read_bytes()
    return name, original, substitute(original)


def write(path, data, mode, times):
    """Replaces the file in one go."""
    temporary = path.with_name(path.name + '.brow-tmp')
    temporary.write_bytes(data)
    temporary.chmod(mode)
    os.utime(temporary, ns=times)
    temporary.replace(path)


def since():
    """The changed files' time.

    The build only looks at files that are newer than what it made of them, so
    they must be newer than anything built with the live addresses. It stays the
    same from then on, or every build would start from scratch.
    """
    if not SINCE.exists():
        SINCE.write_text(str(time.time_ns()))
    return int(SINCE.read_text())


def pool():
    return multiprocessing.get_context('fork').Pool(
        max(1, (os.cpu_count() or 2) - 2))


def sub():
    if BACKUP.exists():
        # Stopped halfway, or on already: start from the originals.
        unsub()
    names = [
        name for name in (LISTS / 'domain_substitution.list').read_text().
        splitlines() if name
    ]
    with pool() as workers:
        found = workers.map(look, names, chunksize=64)
    skipped = [name for name, original, _ in found if original is None]
    changes = [(name, original, new) for name, original, new in found
               if new is not None]
    unfinished = BACKUP.with_suffix('.tmp')
    with zipfile.ZipFile(unfinished, 'w', zipfile.ZIP_DEFLATED,
                         compresslevel=1) as backup:
        for name, original, new in changes:
            stats = (SRC / name).stat()
            info = zipfile.ZipInfo(name)
            info.compress_type = zipfile.ZIP_DEFLATED
            info.comment = (f'{stats.st_mode & 0o7777} {stats.st_atime_ns} '
                            f'{stats.st_mtime_ns} {zlib.crc32(new)}').encode()
            backup.writestr(info, original)
    unfinished.replace(BACKUP)
    earliest = since()
    for name, _, new in changes:
        stats = (SRC / name).stat()
        write(SRC / name, new, stats.st_mode & 0o7777,
              (stats.st_atime_ns + SECOND,
               max(stats.st_mtime_ns + SECOND, earliest)))
    print(f'brow: dead addresses on, {len(changes)} files changed')
    if skipped:
        print(f'brow: {len(skipped)} files on the list were skipped:',
              *skipped[:10])


def unsub():
    if not BACKUP.exists():
        print('brow: dead addresses are off already')
        return
    with zipfile.ZipFile(BACKUP) as backup:
        put_back = []
        edited = []
        for info in backup.infolist():
            path = SRC / info.filename
            mode, accessed, modified, changed = map(
                int, info.comment.decode().split())
            now = zlib.crc32(path.read_bytes()) if path.is_file() else None
            if now == changed:
                put_back.append((info, path, mode, (accessed, modified)))
            elif now != info.CRC:
                edited.append(info.filename)
        if edited:
            sys.exit('brow: these files were edited since, so nothing was put '
                     f'back (the originals are in {BACKUP}):\n  ' +
                     '\n  '.join(edited))
        for info, path, mode, times in put_back:
            write(path, backup.read(info), mode, times)
    BACKUP.unlink()
    print(f'brow: dead addresses off, {len(put_back)} files put back')


def main():
    command = sys.argv[1] if len(sys.argv) == 2 else ''
    if command == 'sub':
        sub()
    elif command == 'unsub':
        unsub()
    elif command == 'status':
        print('on' if BACKUP.exists() else 'off')
    else:
        sys.exit(__doc__.strip())


if __name__ == '__main__':
    main()
