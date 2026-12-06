# Maintainer: Franck Duriez <franck dot lucien dot duriez at gmail dot com>

_pkgname=cmake3
pkgname=${_pkgname}-bin
pkgver=3.31.12
pkgrel=1
pkgdesc="A cross-platform open-source make system"
arch=('x86_64' 'aarch64')
url='https://cmake.org'
license=('custom')
options=('!strip' 'staticlibs')
provides=("${_pkgname}")
conflicts=("${_pkgname}")

source_x86_64=("${pkgname}-${pkgver}-x86_64.tar.gz"::"https://github.com/Kitware/CMake/releases/download/v${pkgver}/cmake-${pkgver}-linux-x86_64.tar.gz")
source_aarch64=("${pkgname}-${pkgver}-aarch64.tar.gz"::"https://github.com/Kitware/CMake/releases/download/v${pkgver}/cmake-${pkgver}-linux-aarch64.tar.gz")

package() {
  install -d "$pkgdir/opt/cmake3"
  install -d "$pkgdir/usr/bin"
  cp -ar "${srcdir}/cmake-${pkgver}-linux-${CARCH}/"* "${pkgdir}/opt/cmake3"
  for PROG in ccmake cmake cmake-gui cpack ctest; do
    ln -s "/opt/cmake3/bin/$PROG" "${pkgdir}/usr/bin/${PROG}3"
  done
}

sha256sums_x86_64=('0dc2e9a6860f06bf10bd8fadc03e35d9eeb4df46e33763a7e480e987758f385c')
sha256sums_aarch64=('83f8fd91d2038a56556e1400390fcfe42f79602940c494f6c6f1cdae7f9e7f40')

