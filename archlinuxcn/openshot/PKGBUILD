# Maintainer: Mahdi Sarikhani <mahdisarikhani@outlook.com>
# Contributor: Rafael Dominiquini <rafaeldominiquini at gmail dot com>
# Contributor: Caleb Maclennan <caleb@alerque.com>
# Contributor: David Runge <dvzrv@archlinux.org>
# Contributor: Bruno Pagani <archange@archlinux.org>
# Contributor: Sergej Pupykin <pupykin.s+arch@gmail.com>
# Contributor: Florian Pritz <bluewind@xinu.at>
# Contributor: Asa Marco <marcoasa90[at]gmail[.]com>

pkgname=openshot
pkgver=4.3.0
pkgrel=1
pkgdesc="An award-winning free and open-source video editor"
arch=('any')
url="https://www.openshot.org"
license=('GPL-3.0-or-later')
depends=('hicolor-icon-theme'
         'libopenshot=1.3.0'
         'pyside6'
         'python'
         'python-certifi'
         'python-defusedxml'
         'python-distro'
         'python-numpy'
         'python-opengl'
         'python-pillow'
         'python-pyqt6'
         'python-requests'
         'qt6-scxml'
         'shiboken6')
makedepends=('python-build' 'python-installer' 'python-setuptools' 'python-wheel')
source=("${pkgname}-${pkgver}.tar.gz::https://github.com/OpenShot/openshot-qt/archive/v${pkgver}.tar.gz")
sha512sums=('78d8f4acac244564c79cfcd533ea9b4f9ef0d142a9aa05a590199b4faac6154496a2c840fa5307d4c9b612be66404b9a58543e7f4d1baf09311956d8957eb8e2')
b2sums=('a50063420a642a9339601a70abd30b86de59ca9907583f603c74f533c1d9e2bdabbef5f3ae8c9db6249dd92759fc0fbdb2501caa847276b11b31ea45d235f2f0')

prepare() {
    cd "${pkgname}-qt-${pkgver}"
    sed -i 's/from qt_api/from .qt_api/' src/launch.py
}

build() {
    cd "${pkgname}-qt-${pkgver}"
    python -m build --wheel --no-isolation
}

package() {
    cd "${pkgname}-qt-${pkgver}/dist"
    python -m installer --destdir="${pkgdir}" *.whl

    local site_packages=$(python -c "import site; print(site.getsitepackages()[0])")
    rm -rf "${pkgdir}/${site_packages}/${pkgname}_qt/tests"
}
