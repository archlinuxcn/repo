# Maintainer: Gonzalo Exequiel Pedone <hipersayan DOT x AT gmail DOT com>

pkgname=webcamoid
pkgver=10.0.0
pkgrel=2
pkgdesc="Webcamoid is a full featured webcam capture application."
url='https://webcamoid.github.io/'
license=('GPL')
arch=('i686' 'x86_64' 'armv6h' 'aarch64')
depends=('qt6-declarative'
         'qt6-svg')
optdepends=('v4l-utils: Extra formats support for webcams'
            'akvcam-dkms-git: Virtual camera support (Recommended)'
            'v4l2loopback-dkms: Virtual camera support'
            'ffmpeg: Video playback/recording/conversion'
            'pipewire: Screen capture'
            'libpulse: Audio playback (Recommended)'
            'alsa-lib: Audio playback'
            'portaudio: Audio playback'
            'qt6-multimedia: Alternative camera capture'
            'polkit: Root privileges for virtual camera module')
makedepends=('alsa-lib'
             'cmake'
             'ffmpeg'
             'git'
             'libpulse'
             'ninja'
             'pipewire'
             'portaudio'
             'qt6-multimedia'
             'qt6-tools'
             'v4l-utils'
             'vulkan-headers')
provides=('webcamoid')
conflicts=('webcamoid')
install="${pkgname}.install"
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/${pkgname}/${pkgname}/archive/${pkgver}.tar.gz")
md5sums=('2f16844373f1909de7a90513f9a4e12a')

prepare() {
    cd "${srcdir}/${pkgname}-${pkgver}"

    if [ -n "${WEBCAMOID_EXTRA_PLUGINS_SRC}" ]; then
        echo "Building Webcamoid with extra plugins."

        if [ ! -f "${WEBCAMOID_EXTRA_PLUGINS_SRC}" ]; then
            error "File not found: ${WEBCAMOID_EXTRA_PLUGINS_SRC}"
            return 1
        fi

        local extra_plugins_dir="${srcdir}/${pkgname}-${pkgver}/webcamoid/libAvKys/ExtraPlugins"

        mkdir -p "${extra_plugins_dir}"
        tar -xzf "${WEBCAMOID_EXTRA_PLUGINS_SRC}" \
            -C "${extra_plugins_dir}" \
            --strip-components=1 || return 1

        echo "Extra plugins extracted successfully."
    else
        echo "Building Webcamoid without the extra plugins, extra plugins are"
        echo "available to sponsors only, You can become a sponsor at:"
        echo
        echo "https://github.com/sponsors/hipersayanX"
        echo
        echo "To enable them, build with:"
        echo
        echo "WEBCAMOID_EXTRA_PLUGINS_SRC=/path/to/WebcamoidPrivate-${pkgver}.tar.gz makepkg -si"
    fi
}

build() {
    cd "${srcdir}/${pkgname}-${pkgver}"

    cmake \
        -S . \
        -B build \
        -G Ninja \
        -DCMAKE_BUILD_TYPE=Release \
        -DCMAKE_INSTALL_PREFIX=/usr
    cmake --build build
}

package() {
    cd "${srcdir}/${pkgname}-${pkgver}"

    DESTDIR="${pkgdir}" cmake --install build
}
