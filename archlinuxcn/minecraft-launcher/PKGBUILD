# Maintainer: Phillip Schichtel <phillip@schich.tel>
# Contributor: László Várady <laszlo.varady93@gmail.com>
# Contributor: Petr Mrázek <petr@mojang.com>

pkgname=minecraft-launcher
pkgver=2.1.3
pkgrel=5
epoch=1
pkgdesc="Official Minecraft Launcher"
arch=('x86_64')
url="https://mojang.com/"
license=('custom')
depends=('gtk3' 'libgcc' 'libstdc++' 'zlib' 'nss' 'alsa-lib')
optdepends=('flite: narrator support'
            'libsecret: persistent login support (together with an org.freedesktop.secrets provider)'
            'org.freedesktop.secrets: persistent login support (together with libsecret)'
            'orca: screen reader support')
conflicts=('minecraft-launcher-beta')
provides=('minecraft-launcher-beta')
source=("https://launcher.mojang.com/download/Minecraft.tar.gz"
        "minecraft-launcher-16.png::https://piston-data.mojang.com/v1/objects/69a64b017f25fbb8f26762cc76ef4d1a42fd4c70/minecraft16.png"
        "minecraft-launcher-32.png::https://piston-data.mojang.com/v1/objects/941946c78f86829223de88c2b188bcfc641de4a2/minecraft32.png"
        "minecraft-launcher-48.png::https://piston-data.mojang.com/v1/objects/adef68ae95bdd6faf9538d6990062da3bc243fa1/minecraft48.png"
        "minecraft-launcher-64.png::https://piston-data.mojang.com/v1/objects/5b2f2b564c1a846d41a122712627a73ac7b6fcea/minecraft64.png"
        "minecraft-launcher-128.png::https://piston-data.mojang.com/v1/objects/bde7a12296700d67360398ee979aa1c37078407c/minecraft128.png"
        "minecraft-launcher-256.png::https://piston-data.mojang.com/v1/objects/695ad06c7761373d203400b3b9d4ec0a96e6bfb9/minecraft256.png"
        "minecraft-launcher.sh"
        "minecraft-launcher.desktop")

sha256sums=('695269281547bbbcf47fe74633027a0e4ddc13a61060c686a7217e85d314e45e'
            'b4f0e7569190cc7b8562cf29618555cbd3de6f39cbe73f6f4e448f90d59c0b42'
            'f4f352eb28a1ea3687c4a5f216c73cf1b416904143b07f5483a6f37c5883b133'
            '276d70b9b952a5275cd058f7b8155f2a6d9e8df7bf489664af900273f7dab1df'
            'fad9e081165300b5323bb7712290a99c5b5eef207a2ed4b72b96d0194e06fe54'
            '869023af9dd17cc96941a4f5ed26e1804ea26b3d3a5a05795743b04c34adcf99'
            'bb5343bc9a76ba2711fb62782c77629b8e63af0f59c0d511a1d308f1ec9c27f1'
            'd90f88ac5de782a2946ebee91ff420554f9eb0f180c5d29d39e96075a97e3c4c'
            '684dbe12164965bdb45773b9d73358460ab9943cc68d77085a2090d04f018433')
options=(!debug)

package() {
  install -Dm755 "minecraft-launcher.sh" "$pkgdir/usr/bin/minecraft-launcher.sh"
  for size in 16 32 48 64 128 256; do
    install -Dm644 "minecraft-launcher-$size.png" "$pkgdir/usr/share/icons/hicolor/${size}x${size}/apps/minecraft-launcher.png"
  done
  install -Dm644 "minecraft-launcher.desktop" "$pkgdir/usr/share/applications/minecraft-launcher.desktop"
  install -Dm755 "minecraft-launcher/minecraft-launcher" "$pkgdir/usr/bin/minecraft-launcher"
}
