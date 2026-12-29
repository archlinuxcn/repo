import re
from urllib.request import urlopen

from lilaclib import *

_required = {}


def _required_vips(version):
    if version not in _required:
        with urlopen(f'https://raw.githubusercontent.com/libvips/vipsdisp/v{version}/meson.build') as r:
            meson = r.read().decode('utf-8')
        match = re.search(r"dependency\('vips',\s*version:\s*'>=\s*([0-9.]+)'\)", meson)
        if match is None:
            raise RuntimeError('上游 meson.build 里找不到 vips 版本要求')
        _required[version] = match.group(1)
    return _required[version]


def _older(arch, required):
    arch = arch.split(':', 1)[-1].split('-', 1)[0]
    return [int(p) for p in arch.split('.')] < [int(p) for p in required.split('.')]


def prepare():
    required = _required_vips(_G.newver)
    arch = _G.newvers[1] if len(_G.newvers) > 1 else None
    if arch and _older(arch, required):
        return f'vipsdisp {_G.newver} 需要 libvips >= {required}，Arch 目前是 {arch}'


def pre_build():
    required = _required_vips(_G.newver)

    for line in edit_file('PKGBUILD'):
        print(re.sub(r"'libvips(?:>=?[0-9.]*)?'", f"'libvips>={required}'", line))

    update_pkgver_and_pkgrel(_G.newver)
