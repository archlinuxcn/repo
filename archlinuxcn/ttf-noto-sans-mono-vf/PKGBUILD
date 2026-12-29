# Maintainer: Rocket Aaron <rocka@archlinuxcn.org>

pkgname=ttf-noto-sans-mono-vf
pkgdesc='Google Noto Sans Mono font (Variable weight and width, TTF)'
pkgver=2.015
pkgrel=1
provides=(ttf-font)
arch=(any)
url='https://github.com/notofonts/latin-greek-cyrillic'
license=('OFL-1.1')
source=("${url}/releases/download/NotoSansMono-v${pkgver}/NotoSansMono-v${pkgver}.zip")
b2sums=('fb23fec4004f13687598c325d903c6931e9fc573be5794a6530d81852804513e1845291ddc5744f52082350e0fb50823416ffc84ea2ac77db6bb395d91d00820')

package() {
  install -Dm644 NotoSansMono/unhinted/variable-ttf/NotoSansMono[wdth,wght].ttf "${pkgdir}/usr/share/fonts/TTF/NotoSansMono-VF.ttf"

  install -Dm644 OFL.txt -t "${pkgdir}/licenses/${pkgname}/"
}
