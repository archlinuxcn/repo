# Maintainer: Yakov Till <yakov.till@gmail.com>

_name=tsp-client
_pypiname=tsp_client
pkgname=python-tsp-client
pkgver=1.3.0
pkgrel=1
pkgdesc='IETF Time-Stamp Protocol (RFC 3161) client'
arch=('any')
url='https://github.com/pyauth/tsp-client'
license=('Apache-2.0')
depends=('python' 'python-certifi' 'python-cryptography' 'python-requests')
makedepends=('python-build' 'python-hatch-vcs' 'python-hatchling' 'python-installer')
checkdepends=('python-pytest')
source=("${_pypiname}-${pkgver}.tar.gz::https://files.pythonhosted.org/packages/source/${_name::1}/${_name}/${_pypiname}-${pkgver}.tar.gz")
sha256sums=('0edc56f01a533cb5bf3f62658ea9c3daf9015936232f63eceacaf546eea5527f')

latestver() {
  curl -fsSL "https://pypi.org/pypi/${_name}/json" | jq -r '.info.version'
}

build() {
  cd "${_pypiname}-${pkgver}"
  python -m build --wheel --no-isolation
}

check() {
  cd "${_pypiname}-${pkgver}"
  rm -rf test-env
  python -m venv --system-site-packages test-env
  test-env/bin/python -m installer dist/*.whl
  # test_set_custom_tsa signs against two public TSA servers over the network;
  # every other test is offline, and a build must not depend on third parties.
  # Run from test/ so the source tree's tsp_client cannot shadow the installed
  # wheel on sys.path.
  cd test
  ../test-env/bin/python -m pytest -v -k 'not test_set_custom_tsa' .
}

package() {
  cd "${_pypiname}-${pkgver}"
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -dm755 "$pkgdir/usr/share/licenses/$pkgname"
  install -m644 LICENSE NOTICE "$pkgdir/usr/share/licenses/$pkgname/"
}
