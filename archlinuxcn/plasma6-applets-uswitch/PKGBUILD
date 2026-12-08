# Maintainer: Rocket Aaron <rocka@archlinuxcn.org>

_repo=uswitch-plasmoid
pkgname=plasma6-applets-uswitch
pkgver=2.1.0
pkgrel=2
pkgdesc='User Switcher with your apps, for Plasma 6'
url="https://github.com/divinae/uswitch-plasmoid"
license=('GPL-3.0-only')
arch=('x86_64')
depends=('plasma-workspace')
makedepends=('cmake' 'extra-cmake-modules')
source=("${_repo}-${pkgver}.tar.gz::${url}/archive/refs/tags/${pkgver}.tar.gz")
sha256sums=('a9d01b0da3b5b3a840ed29626c1152cae4a99ce6c016148c2bcc2be42aeb9a49')

build() {
  local _src="${_repo}-${pkgver}"
  cmake -S "$_src" -B build \
    -DCMAKE_INSTALL_PREFIX=/usr
  cmake --build build
}

package() {
  DESTDIR="$pkgdir" cmake --install build
}
