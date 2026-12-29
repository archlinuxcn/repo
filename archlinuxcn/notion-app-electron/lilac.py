#!/usr/bin/env python3

import os
import tempfile

import pyalpm

from lilaclib import *

# Inserted into prepare() after patch-notion.py.
# Electron sets app.isPackaged only when its binary is not named "electron",
# so it is false under system Electron. Notion then takes its development
# code paths, e.g. loading the tray, window and about icons from
# builds/assets/images (which does not exist) and enabling DevTools.
# The official Flatpak runs with isPackaged true, so make it true everywhere.
# (The auto-updater stays off: Notion disables it on Linux outside Flatpak.)
# This is done in the JS instead of with ELECTRON_FORCE_IS_PACKAGED so that
# the variable does not leak into processes started by Notion.
_IS_PACKAGED_PATCH = r'''
	# archlinuxcn: treat the app as packaged under system Electron.
	python - "$srcdir/asar_patched" <<'PY'
import re, sys
from pathlib import Path
pat = re.compile(r'(?<![\w$.])[A-Za-z_$][\w$]*\.app\.isPackaged(?![\w$])')
count = 0
for entry in Path(sys.argv[1], ".webpack/main").glob("*.js"):
    text, n = pat.subn("!0", entry.read_text())
    if ".app.isPackaged" in text:
        sys.exit(f"{entry.name}: unhandled app.isPackaged use. Check the patch.")
    if n:
        entry.write_text(text)
        count += n
if count == 0:
    sys.exit("No app.isPackaged use found. Check the patch.")
print(f"Replaced {count} app.isPackaged use(s)")
PY
'''.strip('\n')

def patch_is_packaged():
  anchor = 'python "$srcdir/patch-notion.py" "$srcdir/asar_patched"'
  inserted = False
  for line in edit_file('PKGBUILD'):
    print(line)
    if not inserted and anchor in line:
      print(_IS_PACKAGED_PATCH)
      inserted = True
  if not inserted:
    raise Exception('patch-notion.py call not found in PKGBUILD')

def pre_build():
  oldver, oldrel = get_pkgver_and_pkgrel()
  aur_pre_build(maintainers=['AsukaMinato', 'mateushonorato'])

  # The AUR PKGBUILD pins Notion's OSTree commits, which Notion prunes
  # once a newer release is out. Repin to the current signed commits
  # with upstream's own helper.
  with tempfile.TemporaryDirectory() as tmp:
    gnupghome = os.path.join(tmp, 'gnupg')
    os.mkdir(gnupghome, 0o700)
    env = dict(os.environ,
               XDG_CACHE_HOME=os.path.join(tmp, 'cache'),
               GNUPGHOME=gnupghome)
    run_cmd(['bash', 'update.sh'], env=env)
  if os.path.exists('.SRCINFO'):
    os.unlink('.SRCINFO')
  patch_is_packaged()

  # update.sh resets pkgrel to 1 when it changes the AUR pkgver.
  # Make sure a rebuild of the same version still gets a newer pkgrel.
  newver, newrel = get_pkgver_and_pkgrel()
  if (oldrel is not None and newver == oldver and
      pyalpm.vercmp(f'1-{newrel}', f'1-{oldrel}') <= 0):
    update_pkgrel(int(str(oldrel).split('.')[0]) + 1)
