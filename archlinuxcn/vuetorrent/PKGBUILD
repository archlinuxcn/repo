# Maintainer: nlsdt <nlsdt@archlinuxcn.org>

pkgname=vuetorrent
pkgver=2.40.0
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
sha512sums=('b1b125ca9e10fed230c5254d9de8a9bedf2c145504d9b89c43a4dfd82044707315b92f5e455d31cfbcf54c108181be790cdb1db82e02bf993ac0ab152291b90e')

build() {
  cd "VueTorrent-${pkgver}"
  npm ci
  npm run build
}

package() {
  cd "VueTorrent-${pkgver}/vuetorrent"
  find . -type f -exec install -Dm644 '{}' "${pkgdir}/usr/share/vuetorrent/{}" \;
}
