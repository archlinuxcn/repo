# Maintainer: Shengyu Zhang <la@archlinuxcn.org>
# Contributor: fcitx5-vinput maintainers <noreply@github.com>
# Contributor: xifan2333 <xifan233@163.com>

pkgname=fcitx5-vinput
pkgver=2.5.0
pkgrel=2
pkgdesc='Offline voice input addon for Fcitx5 with optional OpenAI-compatible postprocess'
arch=('x86_64')
url='https://github.com/xifan2333/fcitx5-vinput'
license=('GPL-3.0-only')
options=(!debug !lto)
depends=('curl' 'fcitx5' 'hicolor-icon-theme' 'libarchive' 'libpulse' 'qt6-base' 'sherpa-onnx' 'systemd-libs')
optdepends=(
    'pipewire-pulse: PulseAudio compatibility layer for PipeWire desktops'
    'pulseaudio: standalone PulseAudio sound server'
    'opus: audio compression for cloud ASR providers'
)
makedepends=('clang' 'cmake' 'mold' 'ninja' 'pkgconf' 'qt6-tools')
source=("${pkgname}-${pkgver}.tar.gz::${url}/archive/v${pkgver}.tar.gz")
sha256sums=('4e507422ff9ce96149451dca2d69806d8befeb3576ca3a65eff5e727cfe2d61e')
provides=("${pkgname}")

build() {
    local src_root="${srcdir}/${pkgname}-${pkgver}"
    export CC=clang
    export CXX=clang++

    cmake -S "${src_root}" -B "${srcdir}/build" \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX=/usr \
        -DCMAKE_EXE_LINKER_FLAGS="${LDFLAGS} -fuse-ld=mold" \
        -DCMAKE_SHARED_LINKER_FLAGS="${LDFLAGS} -fuse-ld=mold" \
        -DCMAKE_MODULE_LINKER_FLAGS="${LDFLAGS} -fuse-ld=mold" \
        -DVINPUT_PROJECT_VERSION="${pkgver}" \
        -DVINPUT_PACKAGE_RELEASE="${pkgrel}" \
        -DVINPUT_PACKAGE_HOMEPAGE_URL="${url}" \
        -DVINPUT_RUNTIME_MODE=system
    cmake --build "${srcdir}/build"
}

check() {
    ctest --test-dir "${srcdir}/build" --output-on-failure
}

package() {
    DESTDIR="${pkgdir}" cmake --install "${srcdir}/build"
}
