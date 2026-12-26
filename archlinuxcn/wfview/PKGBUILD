# Maintainer: envolution
# Contributor: FuzzyCheese
# shellcheck shell=bash disable=SC2034,SC2154
pkgname=wfview
pkgver=3.0
pkgrel=2
pkgdesc="Interface for Icom, Kenwood and Yaesu transceivers"
arch=('i686' 'x86_64')
url="https://wfview.org/"
license=('GPL-3.0-or-later' 'BSD-2-Clause' 'BSD-3-Clause')
depends=(
  glibc
  hicolor-icon-theme
  hidapi
  libgcc
  libstdc++
  opus
  portaudio
  qt6-base
  qt6-declarative
  qt6-multimedia
  qt6-serialport
  qt6-svg  # SVG image plugin for Qt Quick
  qt6-websockets
  rtaudio
)
makedepends=(eigen libpulse qt6-tools systemd-libs)

source=("$pkgname-$pkgver.tar.gz::https://github.com/wf-group/wfview/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('a05e74fe8394cef297d06175ae4632537e70b15c8f990fba0cab475e4f5a01f4')

prepare() {
  cd "$pkgname-$pkgver"
  # Avoid embedding the packaging repository's commit and the builder's identity.
  sed -i -e 's/$(shell git .* HEAD)/$$WFVIEW_VERSION_STRING/' \
         -e 's/`whoami`/makepkg/; s/`hostname`/archlinux/' wfview.pro
}

build() {
  cd "$pkgname-$pkgver"
  lrelease6 translations/*.ts
  mkdir -p build
  cd build
  # Leave stripping to makepkg so it can extract debug symbols.
  qmake6 ../wfview.pro PREFIX=/usr WFVIEW_TAG_OVERRIDE="v$pkgver" \
    CONFIG+=nostrip CONFIG+=no_qt_rpath -after QMAKE_LFLAGS-=-s
  make
}

check() {
  cd "$pkgname-$pkgver"
  mkdir -p build-tests
  cd build-tests
  qmake6 ../tests/tests.pro WFVIEW_TAG_OVERRIDE="v$pkgver"
  make
  ./wfview-tests
}

package() {
  cd "$pkgname-$pkgver"
  make -C build INSTALL_ROOT="$pkgdir" install
  install -Dm644 -t "$pkgdir/usr/share/doc/$pkgname" README.md

  local licenses="$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 src/audio/adpcm/license.txt "$licenses/adpcm.txt"
  install -Dm644 src/audio/pocketfft/LICENSE.md "$licenses/pocketfft.md"
  # Upstream embeds additional third-party notices in the README.
  sed -n '/^Speex Resample library /,$p' README.md > "$licenses/third-party.txt"
  test -s "$licenses/third-party.txt"
}
# vim:set ts=2 sw=2 et:
