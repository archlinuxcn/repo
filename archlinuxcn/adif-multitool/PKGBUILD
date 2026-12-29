# Maintainer: Cryolitia <cryolitia at gmail dot com>

pkgname=adif-multitool
pkgver=0.1.23
pkgrel=3
pkgdesc='Validate, modify, and convert ham radio log files with a handy command-line tool'
url='https://github.com/flwyd/adif-multitool'
arch=('x86_64')
license=('Apache-2.0')
depends=('glibc')
makedepends=('go')
source=("${url}/archive/v${pkgver}/${pkgname}-${pkgver}.tar.gz")
sha256sums=('a9792a019063b27ed8da24df3e3d0d4c9b4af961beae3e1efdcf383ae86e84a3')
b2sums=('d967ae5e2440cc933982db4b520b8f0c983db176efa31c011446c22af728a6df5ca8939e7c688df557f6a5a51b997c6ad0b323c47838363d74f757fe8ec63d1c')

prepare() {
  cd "$pkgname-$pkgver"
  mkdir -p build/
}

build() {
  cd "$pkgname-$pkgver"

  export CGO_CPPFLAGS="${CPPFLAGS}"
  export CGO_CFLAGS="${CFLAGS}"
  export CGO_CXXFLAGS="${CXXFLAGS}"
  export CGO_LDFLAGS="${LDFLAGS}"
  export GOFLAGS="-buildmode=pie -trimpath -buildvcs=false -mod=readonly -modcacherw"

  go build -ldflags "-linkmode=external -X main.version=v$pkgver" -o build ./adifmt
}

check() {
  cd "$pkgname-$pkgver"
  go test ./...
  build/adifmt version | grep -Fx "adifmt version v$pkgver"
}

package() {
  cd "$pkgname-$pkgver"
  install -Dm755 build/adifmt "$pkgdir/usr/bin/$pkgname"
}

# vim: ts=2 sw=2 et:
