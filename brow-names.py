#!/usr/bin/env python3
# Copyright 2026 brow authors. Licensed under GPL-3.0.
"""brow: puts brow's name in Chromium's and Helium's text (and translations).

Reuses Helium's own name-swap tool (helium-chromium/utils/name_substitution.py),
with brow's rules:
  Chrome / Chromium / Google Chrome / Helium  ->  brow
except names that must stay as they are: Helium's real servers ("Helium
services", "Helium servers", "Helium push server", "Helium Partner"), copyright
holders ("The Chromium Authors", "The Helium Authors"), "Chromium open source
project", "Chrome Web Store", "Chrome Root Program", "Chrome Remote Desktop",
"Chrome OS". chrome:// addresses are left alone.

  ./brow-names.py sub     rename (keeps a backup of every changed file)
  ./brow-names.py unsub   put the original text back

Run `unsub` before changing any patch that touches .grd/.grdp/.xtb files
(quilt push/pop/refresh), then `sub` again: otherwise the patch would
swallow the renaming.
"""

import multiprocessing
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SRC = ROOT / 'build' / 'src'
BACKUP = ROOT / 'build' / 'brow_namesubs.tar.gz'

sys.path.insert(0, str(ROOT / 'helium-chromium' / 'utils'))
import name_substitution as tool  # noqa: E402
import name_substitution_utils as util  # noqa: E402

KEEP = '_unreplace'
RULES = [
    # Names that stay.
    (r'(\w+) Root Program', r'\1' + KEEP + ' Root Program'),
    (r'(\w+) Web( S|s)tore', r'\1' + KEEP + r' Web\2tore'),
    (r'(\w+) Remote Desktop', r'\1' + KEEP + ' Remote Desktop'),
    (r'(Chrome|Chromium) OS\b', r'\1' + KEEP + ' OS'),
    (r'(Chrome|Chromium|Helium) Authors', r'\1' + KEEP + ' Authors'),
    (r'(Chromium) (open source|project)', r'\1' + KEEP + r' \2'),
    (r'Helium (?=[Ss]ervices|[Ss]ervers|push server|Partner)',
     'Helium' + KEEP + ' '),
    # brow.
    (r'(?:Google )?Chrom(e|ium)(?!\w)', 'brow'),
    (r'Helium(?!\w)', 'brow'),
    # Clean-up.
    (KEEP, ''),
]


def sanity():
    for source, expected in [
        ('Chromium has locked the profile', 'brow has locked the profile'),
        ('Google Chrome', 'brow'),
        ('When on, Helium will offer', 'When on, brow will offer'),
        ("Helium's analysis", "brow's analysis"),
        ('Open Helium services', 'Open Helium services'),
        ('the Helium push server', 'the Helium push server'),
        ('Chrome Web Store', 'Chrome Web Store'),
        ('The Chromium Authors', 'The Chromium Authors'),
        ('the Chromium open source project', 'the Chromium open source project'),
        ('chrome://settings', 'chrome://settings'),
    ]:
        result, _ = util.replace_text(source)
        assert result == expected, f'{source!r} -> {result!r}, wanted {expected!r}'


def drop_added_headers():
    """The rewrite puts an <?xml ...?> line on top of every file it touches.
    Take it off again where the original had none: some of Helium's own
    tools (the setup page's string builder) can't read it."""
    import tarfile
    header = "<?xml version='1.0' encoding='utf-8'?>\n"
    with tarfile.open(BACKUP) as tar:
        for member in tar:
            if not member.isfile():
                continue
            original = tar.extractfile(member).read(5)
            if original.startswith(b'<?xml'):
                continue
            path = SRC / member.name
            text = path.read_text(encoding='utf-8')
            if text.startswith(header):
                path.write_text(text[len(header):], encoding='utf-8')


def main():
    if len(sys.argv) != 2 or sys.argv[1] not in ('sub', 'unsub'):
        print(__doc__.split('\n\n')[-2], file=sys.stderr)
        sys.exit(2)
    util.REPLACEMENT_REGEXES = [(re.compile(a), b) for a, b in RULES]
    sanity()
    # The tool's helper processes must inherit brow's rules: on macOS they
    # would otherwise start fresh and use Helium's (Chromium -> Helium).
    multiprocessing.set_start_method('fork')
    if sys.argv[1] == 'sub':
        if BACKUP.exists():
            sys.exit(f'Already renamed (backup {BACKUP} exists).')
        tool.do_substitution(SRC, BACKUP, None, False)
        drop_added_headers()
    else:
        if not BACKUP.exists():
            sys.exit('Nothing to undo (no backup).')
        tool.do_unsubstitution(SRC, BACKUP)
        print('Original text restored.')


if __name__ == '__main__':
    main()
