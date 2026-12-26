# Maintainer: Cryolitia <cryolitia at gmail dot com>

pkgname=gridtracker2
pkgver=2.261224.1
pkgrel=3
pkgdesc="An Amateur Radio Companion"
arch=('x86_64')
url="https://gridtracker.org"
license=('BSD-3-Clause')
makedepends=('npm' 'node-gyp' 'python')
depends=('bash' 'electron' 'glibc' 'libgcc' 'libstdc++')
optdepends=('libpulse: adjust audio input levels with pactl'
            'polkit: adjust the system clock with pkexec'
            'systemd: enumerate serial ports with udevadm')
source=("https://gitlab.com/gridtracker.org/${pkgname}/-/archive/v${pkgver}/${pkgname}-v${pkgver}.tar.gz"
        "gridtracker2.desktop"
        "gridtracker2.sh")
sha512sums=('a5ba8a5e197451f34d51ac52d80f28777960ad11a09b047e46b47dff45ba4108b76cbd82a02cc7c91ec35d7958be490bacd91539f32a5232ee650ae7f0359d18'
            '2bc3c1eeaa73b6b83834634c22a0082915539b11c348d4ab7c33e05a7f00383f4c0745d8b24e435e5c7259fdd8ec746cce5e9096d4f22aeba0d10c2cb33b0bfe'
            '094ae7533ad9b0404c8ffcce42015bb508fef7e5c8562f0615ffe75254c1d6474a90fb4fa3b562489f75ec529090ea212071411c10fcd2f239b0029b62803d06')

prepare() {
  cd "${pkgname}-v$pkgver"

  npm ci --ignore-scripts --no-audit --no-fund --cache "$srcdir/npm-cache"
  # Build the Node-API binding locally instead of shipping foreign binaries.
  rm -rf node_modules/@serialport/bindings-cpp/prebuilds
}

build() {
  cd "${pkgname}-v$pkgver"
  local electronver
  electronver=$(< /usr/lib/electron/version)

  node-gyp rebuild --nodedir=/usr --directory node_modules/@serialport/bindings-cpp
  ./node_modules/.bin/electron-builder --linux --x64 --dir --publish never \
     -c.electronDist=/usr/lib/electron \
     -c.electronVersion="$electronver"
}

package() {
  cd "${pkgname}-v$pkgver"

  install -d "$pkgdir/usr/lib/$pkgname/resources"
  cp -r dist/linux-unpacked/resources/app.asar{,.unpacked} "$pkgdir/usr/lib/$pkgname/resources/"
  install -Dm644 -t "$pkgdir/usr/lib/udev/rules.d" build/linux/60-gridtracker2-streamdeck.rules
  install -Dvm644 -t "${pkgdir}/usr/share/applications" \
    "${srcdir}/gridtracker2.desktop"
  install -Dvm755 "${srcdir}/gridtracker2.sh" \
    "${pkgdir}/usr/bin/gridtracker2"
  install -Dvm644 ./resources/icon.png \
    "${pkgdir}/usr/share/pixmaps/gridtracker2.png"
  install -Dvm644 -t "${pkgdir}/usr/share/licenses/${pkgname}" \
    ./LICENSE
}
