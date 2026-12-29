# imagecodecs_distributor_setup.py
#
# Copyright (c) Christoph Gohlke
# SPDX-License-Identifier: BSD-3-Clause
# See LICENSE file in the project root for details.

"""Customize the build for the Arch Linux distribution.

setup.py imports ``customize_build`` from this module before falling back to
its own environment detection. Without this module the default (Arch) build
only compiles the extensions in ``EXTENSIONS_CORE`` minus ``jpegls`` and
``jpegxl``, which are dropped as a workaround for outdated Ubuntu libraries.
Arch packages current versions of charls and libjxl, so keep both extensions
here.

The remaining extensions depend on libraries that are not available in the
Arch repositories (e.g. exr, heif, isal, jetraw, jpegli, lzham, openzl, sz3,
szip, wavpack) and stay disabled.

Note: this module must not import setup.py; the constant below mirrors
EXTENSIONS_CORE from setup.py.
"""

# Extensions required by core dependent libraries (tifffile, liffile,
# czifile, sdtfile, roifile, psdtags). Mirrors EXTENSIONS_CORE in setup.py.
CORE = {
    'shared',
    'imcd',
    'bmp',
    'ccitt',
    'cms',
    'czi',
    'deflate',
    'htj2k',
    'jpeg2k',
    'jpeg',
    'jpegls',
    'jpegxl',
    'jpegxr',
    'lerc',
    'ljpeg',
    'lz4',
    'lzma',
    'pixarlog',
    'png',
    'tiff',
    'webp',
    'zlib',
    'zstd',
}


def customize_build(extensions, options):
    """Keep the extensions whose libraries are available in Arch.

    Unlike the default build, jpegls (charls) and jpegxl (libjxl) are kept:
    Arch packages current versions of both libraries.
    """
    # Keep the shared Cython module so all extensions can be built in one
    # pass; the default build deletes it to shrink the wheel.
    if 'shared_utility_qualified_name' in options:
        del options['shared_utility_qualified_name']

    for name in tuple(extensions.keys()):
        if name not in CORE:
            extensions.pop(name, None)

    # openjpeg2 installs its headers under /usr/include/openjpeg-2.5/
    if 'jpeg2k' in extensions:
        extensions['jpeg2k']['include_dirs'].extend(
            ('/usr/include/openjpeg-2.5',)
        )