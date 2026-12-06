# Maintainer: Xeonacid <h.dwwwwww@gmail.com>

_name=Fenjing
pkgname=fenjing
pkgver=0.9.1
pkgrel=2
pkgdesc="A Jinja2 SSTI cracker for bypassing WAF, designed for CTF"
arch=(any)
url="https://github.com/Marven11/$_name"
license=(MPL-2.0)
depends=(python python-requests python-beautifulsoup4 python-click python-flask python-jinja python-prompt_toolkit python-pygments python-pysocks python-rich)
makedepends=(git python-build python-installer python-setuptools python-wheel)
optdepends=('python-mcp: MCP server support')
provides=(python-fenjing)
source=(git+$url.git#tag=v$pkgver)
sha512sums=('7ac185d4899b1b89ba88d5b6c6c2ba490954499b6ef023d7694a80ae438a22b644c3ce69f8b70bf995a7ca2e817b654f72ed7275925eb29890a51b79b2fec8b6')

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
