# Maintainer: blacktav <blacktav at gmail dot com>
# Maintainer: Lufalas <lufalas at posteo dot com>
# Contributor: based on unknown abandoned pokerth-final from 2012-12-27
# Patches: xx55tt, viktoracoric, Mailaender, jlocash

pkgname=pokerth
pkgver=2.1.12
pkgrel=2
pkgdesc="Client to online Poker game written in C++/Qt"
arch=('x86_64')
url="http://www.pokerth.net/"
license=('AGPL-3.0-only' 'LicenseRef-custom')
depends=(
   'boost-libs'
   'openssl'
   'protobuf'
   'qt6-base'
   'qt6-declarative'
   'qt6-multimedia'
)

makedepends=(
   'boost'
   'cmake'
   'ninja'
   'qt6-svg'
   'qt6-tools'
   'qt6-websockets'
)

source=("${pkgname}-${pkgver}.tar.gz::https://github.com/pokerth/pokerth/archive/refs/tags/v${pkgver}.tar.gz")
md5sums=('088c7da277acf4adf9dd85b59b3e1e6b')

prepare() {
  sed -i \
    -e 's|QT_PLUGIN_PATH=/usr/lib/x86_64-linux-gnu/qt6/plugins[[:space:]]*||' \
    -e 's|QML_IMPORT_PATH=/usr/lib/x86_64-linux-gnu/qt6/qml[[:space:]]*||' \
    "$srcdir/$pkgname-$pkgver"/pokerth{,_qml}.desktop
}

build() {
  local cmake_options=(
    -B build
    -S ${pkgname}-${pkgver}
    -G Ninja
    -DCMAKE_INSTALL_PREFIX=/usr
    -DCMAKE_BUILD_TYPE:STRING=None
    -DCMAKE_C_FLAGS="${CFLAGS} -DNDEBUG"
    -DCMAKE_CXX_FLAGS="${CXXFLAGS} -DNDEBUG"
    -Wno-author
  )
  cmake "${cmake_options[@]}"
  cmake --build build --target all --
}

package() {
  DESTDIR="${pkgdir}" cmake --install build

  cd "${pkgname}-${pkgver}"

  install -Dm644 docs/pokerth.1 "${pkgdir}/usr/share/man/man1/pokerth.1"
  mkdir -p "${pkgdir}/usr/share/doc/${pkgname}"
  install -Dm644 docs/gui_styling_howto.txt "${pkgdir}/usr/share/doc/pokerth/"
  install -Dm644 docs/qml_client_keyboard_shortcuts.md "${pkgdir}/usr/share/doc/pokerth/"
  install -Dm644 docs/server_activity_add_client_platform.sql "${pkgdir}/usr/share/doc/pokerth/"
  install -Dm644 docs/server_activity_schema.sql "${pkgdir}/usr/share/doc/pokerth/"
  install -Dm644 docs/server_live_stats_schema.sql "${pkgdir}/usr/share/doc/pokerth/"
  install -Dm644 docs/server_shadow_mute_schema.sql "${pkgdir}/usr/share/doc/pokerth/"
  install -Dm644 docs/server_pending_pm_schema.sql "${pkgdir}/usr/share/doc/pokerth/"
  install -Dm644 docs/server_log_schema.sql "${pkgdir}/usr/share/doc/pokerth/"
  install -Dm644 docs/server_setup_howto.txt "${pkgdir}/usr/share/doc/pokerth/"
  install -Dm644 docs/third_party_services.md "${pkgdir}/usr/share/doc/pokerth/"
  install -Dm644 docs/widget_client_keyboard_shortcuts.md "${pkgdir}/usr/share/doc/pokerth/"
  install -Dm644 data/data-copyright.txt "${pkgdir}/usr/share/licenses/pokerth/LICENSE"
  install -Dm644 pokerth.svg "${pkgdir}/usr/share/icons/hicolor/scalable/apps/pokerth.svg"

  rm "${pkgdir}/usr/share/pokerth/data/data-copyright.txt"
}

