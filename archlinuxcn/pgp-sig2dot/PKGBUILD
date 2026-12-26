# Maintainer: Cryolitia <cryolitia at archlinuxcn dot org>
pkgname=pgp-sig2dot
pkgver=0.4.4
pkgrel=5
pkgdesc="OpenPGP sign party tool —— Visualize the Web of Trust"
arch=('x86_64')
url="https://github.com/cryolitia/pgp-sig2dot"
license=('MIT')
depends=('curl' 'bash' 'libgcc' 'glibc' 'gmp' 'nettle3')
makedepends=('cargo' 'clang')
optdepends=('graphviz: for generating visualizations')
source=("pgp-sig2dot-v$pkgver.tar.gz::$url/archive/refs/tags/v$pkgver.tar.gz"
        "pgp-sig2dot-graphviz")
sha256sums=('a5c120ba717a9029614c4c55f2b88c2ab6d148061d471e0eab7264a20174c8ce'
            '254801bcae214a1cf2e332b07134e29953d49e7f9734ebae732e221050167c64')
options=('!lto')

prepare() {
	cd "$srcdir/$pkgname-$pkgver"
	# Generate completions and man pages for the binary, not the Cargo package.
	sed -i 's/command(author, /command(name = "pgp-sig2dot", author, /' cli/src/cli.rs
	export RUSTUP_TOOLCHAIN=stable
	cargo fetch --locked --target "$CARCH-unknown-linux-gnu"
}

build() {
	# Compatibility with Arch Linux's Nettle3 library
	export PKG_CONFIG_PATH="/usr/lib/nettle3/pkgconfig${PKG_CONFIG_PATH:+:$PKG_CONFIG_PATH}"
	export RUSTFLAGS="-L native=/usr/lib/nettle3${RUSTFLAGS:+ $RUSTFLAGS}"

	cd "$srcdir/$pkgname-$pkgver"
	export RUSTUP_TOOLCHAIN=stable
	export CARGO_TARGET_DIR=target
	export CARGO_PROFILE_RELEASE_STRIP=none

	cargo build --frozen --release --features map42
}

package() {
	cd "$srcdir/$pkgname-$pkgver"
	install -Dm0755 -t "$pkgdir/usr/bin/" "target/release/pgp-sig2dot"

	mkdir -p "$pkgdir/usr/share/"{bash-completion/completions,zsh/site-functions,fish/vendor_completions.d}
	target/release/pgp-sig2dot cli complete bash > "$pkgdir/usr/share/bash-completion/completions/pgp-sig2dot"
	target/release/pgp-sig2dot cli complete zsh > "$pkgdir/usr/share/zsh/site-functions/_pgp-sig2dot"
	target/release/pgp-sig2dot cli complete fish > "$pkgdir/usr/share/fish/vendor_completions.d/pgp-sig2dot.fish"

	mkdir -p "$pkgdir/usr/share/man/man1"
	"$pkgdir/usr/bin/pgp-sig2dot" cli manpage --path "$pkgdir/usr/share/man/man1"

	install -Dm755 -t "$pkgdir/usr/bin/" "$srcdir/pgp-sig2dot-graphviz"
	install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
}
