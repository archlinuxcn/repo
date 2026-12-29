# Maintainer: txtsd <aur.archlinux@ihavea.quest>
# Contributor: mrAppleXZ <mr.applexz@gmail.com>

pkgname=blockbench
pkgver=5.2.4
pkgrel=2
pkgdesc='A low-poly 3D model editor'
arch=(x86_64 armv7h)
url='https://blockbench.net'
license=(GPL-3.0-or-later)
_electron=electron
_electronv=43
depends=(
  "${_electron}${_electronv}"
  bash
  glibc
  libx11
)
makedepends=(git npm)
options=(!debug)
source=(
  "${pkgname}::git+https://github.com/JannisX11/blockbench#tag=v${pkgver}"
  "${pkgname}.desktop"
)
sha256sums=('8f7e1ec835460945fb5c49ed280c178c37518798c71a0949f7ea0413964fed66'
            '5a64727fcf696b3497190d441556322b4d0ffb70f560ba8eba6ef79ac5c36e8c')

prepare() {
  cd "${pkgname}"

  node -e "
    const fs = require('fs');
    const pkg = JSON.parse(fs.readFileSync('package.json'));
    pkg.allowScripts = {
      '@parcel/watcher': true,
      'electron-winstaller': true,
      'esbuild': true
    };
    fs.writeFileSync('package.json', JSON.stringify(pkg, null, 2));
  "

  npm install
  rm -rf node_modules/electron-color-picker
}

build() {
  cd "${pkgname}"

  npm run build-electron
  npm run publish-linux -- --linux --x64 --dir
}

package() {
  _electronDist=/usr/lib/${_electron}
  if [[ ! ${_electronv} =~ ^[0-9]+$ ]]; then
    _electronVersion=$(cat ${_electronDist}/version)
    _electronVersionMajor=${_electronVersion%%.*}
  else
    _electronVersionMajor=${_electronv}
  fi
  _electronDir=${_electronDist}${_electronVersionMajor}

  install -d "${pkgdir}/usr/"{bin,share/{pixmaps,applications}}
  install -d "${pkgdir}/${_electronDir}/resources"

  echo -e "#!/bin/bash\nexec ${_electron}${_electronVersionMajor} ${_electronDir}/resources/${pkgname}.asar \"\$@\"" > "${pkgdir}/usr/bin/${pkgname}"
  chmod 755 "${pkgdir}/usr/bin/${pkgname}"

  install "${pkgname}/icon.png" "${pkgdir}/usr/share/pixmaps/${pkgname}.png"
  install "${pkgname}.desktop" "${pkgdir}/usr/share/applications/${pkgname}.desktop"
  install "${pkgname}/dist-electron/linux-unpacked/resources/app.asar" "${pkgdir}${_electronDir}/resources/${pkgname}.asar"
}
