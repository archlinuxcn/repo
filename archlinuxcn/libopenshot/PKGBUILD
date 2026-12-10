# Maintainer: Mahdi Sarikhani <mahdisarikhani@outlook.com>
# Contributor: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Contributor: Caleb Maclennan <caleb@alerque.com>
# Contributor: David Runge <dvzrv@archlinux.org>
# Contributor: Martin Wimpress <code@flexion.org>
# Contributor: Foster McLane <fkmclane@gmail.com>
# Contributor: Jonathan Thomas <jonathan@openshot.org>

pkgname=libopenshot
pkgver=1.3.0
pkgrel=1
pkgdesc="A video editing, animation, and playback library for C++, Python, and Ruby"
arch=('x86_64')
url="https://github.com/OpenShot/libopenshot"
license=('LGPL-3.0-or-later')
depends=('abseil-cpp'
         'babl'
         'ffmpeg'
         'glib2'
         'glibc'
         'imagemagick'
         'jsoncpp'
         'libgcc'
         'libgomp'
         'libopenshot-audio=1.2.0'
         'libpipewire'
         'libstdc++'
         'opencv'
         'protobuf'
         'python'
         'qt6-base'
         'resvg'
         'ruby')
makedepends=('catch2' 'cmake' 'doxygen' 'ninja' 'swig' 'vulkan-headers')
provides=('libopenshot.so')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
sha512sums=('f8ce4c9c32c752be8abc2732bafdf6acaf7cdb489c742ab1529e6f9fd5c66ad2cde1b77029538dde10555418eb18c467b557a2a61e3416219a0a4cc6652d13b8')
b2sums=('9c20ebcab0582655623301656426f42523af649a26bc79e16663223f637802dec3fd2506a3b8d273a6e616fdcd9c9617ad6fbf8921fa5b6b8a36400a8ac425fa')

build() {
    local cmake_options=(
        -B build
        -G Ninja
        -S "${pkgname}-${pkgver}"
        -W no-author
        -D CMAKE_BUILD_TYPE=None
        -D CMAKE_INSTALL_PREFIX=/usr
        -D BUILD_TESTING=OFF
        -D USE_QT6=ON
    )
    cmake "${cmake_options[@]}"
    cmake --build build
}

package() {
    DESTDIR="${pkgdir}" cmake --install build
}
