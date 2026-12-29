# Maintainer: Mahdi Sarikhani <mahdisarikhani@outlook.com>
# Contributor: Andréas Caumeil <andreas.caumeil@proton.me>
# Contributor: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Contributor: Caleb Maclennan <caleb@alerque.com>
# Contributor: David Runge <dvzrv@archlinux.org>
# Contributor: Martin Wimpress <code@flexion.org>
# Contributor: Foster McLane <fkmclane@gmail.com>
# Contributor: Jonathan Thomas <jonathan@openshot.org>

pkgbase=libopenshot-audio
pkgname=(libopenshot-audio libopenshot-audio-docs)
pkgver=1.2.0
pkgrel=1
pkgdesc="A high-quality audio editing and playback library used by libopenshot"
arch=('x86_64')
url="https://github.com/OpenShot/libopenshot-audio"
license=('GPL-3.0-or-later')
makedepends=('alsa-lib' 'cmake' 'doxygen' 'zlib')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
sha512sums=('7efd1ece02d76abe0921a1916d53d4065a4a7b05977caa552ebf16d0d45c0da81e1d66eb281ac383af9ca04e8516f51a486a1e3112f4b0209973bebc48303db8')
b2sums=('4cb8cfeaed467735b777696ab5aa1c40f7ec2ce303cc36ef6c1b8b447b9f6be1adfb5566e4ef576d1e540d9b0b8ccc49841eac1df733c99bf462e67861f91f1f')

_pick() {
    local p="$1" f d
    shift
    for f; do
        d="${srcdir}/${p}/${f#${pkgdir}/}"
        mkdir -p "$(dirname "${d}")"
        mv "${f}" "${d}"
        rmdir -p --ignore-fail-on-non-empty "$(dirname "${f}")"
    done
}

build() {
    local cmake_options=(
        -B build
        -S "${pkgname}-${pkgver}"
        -D CMAKE_BUILD_TYPE=None
        -D CMAKE_INSTALL_PREFIX=/usr
    )
    cmake "${cmake_options[@]}"
    cmake --build build
}

check() {
    ctest --test-dir build --output-on-failure
}

package_libopenshot-audio() {
    depends=('alsa-lib' 'glibc' 'libgcc' 'libstdc++' 'zlib')
    optdepends=('libopenshot-audio-docs: for documentation')
    provides=('libopenshot-audio.so')

    DESTDIR="${pkgdir}" cmake --install build

    cd "${pkgdir}"
    _pick docs usr/share/doc
}

package_libopenshot-audio-docs() {
    pkgdesc+=" (documentation)"

    mv -v docs/* "${pkgdir}"
}
