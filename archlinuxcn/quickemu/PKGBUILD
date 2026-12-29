# Maintainer: Steffen Hansen <steffengrundsoe@gmail.com>
pkgname=quickemu
pkgver=4.9.10
pkgrel=1
pkgdesc="Quickly create and run optimised Windows, macOS and Linux desktop virtual machines."
arch=(any)
url="https://github.com/quickemu-project/quickemu"
license=('MIT')
depends=('qemu-desktop' 'jq' 'python' 'cdrtools' 'unzip' 'usbutils' 'spice-gtk' 'swtpm' 'xorg-xrandr' 'zsync' 'edk2-ovmf' 'xdg-user-dirs' 'socat')
optdepends=('quickgui: graphical user interface'
            'mesa-utils: detect host OpenGL support (glxinfo)')
provides=("$pkgname")
conflicts=("$pkgname")
source=("$pkgname-$pkgver.tar.gz"::"https://github.com/quickemu-project/quickemu/archive/refs/tags/$pkgver.tar.gz")
sha256sums=('94f72d6a44881088f532f13ddbec44dd72a6573cdf05c60932066568f7f3c066')

package() {
  cd "$pkgname-$pkgver"

  install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
  install -Dm755 -t "$pkgdir/usr/bin" chunkcheck quickemu quickget quickreport
  install -Dm644 -t "$pkgdir/usr/share/man/man1" docs/quickemu.1 docs/quickget.1
  install -Dm644 -t "$pkgdir/usr/share/man/man5" docs/quickemu_conf.5
}
