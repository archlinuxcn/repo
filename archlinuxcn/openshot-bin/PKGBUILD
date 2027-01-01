# Maintainer: zxp19821005 <zxp19821005 at 163 dot com>
pkgname=openshot-bin
_pkgname=OpenShot
pkgver=4.3.0
pkgrel=2
pkgdesc="An award-winning free and open-source video editor,is dedicated to delivering high quality video editing and animation solutions to the world."
arch=('x86_64')
url="http://www.openshot.org/"
_ghurl="https://github.com/OpenShot/openshot-qt"
license=('GPL-3.0-or-later')
provides=("${pkgname%-bin}=${pkgver}")
conflicts=("${pkgname%-bin}")
depends=(
	'ffmpeg'
	'glibc'
	'qt5-base'
	'qt5-svg'
	'qt5-x11extras'
	'python'
	'python-pyqt5'
	'python-requests'
	'python-defusedxml'
	'python-pillow'
	'python-certifi'
	'aom'
	'libass'
	'libasyncns'
	'libavc1394'
	'babl'
	'libbs2b'
	'libbsd'
	'libcaca'
	'cairo'
	'libcdio-paranoia'
	'double-conversion'
	'expat'
	'fftw'
	'fribidi'
	'gdk-pixbuf2'
	'glib2'
	'libgme'
	'gmp'
	'gnutls'
	'libgpg-error'
	'gsm'
	'krb5'
	'lcms2'
	'lilv'
	'liblqr'
	'libtool'
	'xz'
	'lame'
	'mpg123'
	'libmysofa'
	'ncurses'
	'nss'
	'numactl'
	'libogg'
	'openal'
	'ocl-icd'
	'openjpeg2'
	'libopenmpt'
	'opus'
	'pango'
	'pcre2'
	'pixman'
	'libpng'
	'libpulse'
	'libraw1394'
	'librsvg'
	'libsamplerate'
	'sdl2'
	'serd'
	'snappy'
	'libsndfile'
	'sord'
	'libsoxr'
	'speex'
	'sratom'
	'libssh'
	'libthai'
	'twolame'
	'systemd-libs'
	'libusb'
	'libvorbis'
	'wayland'
	'libwebp'
	'libx11'
	'libxcb'
	'libxcomposite'
	'libxcursor'
	'libxext'
	'libxfixes'
	'libxi'
	'libxinerama'
	'libxkbcommon'
	'libxrandr'
	'libxrender'
	'libxss'
	'xvidcore'
	'libxv'
	'libxxf86vm'
	'zeromq'
	'zlib'
	'zstd'
	'zvbi'
	'xcb-util'
	'xcb-util-image'
	'xcb-util-keysyms'
	'xcb-util-renderutil'
	'xcb-util-wm'
	'libsm'
	'python-installer'
	'python-numpy'
	'qt5-wayland'
	'python-distro'
	'python-pyqt6'
	'apparmor'
	'python-opengl'
	'libxml2-legacy'
)
makedepends=(
	'patchelf'
)
optdepends=(
	'faac: for exporting audio using AAC'
	'python-sentry-sdk: for error reporting'
	'python-simplejson: for JSON handling'
	'python-dbus-next: for DBus integration'
	'python-pyopenssl: for SSL support'
	'codec2: for codec2 support'
	'flite: for text-to-speech'
	'libnorm: for NORM protocol'
	'python-selinux: for SELinux support'
	'shine: for MP3 encoding'
	'slang: for slang library support'
)
options=(
	'!strip'
	'!emptydirs'
)
source=(
	"${pkgname%-bin}-${pkgver}-x86_64.AppImage::${_ghurl}/releases/download/v${pkgver}/${_pkgname}-v${pkgver}-${CARCH}.AppImage"
	"${pkgname%-bin}.sh"
)
sha256sums=('2d06badd0cfe969864f6d0597f70ddf4a8d0825d856158f951d17e2b81ca5d70'
			'ce0ca2bf2ce2d01e78f96b837b1f0a39e4b1bcb020e43d7fba1e8e9cd3870387')
makedepends+=(
	'imagemagick'
)
_generate_icons() {
	_src="${_app_dir}/usr/share/icons/hicolor/512x512/apps/${pkgname%-bin}-qt.png"
	_dir="${pkgdir}/usr/share/icons/hicolor"
	_max=$(magick identify -format '%w' "${_src}[0]") || return 1
	[[ "${_src}" == *.svg ]] && install -Dm644 "${_src}" "${_dir}/scalable/apps/${pkgname%-bin}.svg"
	for _size in 16 22 24 32 48 64 96 128 192 256 512 1024; do
		(( _size <= _max )) || continue
		install -d "${_dir}/${_size}x${_size}/apps"
		magick "${_src}[0]" -background none -filter Lanczos -resize "${_size}x${_size}^" \
			-gravity center -extent "${_size}x${_size}" -strip \
			-define png:compression-level=9 "${_dir}/${_size}x${_size}/apps/${pkgname%-bin}.png"
	done
}
prepare() {
	sed -i -e "
		s/@appname@/${pkgname%-bin}/g
		s/@runname@/${pkgname%-bin}-qt/g
	" "${srcdir}/${pkgname%-bin}.sh"
	rm -rf "${srcdir}/squashfs-root"
	chmod +x "${srcdir}/${pkgname%-bin}-${pkgver}-${CARCH}.AppImage"
	"${srcdir}/${pkgname%-bin}-${pkgver}-${CARCH}.AppImage" --appimage-extract > /dev/null
	_app_dir="${srcdir}/squashfs-root"
	sed -i -e "
		s/^Exec=.*/Exec=${pkgname%-bin} %F/g
		s/^Icon=.*/Icon=${pkgname%-bin}/g
	" "${_app_dir}/usr/share/applications/org.${pkgname%-bin}.${_pkgname}.desktop"
	sed -i "s/org.${pkgname%-bin}.${_pkgname}.desktop/${pkgname%-bin}.desktop/g" \
		"${_app_dir}/usr/share/metainfo/org.${pkgname%-bin}.${_pkgname}.appdata.xml"
	rm -f "${_app_dir}/usr/bin/libexpat.so.1"
	for _so in "${_app_dir}/usr/bin"/libopencv_*.so.413; do
		patchelf --set-rpath '$ORIGIN' "${_so}"
	done
}
package() {
	_app_dir="${srcdir}/squashfs-root"
	install -Dm755 "${srcdir}/${pkgname%-bin}.sh" "${pkgdir}/usr/bin/${pkgname%-bin}"
	install -Dm755 -d "${pkgdir}/usr/lib/${pkgname%-bin}"
	cp -a "${_app_dir}/usr/bin/." "${pkgdir}/usr/lib/${pkgname%-bin}"
	_generate_icons
	install -Dm644 "${_app_dir}/usr/share/applications/org.${pkgname%-bin}.${_pkgname}.desktop" "${pkgdir}/usr/share/applications/${pkgname%-bin}.desktop"
	install -Dm644 "${_app_dir}/usr/share/metainfo/org.${pkgname%-bin}.${_pkgname}.appdata.xml" "${pkgdir}/usr/share/metainfo/${pkgname%-bin}.appdata.xml"
	install -Dm644 "${_app_dir}/usr/share/mime/packages/org.${pkgname%-bin}.${_pkgname}.xml" "${pkgdir}/usr/share/mime/packages/${pkgname%-bin}.xml"
}