# Maintainer: pngdeity <pngdeity@tutanota.com>
# Contributor: willker <wz dot willker at gmail dot com>
# Contributor: celeste <renzhewudi2013@outlook.com>

_githubname="Loyalsoldier/geoip"

pkgname=clash-geoip
changelog=clash-geoip.changelog
pkgver=202612170015
pkgrel=1
pkgdesc="GeoIP files for Clash"
arch=(any)
url="https://github.com/Loyalsoldier/geoip"
license=(CC-BY-SA-4.0 GPL-3.0-or-later)
source=(
    "${pkgname}-${pkgver}.mmdb::${url}/releases/download/${pkgver}/Country.mmdb"
)
sha256sums=('5f1f154a7e42033876932006ecec6439569d021de000c7e00a6d32a7b7514cd9')

package() {
    install -Dm0644 "${pkgname}-${pkgver}.mmdb" "${pkgdir}/etc/clash/Country.mmdb"
}
