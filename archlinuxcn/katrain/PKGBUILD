# Maintainer: Jax Young <jaxvanyang@gmail.com>
# Contributor: algebro <algebro at tuta dot io>

pkgname=katrain
pkgver=1.21.0
pkgrel=2
pkgdesc="Tool for analyzing and playing go with AI feedback from KataGo"
arch=('i686' 'x86_64')
url="https://github.com/sanderland/katrain"
license=('MIT')
depends=(
	'python'
	'python-screeninfo>=0.8.1'
	'python-screeninfo<0.9'
	'python-chardet>=5.2.0'
	'python-docutils>=0.21.2'
	'python-ffpyplayer>=4.5.1'
	'python-urllib3>2.2.2'
	'python-kivy>=2.3.1'
	'python-websocket-client>=1.9.0'
	'python-certifi>=2026.2.25'
	'python-pysgf>=1.0.0'
	'python-pysgf<2'
)
makedepends=(
	python-build
	python-installer
	python-wheel
	python-hatchling
	chrpath
)
checkdepends=(python-pytest)
optdepends=(
	'opencl-icd-loader: for bundled KataGo'
	'opencl-driver: for bundled KataGo'
	'xclip'
	'python-yappi: for profiling'
)
source=(
	"$pkgname-$pkgver.tar.gz::$url/archive/v$pkgver.tar.gz"
	"katrain.desktop"
)
sha256sums=('2defca41c81ca591ea2cdd26bbcc42856aa6d1fe81f5086606b26a69476f104b'
            'f3fbcf752aeeb2d70fc3afd22b3cf5abfa3f6a77f483ef90d897f145a4092635')

prepare() {
	# extract katago from AppImage to bypass FUSE issue
	cd "$pkgname-$pkgver/katrain/KataGo"
	./katago --appimage-extract
	mkdir -p opt
	cp squashfs-root/usr/{bin/katago,lib/libzip.so.4} opt
	chrpath -d opt/katago # for security
	mv squashfs-root/AppRun katago
	sed -i 's#/usr/lib#/opt#;s#/usr/bin#/opt#' katago
	rm -rf squashfs-root ./*.exe ./*.dll
}

build() {
	cd "$pkgname-$pkgver"
	python -m build --wheel --no-isolation
}

check() {
	cd "$pkgname-$pkgver"
	# skip tests that requires OpenCL
	pytest --deselect tests/test_ai.py::TestAI::test_ai_strategies
}

package() {
	install -Dm644 katrain.desktop "$pkgdir/usr/share/applications/katrain.desktop"

	cd "$pkgname-$pkgver"
	python -m installer --destdir="$pkgdir" dist/*.whl
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
	install -Dm644 katrain/img/icon.png "$pkgdir/usr/share/icons/hicolor/256x256/apps/katrain.png"
}
