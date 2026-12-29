# Maintainer: George Hu <integral@archlinux.org>

pkgname=tbox
pkgver=1.8.3
pkgrel=1
pkgdesc="A glib-like multi-platform C library"
arch=('x86_64' 'aarch64' 'riscv64')
url="https://github.com/tboox/${pkgname}"
license=('Apache-2.0')
depends=('glibc')
provides=('libtbox.so')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/refs/tags/v${pkgver}.tar.gz")
sha256sums=('5c9789729047e80e90b221f9f511004b8647d993793cfb5943550ecd19a2ff23')

build() {
	cd "${pkgname}-${pkgver}/"
	./configure --prefix=/usr --kind=shared --demo=false
	make
}

package() {
	DESTDIR="${pkgdir}" make -C "${pkgname}-${pkgver}" install
}
