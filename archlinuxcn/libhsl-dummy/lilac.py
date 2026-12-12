#!/usr/bin/env python3

from lilaclib import *

def _get(url):
  r = s.get(url)
  r.raise_for_status()
  return r.text

def pre_build():
  pkgver, jll_commit = (x.strip() for x in _G.newver.split('@'))
  # Find the Yggdrasil recipe the JLL was built from ...
  readme = _get(f'https://raw.githubusercontent.com/JuliaBinaryWrappers/HSL_jll.jl/{jll_commit}/README.md')
  m = re.search(r'https://github\.com/JuliaPackaging/Yggdrasil/blob/([0-9a-f]+)/H/HSL/build_tarballs\.jl', readme)
  if not m:
    raise Exception('Yggdrasil commit not found in JLL README')
  ygg_commit = m[1]
  # ... and the source commit used by that recipe.
  recipe = _get(f'https://raw.githubusercontent.com/JuliaPackaging/Yggdrasil/{ygg_commit}/H/HSL/build_tarballs.jl')
  m = re.search(r'GitSource\(\s*"https://github\.com/ralna/libHSL(?:\.git)?",\s*"([0-9a-f]{40})"', recipe)
  if not m:
    raise Exception('Source commit not found in build_tarballs.jl')
  src_commit = m[1]
  for line in edit_file('PKGBUILD'):
    if line.startswith('_commit='):
      line = f'_commit={src_commit}'
    print(line)
  update_pkgver_and_pkgrel(pkgver)
