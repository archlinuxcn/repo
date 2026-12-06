# Maintainer: nlsdt <nlsdt@archlinuxcn.org>

pkgname=vuetorrent-git
pkgver=2.38.0.r0.g77e13af
pkgrel=1
pkgdesc="The sleekest looking WEBUI for qBittorrent made with Vuejs! (git)"
arch=('any')
url="https://github.com/VueTorrent/VueTorrent"
license=('GPL-3.0-only')
makedepends=('git' 'nodejs' 'npm')
optdepends=('qbittorrent: qBittorrent WebUI host'
            'qbittorrent-nox: qBittorrent headless WebUI host')
conflicts=('vuetorrent')
provides=('vuetorrent')
install=vuetorrent-git.install
source=('git+https://github.com/VueTorrent/VueTorrent.git')
sha512sums=('SKIP')

pkgver() {
  cd VueTorrent
  git describe --long --tags --abbrev=7 --exclude latest_nightly 2>/dev/null \
    | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g' \
    || printf 'r%s.%s' "$(git rev-list --count HEAD)" "$(git rev-parse --short=7 HEAD)"
}

build() {
  cd VueTorrent
  npm ci
  npm run build
}

package() {
  # qBittorrent requires the configured folder to contain public/ (see VueTorrent wiki, Installation).
  cd "VueTorrent/vuetorrent"
  find . -type f -exec install -Dm644 '{}' "${pkgdir}/usr/share/vuetorrent/{}" \;
}
