# Maintainer: Kimiblock Moe

pkgname=back-limit
pkgver=20261229.144256
pkgrel=1
pkgdesc="A helper to schedule background applications"
arch=("x86_64" "aarch64")
url="https://github.com/Kimiblock/back-limit"
license=("GPL-3.0-or-later")
depends=(glibc libgcc)
provides+=(back-limit)
makedepends=('rust' 'git')
backup=()
source=("source::git+${url}.git")
sha256sums=('SKIP')

conflicts+=(back-limit)

function prepare() {
	cd source
	git submodule update --init --recursive
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target host-tuple
}

function build() {
	cd source
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	cargo build --frozen --release
}

function package() {
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	install \
		-vDm755 \
		"${srcdir}/source/target/release/back-limit" \
		-t "${pkgdir}/usr/bin/"

	install \
		-vDm644 \
		"${srcdir}/source/back-limit.service" \
		-t "${pkgdir}/usr/lib/systemd/user"
}
