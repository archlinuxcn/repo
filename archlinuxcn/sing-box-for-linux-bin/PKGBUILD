# Maintainer: Jia Yin<yenfeng.shetiko at gmail dot com>

pkgname=sing-box-for-linux-bin
pkgver=1.14.9
pkgrel=1
pkgdesc="Linux client for sing-box, The universal proxy platform."
arch=('x86_64' 'aarch64' )
url="https://sing-box.sagernet.org/"
license=("GPL-3.0-or-later" "LicenseRef-${pkgname}-exception")
depends=('c-ares'
	'ffmpeg'
	'gtk3'
	'libevent' 
	'libvpx'
	'libxslt'
	'libxss'
	'minizip'
	'nss'
	're2'
	'snappy'
	'libnotify'
	'libappindicator-gtk3'
	'polkit'
)
install=sing-box-for-linux-bin.install
provides=("sing-box-for-linux")
conflicts=("sing-box-for-linux")
source=("LicenseRef-${pkgname}-${pkgver}-${pkgrel}-exception::https://raw.githubusercontent.com/SagerNet/sing-box/v${pkgver}/LICENSE")
source_x86_64=("SFL-${pkgname}-${pkgver}-${pkgrel}-x64.pkg.tar.zst::https://github.com/SagerNet/sing-box/releases/download/v${pkgver}/SFL-${pkgver}-x64.pkg.tar.zst")
source_aarch64=("SFL-${pkgname}-${pkgver}-${pkgrel}-aarch64.pkg.tar.zst::https://github.com/SagerNet/sing-box/releases/download/v${pkgver}/SFL-${pkgver}-aarch64.pkg.tar.zst")

sha512sums=('35b76843c30240d073dbffade3cc76f569e01b273974d2a7110fcb41fca76b22c0be04da0aac33157083f188ebf69177e1f5a158f08327c4d235996877b53ab4')
sha512sums_x86_64=('a474eef58bdeb8035c66de10f60b6efc951c2250e99e704fe5e69fd779fe49a62f6ea63f8bb51683d1b9e4b2677851f1154156c26a987a377e1bd433adba45f8')
sha512sums_aarch64=('ef76ee517bb75a0f98e9572e6893600aae7b7bdcc17d00e0dbf5ac1ce0082cbd267b79f62315bbb055c8ccc28263e9f3cdf97bdfb347329c266dbfe137ed525f')

package() {
    install -Dm644 LicenseRef-${pkgname}-${pkgver}-${pkgrel}-exception -T "${pkgdir}/usr/share/licenses/${pkgname}/LICENSE"
    find . -mindepth 1 -maxdepth 1 -type d -exec cp -r "{}" "${pkgdir}" \;
}
