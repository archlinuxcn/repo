# Maintainer: w0rty <mawo97 at gmail.com>
# Contributor: David Runge <dvzrv@archlinux.org>

pkgname=wails
pkgver=3.2.0 # renovate: datasource=github-tags depName=wailsapp/wails
pkgrel=1
pkgdesc="Create desktop apps using Go and Web Technologies"
arch=(x86_64)
url="https://github.com/wailsapp/wails"
license=(MIT)
depends=('glibc' 'npm' 'gtk4' 'webkitgtk-6.0')
makedepends=('go')
optdepends=('docker')
source=($url/archive/v$pkgver/$pkgname-$pkgver.tar.gz)
sha512sums=('861c6eed44508cc712925e3bc7f3028aa2c55d10e01cbde34f4726fb1a19a99083344a9d7944af07d360bab520def19d561eea04a8d831442dd14e71da2fde40')
b2sums=('6c733a5feb8cceef5350aeeaa8e56b2045da6e19d7f2879f9a417888aa866063999f052131d960a19c142331dbbfbff2ee4d4b9ac17b16255e09a8c2e66e12d7')
install=wails.install

prepare() {
  mkdir -vp $pkgname-$pkgver/build
}

build() {
  cd $pkgname-$pkgver/v3
  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -ldflags=-linkmode=external -mod=readonly -modcacherw"

  go build -o build/wails ./cmd/wails3
}

#check() {
#  cd $pkgname-$pkgver/v3
#  go test ./...
#}

package() {
  install -vDm 755 $pkgname-$pkgver/v3/build/wails -t "$pkgdir/usr/bin/"
  install -vDm 644 $pkgname-$pkgver/{CHANGELOG,CONTRIBUTORS,README}.md -t "$pkgdir/usr/share/doc/$pkgname/"
  install -vDm 644 $pkgname-$pkgver/LICENSE -t "$pkgdir/usr/share/licenses/$pkgname/"
}
