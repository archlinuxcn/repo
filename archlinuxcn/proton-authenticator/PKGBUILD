# Maintainer: AlphaLynx <alphalynx at alphalynx dot dev>

pkgname=proton-authenticator
pkgver=1.1.7
pkgrel=1
pkgdesc='2FA app from Proton to securely sync and backup 2FA codes'
arch=(x86_64)
url='https://proton.me/authenticator'
license=(GPL-3.0-or-later)
depends=(cairo
         dbus
         gdk-pixbuf2
         glib2
         glibc
         gtk3
         hicolor-icon-theme
         libsoup3
         libgcc
         webkit2gtk-4.1)
makedepends=(cargo git nodejs pnpm)
source=($pkgname-$pkgver.tar.gz::https://github.com/ProtonMail/WebClients/archive/refs/tags/proton-authenticator@$pkgver.tar.gz
        $pkgname.desktop)
b2sums=('97c46549c9faa752d33c5dad76789d22529e8acfbb696eea0fc91d07cdd86c821261803b36eb591200ed99ba192549cceb1ca9eb1bef425398ab12e0a9ba7caf'
        '2d31d11d97e4a8163b199eed52d920d6ef68bb51e91aa6270e00350a3f9f8f4d265a1dfc995eb6a6e3a4a7ba4a52c49dfe66da32c146f36a5c2c44b68bcda531')

prepare() {
    cd WebClients-$pkgname-$pkgver

    # Modify tauri build script to use --frozen flag for reproducible builds
    sed -i 's/tauri build -v --no-bundle$/& -- --frozen/' \
        applications/authenticator/tools/build.sh

    sed -i '/"preinstall":/d' package.json
    sed -i '/^@protontech:registry=/d' .npmrc

    export SENTRYCLI_SKIP_DOWNLOAD=1
    pnpm install --frozen-lockfile --trust-lockfile --pm-on-fail=ignore \
        --store-dir "$srcdir/.pnpm-store" --filter 'proton-authenticator...'

    cd applications/authenticator/src-tauri
    export RUSTUP_TOOLCHAIN=stable
    cargo fetch --locked --target host-tuple
}

build() {
    cd WebClients-$pkgname-$pkgver

    export CFLAGS+=" -ffat-lto-objects"
    export CXXFLAGS+=" -ffat-lto-objects"
    export RUSTUP_TOOLCHAIN=stable
    export CARGO_TARGET_DIR=target
    export CARGO_PROFILE_RELEASE_DEBUG=true
    # build.sh adds devtools feature unless QA_BUILD=false
    QA_BUILD=false pnpm --pm-on-fail=ignore --filter proton-authenticator run build:desktop
}

check() {
    cd WebClients-$pkgname-$pkgver
    pnpm --pm-on-fail=ignore --filter proton-authenticator run test:ci
}

package() {
    cd WebClients-$pkgname-$pkgver/applications/authenticator

    install -Dm755 src-tauri/target/release/$pkgname -t "$pkgdir/usr/bin"
    install -Dm644 "$srcdir/$pkgname.desktop" -t "$pkgdir/usr/share/applications"

    cd src-tauri/icons
    install -Dm644 32x32.png "$pkgdir/usr/share/icons/hicolor/32x32/apps/$pkgname.png"
    install -Dm644 64x64.png "$pkgdir/usr/share/icons/hicolor/64x64/apps/$pkgname.png"
    install -Dm644 128x128.png "$pkgdir/usr/share/icons/hicolor/128x128/apps/$pkgname.png"
    install -Dm644 128x128@2x.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/$pkgname.png"
    install -Dm644 icon.png "$pkgdir/usr/share/icons/hicolor/512x512/apps/$pkgname.png"
}
