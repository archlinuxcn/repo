# Maintainer: George Hu <integral@archlinux.org>

pkgname=shoes
pkgver=0.4.0
pkgrel=1
pkgdesc="A multi-protocol proxy server written in Rust"
arch=('x86_64')
url="https://github.com/cfal/${pkgname}"
license=('MIT')
depends=('glibc' 'jemalloc' 'libgcc')
makedepends=('cargo')
# checkdepends=('sing-box')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
sha256sums=('d4e60e0bd74f621a1aac6b95c009c27da84fed37d1973202bb283892631d9b3c')

prepare() {
	cd "${pkgname}-${pkgver}/"
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target host-tuple
}

build() {
	cd "${pkgname}-${pkgver}/"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	export JEMALLOC_OVERRIDE=/usr/lib/libjemalloc.so
	export CARGO_FEATURE_UNPREFIXED_MALLOC_ON_SUPPORTED_PLATFORMS=1
	export AWS_LC_SYS_NO_JITTER_ENTROPY=1
	export CFLAGS+=" -ffat-lto-objects"
	cargo build --frozen --release --all-features
}

# check() {
# 	cd "${pkgname}-${pkgver}/"
# 	export RUSTUP_TOOLCHAIN=stable
# 	export JEMALLOC_OVERRIDE=/usr/lib/libjemalloc.so
# 	export CARGO_FEATURE_UNPREFIXED_MALLOC_ON_SUPPORTED_PLATFORMS=1
# 	export CFLAGS+=" -ffat-lto-objects"
# 	cargo test --frozen --all-features
# }

package() {
	cd "${pkgname}-${pkgver}/"
	install -Dm755 "target/release/${pkgname}" -t "${pkgdir}/usr/bin/"
	install -Dm644 LICENSE -t "${pkgdir}/usr/share/licenses/${pkgname}/"
	install -Dm644 {CHANGELOG,README}.md -t "${pkgdir}/usr/share/doc/${pkgname}/"
}
