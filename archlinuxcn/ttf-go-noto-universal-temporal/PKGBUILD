pkgname=ttf-go-noto-universal-temporal
pkgver=8.0
pkgrel=1
pkgdesc='Noto fonts go universal! Merged Noto fonts according to time of usage.'
arch=(any)
url='https://github.com/satbyy/go-noto-universal'
source=(https://github.com/satbyy/go-noto-universal/releases/download/v${pkgver}/GoNotoCurrent-Regular.ttf
        https://github.com/satbyy/go-noto-universal/releases/download/v${pkgver}/GoNotoCurrent-Bold.ttf
        https://github.com/satbyy/go-noto-universal/releases/download/v${pkgver}/GoNotoCurrentSerif.ttf
        https://github.com/satbyy/go-noto-universal/releases/download/v${pkgver}/GoNotoAncient.ttf
        https://github.com/satbyy/go-noto-universal/releases/download/v${pkgver}/GoNotoAncientSerif.ttf
        10-go-noto-current.conf
        46-go-noto-universal-temporal.conf
        66-go-noto-universal-temporal.conf)
sha256sums=('fdb26a79f2383fa1834bfed6e0067b3c2f30b8fa21f437da50962c40984da8d0'
            'b6ae31e767dee718285b703e843c0166dfdc2e1d21335ee6689f840243c8e268'
            '0314ecc2473a02c1145afab505b93231927f6c2f2eb66df2aa99abc636cdd37b'
            '4b7a47fe04358fe14c2e44b6f3bbc779700f2b61e02e5be01239583dbfdc4379'
            '932e1bc2f3da0f5e051c59dd6cbf144268d63a90de62b6a46847cfbc6296f066'
            'c4c4f09ff52fd81f3a007ed67b9af5488ac2079dac11eb3c0e1b7754da800f81'
            '3a3a2bdeb5f3f02310978810e3907c7f7aaf2194e9b8c68e40dd7c9fae3540af'
            '4363f20915f020d30f404dc8ec920a3ffc159ad419c94c8a760d0f5fd0827c81')

package() {
  install -Dm644 GoNoto*.ttf -t "$pkgdir"/usr/share/fonts/go-noto-universal

  install -Dm644 "$srcdir"/*-go-noto-*.conf -t "$pkgdir"/usr/share/fontconfig/conf.avail/
  install -d "$pkgdir"/usr/share/fontconfig/conf.default
  ln -rs "$pkgdir"/usr/share/fontconfig/conf.avail/* "$pkgdir"/usr/share/fontconfig/conf.default
}
