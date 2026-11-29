# Maintainer: Kimiblock Moe
pkgname=camodet-git
pkgver=r43.224677e
pkgrel=20
epoch=
pkgdesc="Lightweight Simple CAmera MOtion DETection application."
arch=('x86_64')
url="https://github.com/oyzzo/camodet"
license=(GPL-3.0-or-later)
provides=(camodet)
groups=()
options=()

makedepends+=(git)

depends=(
	"pkgconf"
	"ffmpeg"
	"gcc-libs"
	"glibc"
	"opencv"
	"libjpeg-turbo"
	"libpng"
	"libtiff"
)

optdepends=(
	"gtk2"
	'cuda'
	"python"
	"python-numpy"
	"libbtbb"
	"jasper"
	"libdc1394"
)

makedepends+=(
	"libarchive"
	"cmake3"
	"qt6-base"
	"extra-cmake-modules"
)

checkdepends=()

source=(
	"git+https://github.com/oyzzo/camodet.git"
	opencv5.patch
)

sha256sums=('SKIP'
            '9bbc751ec62f4ab442d4e7a4ce1cc91b35cd3e4f4406b166bd668695d9eefb41')

function pkgver() {
	cd "${srcdir}/camodet"
	#git describe --long --tags --abbrev=8 | sed 's/^v//;s/\([^-]*-g\)/r\1/;s/-/./g'
	printf "r%s.%s" "$(git rev-list --count HEAD)" "$(git rev-parse --short HEAD)"
}

function prepare() {
	cd camodet
	#sed -i '1i #include <opencv2/imgproc.hpp>' camodet.cpp
	#sed -i 's/\bcontourArea\b/cv::contourArea/g' camodet.cpp
	patch -Np1 < ../opencv5.patch
}

function build() {
	cmake -B build -S "camodet" \
		-DCMAKE_INSTALL_PREFIX=/usr \
		-DCMAKE_INSTALL_LIBDIR=lib \
		-DCMAKE_POLICY_VERSION_MINIMUM=3.5
	cmake --build build
}

function package() {
	#cd camodet
	DESTDIR="$pkgdir" cmake --install build
}
