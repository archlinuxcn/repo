#!/usr/bin/env python3

import os
import tempfile

import pyalpm

from lilaclib import *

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

  # update.sh resets pkgrel to 1 when it changes the AUR pkgver.
  # Make sure a rebuild of the same version still gets a newer pkgrel.
  newver, newrel = get_pkgver_and_pkgrel()
  if (oldrel is not None and newver == oldver and
      pyalpm.vercmp(f'1-{newrel}', f'1-{oldrel}') <= 0):
    update_pkgrel(int(str(oldrel).split('.')[0]) + 1)
