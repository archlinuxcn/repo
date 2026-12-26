# Maintainer: nlsdt <nlsdt@archlinuxcn.org>

pkgname=vuetorrent
pkgver=2.41.0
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
sha512sums=('e44922a0c048446cab7420cb53c60a88a7d3780336b00e287e408b2805295450229f3917596fdf87658c8edace1aace36aedf216c81274f3b60e586b2e038afd')

build() {
  cd "VueTorrent-${pkgver}"
  npm ci
  npm run build
}

package() {
  cd "VueTorrent-${pkgver}/vuetorrent"
  find . -type f -exec install -Dm644 '{}' "${pkgdir}/usr/share/vuetorrent/{}" \;
}
