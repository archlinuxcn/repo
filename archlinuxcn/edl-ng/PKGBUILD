# Maintainer: Cryolitia PukNgae <cryolitia@archlinuxcn.org>

pkgname=edl-ng
pkgver=1.6.0
pkgrel=4
pkgdesc="A modern, user-friendly tool for interacting with Qualcomm devices in Emergency Download (EDL) mode."
arch=('x86_64')
url="https://github.com/strongtz/edl-ng"
license=( 'MIT' )
depends=(glibc libusb)
makedepends=(git dotnet-sdk-10.0 clang zlib)
source=("$pkgname::git+$url#tag=v$pkgver")
sha512sums=('106f02092ca6fb4640e397e8c549de8fb9f77fdf467340640427f790350374fcb18808a36f1e654242db33304484dc6823199c4f807e4848ed0479a31e6a20f3')
b2sums=('591680fd439c4292c3efe222c39412541a6c2644e3a33073b3e4dc317ed6b8b2d79dd20bf5ae529fa224bef8973f535c61aeb9ccdebab48d3041c13a4abcdad0')

prepare() {
  cd "$pkgname"

  # .NET 9 is no longer packaged. Keep the analyzer on netstandard2.0.
  sed -i 's/net9\.0/net10.0/g' Directory.Build.props QCEDL.CLI/QCEDL.CLI.csproj
}

build() {
  cd "$pkgname"

  # disable dotnet telemetry
  export DOTNET_CLI_TELEMETRY_OPTOUT=1
  export DOTNET_SKIP_FIRST_TIME_EXPERIENCE=1
  export DOTNET_NOLOGO=1

  dotnet \
    publish \
    QCEDL.CLI \
    --configuration Release \
    --output builddir \
    --runtime linux-x64 \
    -p:RuntimeIdentifiers=linux-x64 \
    -p:NoWarn=IDE0032 \
    -p:DebugSymbols=true \
    -p:DebugType=portable \
    -p:StripSymbols=false
}

package() {
  cd "$pkgname"

  install -Dm755 -t "$pkgdir/usr/bin" "builddir/$pkgname"
  install -Dm644 -t "$pkgdir/usr/share/licenses/$pkgname" LICENSE
}

