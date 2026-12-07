# Maintainer: Xeonacid <h.dwwwwww@gmail.com>

_name=Fenjing
pkgname=fenjing
pkgver=0.9.2
pkgrel=1
pkgdesc="A Jinja2 SSTI cracker for bypassing WAF, designed for CTF"
arch=(any)
url="https://github.com/Marven11/$_name"
license=(MPL-2.0)
depends=(python python-requests python-beautifulsoup4 python-click python-flask python-jinja python-prompt_toolkit python-pygments python-pysocks python-rich)
makedepends=(git python-build python-installer python-setuptools python-wheel)
optdepends=('python-mcp: MCP server support')
provides=(python-fenjing)
source=(git+$url.git#tag=v$pkgver)
sha512sums=('3a9595d767076c05f08434fd858fba5407d49237d51cae5ccda44c90360681cccd9cdcc6e90ecedf2d6cf5db624a34b356b75c3ebcd702f7cdcbf686f9d517d0')

prepare() {
  cd $_name
  sed -i 's/if param.name != "help"/if param.expose_value/' tests/test_cli.py
}

build() {
  cd $_name
  python -m build --wheel --no-isolation
}

check() {
  cd $_name
  python -m venv --system-site-packages test-env
  local test_python="$PWD/test-env/bin/python"
  "$test_python" -m installer dist/*.whl
  cd tests
  export VULUNSERVER_ADDR="http://127.0.0.1:5001"
  export SLEEP_INTERVAL=0.01
  "$test_python" vulunserver.py 2>/dev/null &
  local vulserver_pid=$!
  trap "kill $vulserver_pid 2>/dev/null || true" RETURN
  for _ in {1..50}; do
    "$test_python" -c "import urllib.request; urllib.request.urlopen('$VULUNSERVER_ADDR')" &>/dev/null && break
    sleep 0.1
  done
  "$test_python" -m unittest discover -v -p 'test_*.py'
}

package() {
  cd $_name
  python -m installer --destdir="$pkgdir" dist/*.whl
  install -Dm644 LICENSE -t "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 README.md README_en.md -t "$pkgdir/usr/share/doc/$pkgname"
}
