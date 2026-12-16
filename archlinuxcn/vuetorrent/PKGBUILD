# Maintainer: nlsdt <nlsdt@archlinuxcn.org>

pkgname=vuetorrent
pkgver=2.39.0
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
sha512sums=('938305cd65d66b9d563f98efb71b1df9e9c2db9259f04b9befe29bf607c45f988178134966b5350fafb107713549957df2aa5f4482b7e4194f9872cca9a304c2')

build() {
  cd "VueTorrent-${pkgver}"
  npm ci
  npm run build
}

package() {
  cd "VueTorrent-${pkgver}/vuetorrent"
  find . -type f -exec install -Dm644 '{}' "${pkgdir}/usr/share/vuetorrent/{}" \;
}
