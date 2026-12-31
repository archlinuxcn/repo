#!/usr/bin/env python3
from lilaclib import *

build_prefix = 'extra-x86_64'
def pre_build():
    aur_pre_build(maintainers=['buzztaiki'])

    # gcc-libs is split into libgcc/libstdc++ etc. (#5079)
    for line in edit_file('PKGBUILD'):
        if line.startswith('depends='):
            line = line.replace("'gcc-libs'", "'libgcc' 'libstdc++'")
        print(line)
post_build = aur_post_build

if __name__ == '__main__':
    single_main(build_prefix)
