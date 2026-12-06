# Maintainer: nlsdt <nlsdt@archlinuxcn.org>

pkgname=vuetorrent
pkgver=2.38.0
pkgrel=1
pkgdesc="The sleekest looking WEBUI for qBittorrent made with Vuejs!"
arch=('any')
url="https://github.com/VueTorrent/VueTorrent"
license=('GPL-3.0-only')
makedepends=('nodejs' 'npm')
optdepends=('qbittorrent: qBittorrent WebUI host'
            'qbittorrent-nox: qBittorrent headless WebUI host')
install=vuetorrent.install
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/VueTorrent/VueTorrent/archive/refs/tags/v${pkgver}.tar.gz")
sha512sums=('7ecacad6c544fc488cd1a7d75255846b44436be44f07afb054bf91b69bc3420571e44183ded847f522ab856b759ec399a87d36a712811810b5ba26322886e732')

build() {
  cd "VueTorrent-${pkgver}"
  npm ci
  npm run build
}

package() {
  cd "VueTorrent-${pkgver}/vuetorrent"
  find . -type f -exec install -Dm644 '{}' "${pkgdir}/usr/share/vuetorrent/{}" \;
}
