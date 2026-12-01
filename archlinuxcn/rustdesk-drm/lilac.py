#!/usr/bin/python3

import hashlib
import os

from lilaclib import *

# The official rustdesk PKGBUILD with upstream's DRM/KMS capture backend
# (cargo features drm and drm-wake) for unattended Wayland access: the root
# service captures the scanout directly, so there is no portal consent prompt
# and the login screen works too. Upstream only ships it in a separately named
# package.

# libdrmtap, pinned to LIBDRMTAP_SHA_PINNED in rustdesk's build.py
_DRMTAP_COMMIT = '5936a7a88b94aa43516a3dd0eb509d2383f31e2d'

_GLOBALS = f'''# libdrmtap, pinned to LIBDRMTAP_SHA_PINNED in build.py
_drmtap_commit={_DRMTAP_COMMIT}
depends+=(libdrm libglvnd libva) # libdrmtap links libdrm/libva, dlopens libEGL/libGLESv2
makedepends+=(meson libdrm libglvnd libva)
source+=("git+https://github.com/rustdesk-org/libdrmtap.git#commit=$_drmtap_commit")
b2sums+=('SKIP')
case $CARCH in
  aarch64) _flarch=arm64 ;;
  *) _flarch=x64 ;;
esac

'''

# Fixes being proposed upstream (git format-patch of the PR branches):
# - tray-menu-wakeup.patch: tray "Open" waits up to 30s
#   (https://github.com/rustdesk/rustdesk/discussions/17124)
# - flutter-view-background.patch, desktop-multi-window-view-background.patch:
#   black window borders with Flutter >= 3.27
_PATCHES = ('tray-menu-wakeup.patch', 'flutter-view-background.patch')
_PLUGIN_PATCH = 'desktop-multi-window-view-background.patch'

_APPLY_PATCHES = ''.join(f'\n  patch -Np1 -i ../{p}' for p in _PATCHES)

_APPLY_PLUGIN_PATCH = f'''
  # desktop_multi_window is a git dependency, patch its pub cache checkout
  local _dmw=("$PUB_CACHE"/git/rustdesk_desktop_multi_window-*/)
  (( ${{#_dmw[@]}} == 1 ))
  patch -Np1 -d "${{_dmw[0]}}" -i "$srcdir/{_PLUGIN_PATCH}"'''

def _patch_sources():
  files = _PATCHES + (_PLUGIN_PATCH,)
  sums = []
  for f in files:
    with open(f, 'rb') as fd:
      sums.append(hashlib.blake2b(fd.read()).hexdigest())
  return (f'source+=({" ".join(files)})\n'
          f'b2sums+=({" ".join(repr(s) for s in sums)})\n')

_BUILD = '''
  # Fail if upstream moves LIBDRMTAP_SHA_PINNED; update _DRMTAP_COMMIT in lilac.py
  grep -qF "LIBDRMTAP_SHA_PINNED = '$_drmtap_commit'" $_pkgname/build.py
  # Same configuration as build.py build_libdrmtap_so(): no privileged helper, EGL required
  rm -rf build-drmtap
  # -Werror trips over makepkg's own -D_FORTIFY_SOURCE
  meson setup --prefix=/usr --buildtype=release -Dwerror=false \\
    -Dhelper=disabled -Degl=enabled libdrmtap build-drmtap
  meson compile -C build-drmtap drmtap:shared_library
'''

_PACKAGE = '''  # rustdesk dlopens /usr/lib/rustdesk/libdrmtap.so.0 by absolute path (drmtap_dl.rs)
  local _f _drmtap=()
  for _f in "$srcdir"/build-drmtap/libdrmtap.so.0.*; do
    # skip the soname symlinks and meson's .p directory
    if [[ -f $_f && ! -L $_f ]]; then
      _drmtap+=("$_f")
    fi
  done
  (( ${#_drmtap[@]} == 1 ))
  install -Dm755 "${_drmtap[0]}" -t "$pkgdir"/usr/lib/$_pkgname
  ln -s "${_drmtap[0]##*/}" "$pkgdir"/usr/lib/$_pkgname/libdrmtap.so.0

'''

def edit_line(line, hits):
  def hit(name):
    hits[name] = hits.get(name, 0) + 1

  if line == 'pkgname=rustdesk':
    hit('pkgname')
    line = '_pkgname=rustdesk\npkgname=rustdesk-drm'
  elif line.startswith("pkgdesc='") and line.endswith("'"):
    hit('pkgdesc')
    line = (line[:-1] + " (with DRM/KMS capture for unattended Wayland access)'\n"
            'provides=("$_pkgname=$pkgver")\n'
            'conflicts=($_pkgname)')
  elif line.startswith('arch='):
    hit('arch')
    line = 'arch=(aarch64 x86_64)'
  elif line == '_env() {':
    hit('globals')
    line = _GLOBALS + _patch_sources() + '\n' + line
  elif line == '  patch -Np1 -i ../disable-update-check.patch':
    hit('patches')
    line += _APPLY_PATCHES
  elif line == '  flutter pub get --enforce-lockfile':
    hit('plugin_patch')
    line += _APPLY_PLUGIN_PATCH
  elif line == 'build() {':
    hit('build')
    line += _BUILD
  elif ' --features ' in line:
    hit('features')
    words = line.split(' ')
    i = words.index('--features') + 1
    words[i] += ',drm,drm-wake'
    line = ' '.join(words)
  elif line.startswith('  install ') and '.service' in line:
    hit('package')
    line = _PACKAGE + line

  if 'linux/x64/' in line:
    hit('flarch')
    line = line.replace('linux/x64/', 'linux/$_flarch/')
  for v in ('$pkgname', '${pkgname}'):
    if v in line:
      hit('_pkgname')
      line = line.replace(v, v.replace('pkgname', '_pkgname'))
  return line

def check_hits(hits):
  expected = {'pkgname': 1, 'pkgdesc': 1, 'arch': 1, 'globals': 1, 'build': 1,
              'features': 1, 'package': 1, 'flarch': 2, 'patches': 1,
              'plugin_patch': 1}
  bad = {k: hits.get(k, 0) for k, n in expected.items() if hits.get(k, 0) != n}
  if not hits.get('_pkgname'):
    bad['_pkgname'] = 0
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
