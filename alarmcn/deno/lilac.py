#!/usr/bin/env python3

from types import SimpleNamespace

from lilaclib import *

g = SimpleNamespace()

def pre_build():
  g.files = download_official_pkgbuild('deno')

  for line in edit_file('PKGBUILD'):
    if line.startswith('arch='):
      line = 'arch=(aarch64 x86_64)'
    print(line)
    # V8's DEPS only has an x86_64 llvm-libclang package for linux,
    # which metagen can't load on aarch64. Use the system libclang instead.
    if line.strip() == "'use_system_libffi=true'":
      indent = line[:len(line) - len(line.lstrip())]
      print(indent + '\'v8_metagen_libclang_so="/usr/lib/libclang.so"\'')
      print(indent + '"v8_metagen_libclang_bindings_dir=\\"$(python -c \'import site; print(site.getsitepackages()[0])\')\\""')

def post_build():
  git_add_files([f for f in g.files if not f.startswith(".")])
  git_commit()
