#!/usr/bin/env python3

import posixpath

from lilaclib import *

_ygg = 'JuliaPackaging/Yggdrasil'
_recipe_dir = 'P/pocl/pocl_standalone'

def _get(url):
  r = s.get(url)
  r.raise_for_status()
  return r.text

def _get_json(url):
  r = s.get(url)
  r.raise_for_status()
  return r.json()

def _contents(path, ref):
  return _get_json(f'https://api.github.com/repos/{_ygg}/contents/{path}?ref={ref}')

def _resolve_dir(path, ref):
  # `pocl_standalone/bundled` is a symlink to `../pocl_next/bundled`
  info = _contents(path, ref)
  if isinstance(info, dict) and info.get('type') == 'symlink':
    return posixpath.normpath(posixpath.join(posixpath.dirname(path), info['target']))
  return path

def _list_patches(path, ref):
  return sorted(x['name'] for x in _contents(path, ref)
                if x['type'] == 'file' and x['name'].endswith('.patch'))

def _git_rev(readme, repo):
  m = re.search(rf'git repository: https://github\.com/{re.escape(repo)}(?:\.git)? \(revision: `([0-9a-f]{{40}})`\)', readme)
  if not m:
    raise Exception(f'Revision for {repo} not found in JLL README')
  return m[1]

def pre_build():
  pkgver, jll_commit = (x.strip() for x in _G.newver.split('@'))
  readme = _get(f'https://raw.githubusercontent.com/JuliaBinaryWrappers/pocl_standalone_jll.jl/{jll_commit}/README.md')
  m = re.search(rf'https://github\.com/{_ygg}/blob/([0-9a-f]+)/{_recipe_dir}/build_tarballs\.jl', readme)
  if not m:
    raise Exception('Yggdrasil commit not found in JLL README')
  ygg_commit = m[1]
  pocl_commit = _git_rev(readme, 'pocl/pocl')

  recipe = _get(f'https://raw.githubusercontent.com/{_ygg}/{ygg_commit}/{_recipe_dir}/build_tarballs.jl')
  if 'spirv32' in recipe:
    raise Exception('Recipe uses the spirv32 patch series, PKGBUILD needs updating')

  patchdir = _resolve_dir(f'{_recipe_dir}/bundled', ygg_commit) + '/patches'
  patches = _list_patches(f'{patchdir}/pocl', ygg_commit)

  vals = {
    '_ygg_commit': ygg_commit,
    '_pocl_commit': pocl_commit,
    '_ygg_patchdir': patchdir,
  }
  arrays = {'_patches': patches}
  in_array = None
  for line in edit_file('PKGBUILD'):
    if in_array is not None:
      if line == ')':
        for p in arrays[in_array]:
          print(f'  {p}')
        print(line)
        in_array = None
      continue
    name = line.split('=', 1)[0]
    if name in vals and '=' in line:
      line = f'{name}={vals[name]}'
    elif line.endswith('=(') and line[:-2] in arrays:
      in_array = line[:-2]
    print(line)
  update_pkgver_and_pkgrel(pkgver, updpkgsums=True)
