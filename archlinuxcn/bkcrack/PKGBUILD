# Maintainer: Xeonacid <h.dwwwwww@gmail.com>

pkgname=bkcrack
pkgver=1.8.2
pkgrel=2
pkgdesc="Crack legacy zip encryption with Biham and Kocher's known plaintext attack."
arch=(x86_64)
url="https://github.com/kimci86/bkcrack"
license=(Zlib)
depends=(glibc libgcc libstdc++)
makedepends=(cmake doxygen git)
optdepends=('python: deflate/inflate tools')
source=(git+$url.git#tag=v$pkgver)
sha256sums=('28c52958e836420c7fe98738e09470cd09288676b5b3688603c5257922155952')

prepare() {
  cd $pkgname
  # Avoid -ffile-prefix-map breaking __FILE__-based test fixture lookups
  grep -q 'std::filesystem::path{__FILE__}' tests/bkcrack/Zip.test.cpp
  sed -i "s|__FILE__|\"$PWD/tests/bkcrack/Zip.test.cpp\"|" tests/bkcrack/Zip.test.cpp
  grep -q 'openInput(__FILE__)' tests/bkcrack/file.test.cpp
  sed -i "s|__FILE__|\"$PWD/tests/bkcrack/file.test.cpp\"|" tests/bkcrack/file.test.cpp
}

build() {
  local cmake_options=(
    -B build
    -S $pkgname
    -W no-dev
    -D CMAKE_BUILD_TYPE=None
    -D CMAKE_INSTALL_PREFIX=/usr
    -D BKCRACK_BUILD_DOC=ON
    -D BKCRACK_BUILD_TESTING=ON
  )
  cmake "${cmake_options[@]}"
  cmake --build build
}

check() {
  local excluded_tests=""
  local ctest_flags=(
    --test-dir build
    # show the stdout and stderr when the test fails
    --output-on-failure
    # execute tests in parallel
    --parallel $(nproc)
    # exclude problematic tests
    --exclude-regex "$excluded_tests"
  )
  ctest "${ctest_flags[@]}"
}

package() {
  cd build
  install -Dm755 src/cli/bkcrack "$pkgdir/usr/bin/bkcrack"
  install -dm755 "$pkgdir/usr/share/doc/$pkgname"
  cp -r doc/html "$pkgdir/usr/share/doc/$pkgname"
  cd ../$pkgname
  install -Dm644 license.txt -t "$pkgdir/usr/share/licenses/$pkgname"
  install -Dm644 readme.md -t "$pkgdir/usr/share/doc/$pkgname"
  cp -r example "$pkgdir/usr/share/doc/$pkgname"
  install -dm755 "$pkgdir/usr/share/$pkgname"
  cp -r tools "$pkgdir/usr/share/$pkgname"
}
