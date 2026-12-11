#!/usr/bin/python3

import os

from lilaclib import *

# The official rustdesk PKGBUILD built for aarch64. It supports aarch64 but
# only lists x86_64 in arch.

def edit_line(line, hits):
  def hit(name):
    hits[name] = hits.get(name, 0) + 1

  if line.startswith('arch='):
    hit('arch')
    line = 'arch=(aarch64 x86_64)'
  return line

def check_hits(hits):
  expected = {'arch': 1}
  bad = {k: hits.get(k, 0) for k, n in expected.items() if hits.get(k, 0) != n}
  if bad:
    raise Exception(f'PKGBUILD edits did not apply as expected: {bad}')

def _rebuild_pkgrel(old_rel, official_rel):
  # Rebuilds of an unchanged official release are pkgrel 2.1, 2.2, ...
  # so the next official pkgrel is newer again.
  old_rel, official_rel = str(old_rel), str(official_rel)
  if old_rel == official_rel:
    return f'{official_rel}.1'
  if old_rel.startswith(official_rel + '.'):
    return f'{official_rel}.{int(old_rel.rsplit(".", 1)[1]) + 1}'
  return None

def pre_build():
  old_ver, old_rel = get_pkgver_and_pkgrel()

  download_official_pkgbuild('rustdesk')
  for f in ('LICENSE', 'REUSE.toml'):
    if os.path.exists(f):
      os.remove(f)

  hits = {}
  for line in edit_file('PKGBUILD'):
    print(edit_line(line, hits))
  check_hits(hits)

  ver, rel = get_pkgver_and_pkgrel()
  # Not triggered by a new official release (e.g. a manual rebuild)
  if _G.oldver is not None and _G.oldver == _G.newver and old_ver == ver:
    new_rel = _rebuild_pkgrel(old_rel, rel)
    if new_rel is not None:
      update_pkgrel(new_rel)
