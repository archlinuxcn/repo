# Maintainer: Jax Young <jaxvanyang@gmail.com>
pkgname=dotbackup
_name="$pkgname.rs"
pkgver=2.3.0
pkgrel=1
pkgdesc='Dotfile backup utility'
arch=('x86_64')
url='https://github.com/jaxvanyang/dotbackup.rs'
license=('MIT')
depends=('gcc-libs' 'glibc')
makedepends=('cargo' 'just' 'scdoc')
source=("$_name-$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('9778dbecdfbfa8e8334827deb37f8203575eaad3f92c7c2a3c1212ac3f1c8dfc')

prepare() {
	cd "$_name-$pkgver"
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --target "$(rustc -vV | sed -n 's/host: //p')"
}

build() {
	cd "$_name-$pkgver"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	cargo build --frozen --release --all-features
	just doc
}

check() {
	cd "$_name-$pkgver"
	export RUSTUP_TOOLCHAIN=stable
	cargo test --frozen --all-features
}

package() {
	cd "$_name-$pkgver"
	just prefix="$pkgdir/usr" install
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
