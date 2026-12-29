#!/usr/bin/env python3

from types import SimpleNamespace

from lilaclib import *

g = SimpleNamespace()

def pre_build():
  # The pkgbase is dotnet-core but the lookup only works with package names
  g.files = download_official_pkgbuild('dotnet-sdk')

  for line in edit_file('PKGBUILD'):
    if line.startswith('arch='):
      line = 'arch=(aarch64 x86_64)'
    # The build uses the ID in /etc/os-release in the file names,
    # which is archarm instead of arch on Arch Linux ARM.
    line = line.replace('arch-*', 'arch*-*')
    print(line)

def post_build():
  git_add_files([f for f in g.files if not f.startswith(".")])
  git_commit()
