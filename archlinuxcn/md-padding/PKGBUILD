# Maintainer: Jax Young <jaxvanyang@gmail.com>
pkgname=md-padding
pkgver=1.10.1
pkgrel=1
pkgdesc="Tool for formatting Markdown content with padding"
arch=('any')
url="https://github.com/harttle/md-padding"
license=('MIT')
depends=('nodejs')
makedepends=('npm')
source=("https://registry.npmjs.org/$pkgname/-/$pkgname-$pkgver.tgz")
noextract=("$pkgname-$pkgver.tgz")
sha256sums=('b7093a18581f8ca143901786f62e058cd0f8df664cb4a7696f0c971eea147a30')

package() {
	npm install -g --prefix "$pkgdir/usr" "$srcdir/$pkgname-$pkgver.tgz"
}
