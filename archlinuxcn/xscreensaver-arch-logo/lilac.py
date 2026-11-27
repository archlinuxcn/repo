#!/usr/bin/env python3
from lilaclib import *

build_prefix = 'extra-x86_64'
def pre_build():
    aur_pre_build(maintainers=['Geballin','morgenstern'])

    # www.jwz.org is unreachable from CN networks; NetBSD/pkgsrc mirrors the identical tarball,
    # so the checksums from the AUR PKGBUILD still verify byte-for-byte
    for line in edit_file('PKGBUILD'):
        if line.startswith('source=(') and 'https://www.jwz.org/${pkgname%%-*}/' in line:
            line = line.replace('https://www.jwz.org/${pkgname%%-*}/',
                                'https://ftp.netbsd.org/pub/pkgsrc/distfiles/')
        print(line)
post_build = aur_post_build

if __name__ == '__main__':
    single_main(build_prefix)
