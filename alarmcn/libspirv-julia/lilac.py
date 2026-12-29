#!/usr/bin/env python3

from lilaclib import *

_ygg = 'JuliaPackaging/Yggdrasil'
_recipe_dir = 'S/SPIRV_LLVM_Backend'

def _get(url):
  r = s.get(url)
  r.raise_for_status()
  return r.text

def _llvm_tag():
  # Build against the same LLVM source as llvm-julia-git
  vals = {}
  with open('../llvm-julia-git/PKGBUILD') as f:
    for line in f:
      m = re.match(r'(pkgver|_archcn_rel)=(\S+)', line)
      if m:
        vals[m[1]] = m[2]
  return f"{vals['pkgver']}-{vals['_archcn_rel']}"

def pre_build():
  pkgver, jll_commit = (x.strip() for x in _G.newver.split('@'))
  readme = _get(f'https://raw.githubusercontent.com/JuliaBinaryWrappers/SPIRV_LLVM_Backend_jll.jl/{jll_commit}/README.md')
  m = re.search(rf'https://github\.com/{_ygg}/blob/([0-9a-f]+)/{_recipe_dir}/build_tarballs\.jl', readme)
  if not m:
    raise Exception('Yggdrasil commit not found in JLL README')
  vals = {
    '_ygg_commit': m[1],
    '_llvm_tag': _llvm_tag(),
  }
  for line in edit_file('PKGBUILD'):
    name = line.split('=', 1)[0]
    if name in vals and '=' in line:
      line = f'{name}={vals[name]}'
    print(line)
  update_pkgver_and_pkgrel(pkgver, updpkgsums=True)
