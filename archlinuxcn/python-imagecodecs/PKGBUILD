# Maintainer: Butui Hu <hot123tea123@gmail.com>

_name=imagecodecs
pkgname=python-imagecodecs
pkgver=2027.1.1
pkgrel=1
pkgdesc='Image transformation, compression, and decompression codecs'
arch=('x86_64')
url='https://github.com/cgohlke/imagecodecs'
license=('BSD-3-Clause')
depends=(
  blosc
  blosc2
  brotli
  brunsli
  bzip2
  charls
  giflib
  glibc
  jxrlib
  lcms2
  lerc
  libaec
  libavif
  libdeflate
  libheif
  libjpeg-turbo
  libjxl
  libpng
  libtiff
  libwebp
  lz4
  lzfse
  openjpeg2
  openjph
  python-numpy
  python-pillow
  snappy
  xz
  zfp
  zlib
  zlib-ng
  zopfli
  zstd
)
makedepends=(
  cython
  pkgconf
  python-build
  python-installer
  python-setuptools
  python-wheel
)
source=("${_name}-${pkgver}.tar.gz::https://github.com/cgohlke/imagecodecs/archive/v${pkgver}.tar.gz"
        imagecodecs_distributor_setup.py
)
sha256sums=('c1c3ba3ffc11dc41bb6aa7043250ea088818b058e231a540dbd757fa4fd45e1a'
            '4b3777ca76f8f200843591d7698dd5a77a747d53b6a84fb8aa10071df65c793b')

build() {
  cd "${srcdir}/${_name}-${pkgver}"
  # jxrlib installs its headers under /usr/include/libjxr/* (subdirectories),
  # but setup.py hardcodes the old flat /usr/include/jxrlib path. Feed the
  # correct include flags from its pkg-config file (distutils honors CPPFLAGS).
  export CPPFLAGS="${CPPFLAGS} $(pkg-config --cflags libjxr)"
  # setup.py honors a local imagecodecs_distributor_setup.py and skips its
  # default (Ubuntu-oriented) build configuration otherwise.
  cp "${srcdir}"/imagecodecs_distributor_setup.py .
  python -m build --wheel --no-isolation --skip-dependency-check
}

package() {
  cd "${srcdir}/${_name}-${pkgver}"
  python -m installer --destdir="${pkgdir}" dist/*.whl
  install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}"
}
# vim:ts=2:sw=2:et:
