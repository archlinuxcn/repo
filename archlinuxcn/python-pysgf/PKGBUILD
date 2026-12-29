# Maintainer: Jax Young <jaxvanyang@gmail.com>
_name=pysgf
pkgname="python-$_name"
pkgver=1.1.0
pkgrel=2
pkgdesc="Simple SGF parser"
arch=('any')
url="https://pypi.org/project/pysgf"
license=('MIT')
depends=('python>=3.11' 'python-chardet>=5.2.0')
makedepends=(python-build python-installer python-wheel python-hatchling)
source=("https://files.pythonhosted.org/packages/source/${_name::1}/$_name/$_name-$pkgver.tar.gz")
sha256sums=('f0f691cd4f458fea3347f996518d9266f2376c45fc278b7e9f6ad06518c69549')

build() {
	cd "$_name-$pkgver"
	python -m build --wheel --no-isolation
}

package() {
	cd "$_name-$pkgver"
	python -m installer --destdir="$pkgdir" dist/*.whl
	install -Dm644 LICENSE "$pkgdir/usr/share/licenses/$pkgname/LICENSE"
}
