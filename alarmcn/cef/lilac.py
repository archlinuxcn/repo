#!/usr/bin/env python3

from types import SimpleNamespace

from lilaclib import *

g = SimpleNamespace()

def pre_build():
  g.files = download_official_pkgbuild('cef')

  # lilac runs `makepkg -od --noprepare` (vcs_update) before building,
  # but pkgver() relies on prepare() having moved cef into the chromium tree.
  # The sources are pinned and upstream commits the resulting pkgver,
  # so just drop pkgver().
  in_pkgver = False
  for line in edit_file('PKGBUILD'):
    if line.startswith('pkgver()'):
      in_pkgver = True
    if in_pkgver:
      if line.startswith('}'):
        in_pkgver = False
      continue
    if line.startswith('arch='):
      line = 'arch=(aarch64 x86_64)'
    print(line)

def post_build():
  git_add_files([f for f in g.files if not f.startswith(".")])
  git_commit()
