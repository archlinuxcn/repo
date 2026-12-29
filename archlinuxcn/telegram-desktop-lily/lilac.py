import re
from lilaclib import (
  update_pkgver_and_pkgrel, edit_file,
  git_add_files, git_commit, s,
)

def prepare():
  pkgver = _G.newver.lstrip('v').lstrip()
  url = f'https://github.com/telegramdesktop/tdesktop/releases/download/v{pkgver}/tdesktop-{pkgver}-full.tar.gz'
  r = s.head(url, follow_redirects=False)
  if r.status_code == 404:
    return 'upstream source tarball not available'

def pre_build():
  hashes = get_hashes()
  pkgver = _G.newver.lstrip('v').lstrip()
  qt_ver = _G.newvers[2].split('-')[0]

  qt_re = re.compile(r"'qt6-base=[^']+'")
  commit_hash_re = re.compile(r'^_([^=]+?)_commit=.*')
  hashes = get_hashes()
  def update_hash(m):
    name = m.group(1)
    h = hashes.get(name)
    if h:
      return f'_{name}_commit={h}'

  for line in edit_file('PKGBUILD'):
    if 'qt6-base' in line:
      line = qt_re.sub(f"'qt6-base={qt_ver}'", line)
    line = commit_hash_re.sub(update_hash, line)
    print(line)

  update_pkgver_and_pkgrel(pkgver)

def get_hashes():
  import yaml
  data = s.get('https://github.com/telegramdesktop/tdesktop/raw/dev/snap/snapcraft.yaml', follow_redirects=True).text
  snapcraft = yaml.safe_load(data)

  r = {}
  r['td'] = snapcraft['parts']['tde2e']['source-commit']
  r['tg_owt'] = snapcraft['parts']['webrtc']['source-commit']
  r['tlottie'] = snapcraft['parts']['tlottie']['source-commit']
  r['wallet_engine'] = snapcraft['parts']['wallet-engine']['source-commit']
  r['tinyasr'] = re.findall(
    r'\b[0-9a-f]{40}\b',
    snapcraft['parts']['tinyasr']['override-pull'],
  )[0]
  r['tinylid'] = snapcraft['parts']['tinylid']['source-commit']
  r['tmath'] = snapcraft['parts']['tmath']['source-commit']
  r['tmarkdown'] = snapcraft['parts']['tmarkdown']['source-commit']
  return r

def post_build():
  git_add_files('PKGBUILD')
  git_commit()
