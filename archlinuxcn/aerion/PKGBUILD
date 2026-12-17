# Maintainer: Fermín Olaiz <fermin@olaiz.net>

pkgname=aerion
pkgver=0.3.6
pkgrel=2
pkgdesc="An Open Source Lightweight E-Mail Client"
arch=('x86_64')
url="https://aerion.3df.io"
license=('Apache-2.0')
depends=('gdk-pixbuf2' 'glib2' 'glibc' 'gtk3' 'hicolor-icon-theme' 'libsoup3' 'webkit2gtk-4.1')
makedepends=('go' 'npm')
source=("$pkgname-$pkgver.tar.gz::https://github.com/hkdb/$pkgname/archive/refs/tags/v$pkgver.tar.gz")
sha256sums=('5aa38f1b1b4662b9d6a8352cdc961d94241a04f42053776d97a75bbfc6f7ec21')

prepare() {
	cd "$pkgname-$pkgver"
	export GOPATH="$srcdir/go" GOFLAGS="-modcacherw"
	go mod download
	# aerion targets Wails v2; the AUR 'wails' package is v3 and has an
	# incompatible CLI. Build the v2 CLI at the exact version pinned in go.mod.
	local _wailsver=$(go list -m -f '{{.Version}}' github.com/wailsapp/wails/v2)
	GOBIN="$srcdir/bin" go install "github.com/wailsapp/wails/v2/cmd/wails@$_wailsver"
	cd frontend
	npm ci --cache "$srcdir/npm-cache" --no-audit --no-fund
}

build() {
	cd "$pkgname-$pkgver"
	export PATH="$srcdir/bin:$PATH"
	export GOPATH="$srcdir/go"
	export CGO_CPPFLAGS="$CPPFLAGS" CGO_CFLAGS="$CFLAGS" CGO_CXXFLAGS="$CXXFLAGS" CGO_LDFLAGS="$LDFLAGS"
	export GOFLAGS="-buildmode=pie -trimpath -mod=readonly -modcacherw"
	make build-linux
}

check() {
	cd "$pkgname-$pkgver"
	export GOPATH="$srcdir/go" GOFLAGS="-mod=readonly -modcacherw"
	make test
}

package() {
	cd "$pkgname-$pkgver"
	install -Dm755 -t "$pkgdir/usr/bin/" build/bin/aerion
	install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname/" LICENSE
	install -Dm644 build/linux/aerion.desktop "$pkgdir/usr/share/applications/io.github.hkdb.Aerion.desktop"
	install -Dm644 build/linux/aerion.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/io.github.hkdb.Aerion.png"
}
