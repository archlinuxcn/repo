# Maintainer: Bart Libert <bart plus aur at libert dot email>
# Contributor: Radim Sückr <kontakt@radimsuckr.cz>

# This PKGBUILD is based on https://aur.archlinux.org/packages/jdtls, thank you

pkgname=lemminx
pkgver=0.40.1
_jarname="${pkgname}-${pkgver}.jar"
pkgrel=1
pkgdesc='Eclipse XML language server'
arch=('any')
url='https://github.com/eclipse/lemminx'
license=('EPL-2.0')
depends=('java-runtime')
makedepends=()
# Fixed mirror instead of download.php: the redirector sometimes picks mirrors that return 404's.
# Check that this mirror has synced a new release before bumping pkgver.
source=("${_jarname}::https://ftp.snt.utwente.nl/pub/software/eclipse/lemminx/releases/${pkgver}/org.eclipse.lemminx-uber.jar"
        'launcher.sh')
sha512sums=('b932dbd35c141e707b3b30201e1ba8a4ae992fc3f50562ad4d74da4325f19e973355bcc47554a905c826ce5b421939c9eaae80e6dba94106f403a30fe01e2234'
            '5c7d71cec147b89eafd0cd11d1665f802d501ed77940a42508cfdb9a319cfe2572d6f614837f422727150f223a1c2d7c0b22a5e77d462510bc8435dc426cfdf6')
changelog=CHANGELOG.md

package() {
    install -Dm644 "${srcdir}/${_jarname}" "${pkgdir}/usr/share/java/lemminx/${_jarname}"
    install -Dm755 "${srcdir}/launcher.sh" "${pkgdir}/usr/bin/lemminx"
}
