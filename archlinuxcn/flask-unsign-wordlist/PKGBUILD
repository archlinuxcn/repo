# Maintainer: Xeonacid <h.dwwwwww@gmail.com>

_name=Flask-Unsign-Wordlist
pkgname=flask-unsign-wordlist
pkgver=2024.01
pkgrel=1
pkgdesc="Standalone wordlist-only component for flask-unsign"
arch=(any)
url="https://github.com/Paradoxis/$_name"
license=(MIT)
depends=(python)
makedepends=(git python-build python-installer python-setuptools python-wheel)
provides=(python-flask-unsign-wordlist)
source=(git+$url.git#tag=v$pkgver)
sha512sums=('52eb274b842bd3bee471e92f2298d7b06ff900333d9a019c3dabee1865cbe1951eb5d49f256e793720d07b925bb0d77b8bc1e57b3f983dc4595a8ffd44a4c91b')

build() {
  cd $_name
  python -m build --wheel --no-isolation
}

check() {
  cd $_name
  python -m venv --system-site-packages test-env
  local test_python="$PWD/test-env/bin/python"
  "$test_python" -m installer dist/*.whl
  "$test_python" -m unittest tests -v
}

package() {
  cd $_name
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE.md -t "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 README.md -t "$pkgdir/usr/share/doc/$pkgname"
}
