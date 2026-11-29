# Maintainer:
# Contributor: Aleksandr Beliaev <trap000d@gmail.com>

## links
# https://posit.co/products/open-source/rstudio/
# https://github.com/rstudio/rstudio

## options
: ${_gwt_version:=2.13.1-montauk-daisy-4}
: ${_java_version:=17}
: ${_mathjax_version:=2.7.9}
: ${_node_version:=25}
: ${_pandoc_version:=current}
: ${_rig_version:=0.11.0}
: ${_soci_version:=4.0.3}

: ${_quarto_branch:=release/rstudio-cranberry-hibiscus}
: ${_quarto:=false}

# dependencies/common/install-copilot-language-server
: ${_copilot_version:=1.555.7}

: ${_commit:=89da039685c00351300e398e01e286111e5b99d3}

_pkgname="rstudio-desktop"
pkgname="$_pkgname"
pkgver=2026.11.1.204
pkgrel=1
pkgdesc="A powerful and productive integrated development environment (IDE) for R programming language"
url="https://github.com/rstudio/rstudio"
license=('AGPL-3.0-only')
arch=('x86_64')

depends=(
  'dbus'
  'hicolor-icon-theme'
  'hunspell-en_US'
  'libboost_chrono.so'          # boost-libs
  'libboost_filesystem.so'      # boost-libs
  'libboost_iostreams.so'       # boost-libs
  'libboost_program_options.so' # boost-libs
  'libboost_thread.so'          # boost-libs
  'libcups'
  'libyaml-cpp.so' # yaml-cpp
  'mathjax'
  'nspr'
  'nss'
  'pandoc'
  'r'
)
makedepends=(
  "java-environment${_java_version:+=$_java_version}"
  'ant'
  'boost'
  'cmake'
  'git'
  'libcups'
  'ninja'
  'nvm'
  'openssl-3'
  'pam'
  'postgresql-libs'
  'python'
  'python-setuptools'
  'wget'
  'yarn'
)
optdepends=(
  'git: for git support'
  'nodejs: for copilot support'
  'openssh-askpass: for a git ssh access'
  'postgresql-libs: for postgresql'
  'quarto: for Quarto projects support'
  'subversion: for subversion support'
)

if [[ "${_quarto::1}" == "t" ]]; then
  makedepends+=('quarto') # AUR
fi

options=('!emptydirs' '!debug' '!strip')

_pkgsrc="rstudio-$_commit"
_pkgsrc_mathjax="MathJax-$_mathjax_version"
_pkgext="tar.gz"

_copilot_js="copilot-language-server-js-${_copilot_version}"
_copilot_url="https://github.com/github/copilot-language-server-release"

noextract=(
  "${_copilot_js}.zip"
  "${_pkgsrc_mathjax}.${_pkgext}"
  "gwt-${_gwt_version}.${_pkgext}"
)

source=(
  "rstudio-$pkgver-${_commit::7}.$_pkgext"::"https://github.com/rstudio/rstudio/archive/$_commit.$_pkgext"
  "quarto"::"git+https://github.com/quarto-dev/quarto.git#branch=${_quarto_branch}"

  "https://rstudio-buildtools.s3.us-east-1.amazonaws.com/gwt/gwt-${_gwt_version}.$_pkgext"
  "rig-$_rig_version.$_pkgext"::"https://github.com/r-lib/rig/releases/download/v${_rig_version}/rig-linux-x86_64-${_rig_version}.$_pkgext"
  "soci-$_soci_version.$_pkgext"::"https://github.com/SOCI/soci/archive/refs/tags/v$_soci_version.$_pkgext"
  "$_pkgsrc_mathjax.$_pkgext"::"https://github.com/mathjax/MathJax/archive/refs/tags/$_mathjax_version.$_pkgext"

  "$_copilot_url/releases/download/${_copilot_version}/copilot-language-server-linux-x64-${_copilot_version}.zip"
  "$_copilot_url/releases/download/${_copilot_version}/${_copilot_js}.zip"
)
sha256sums=(
  'SKIP'
  'SKIP'
  'ca7a8469a866fe193d4f51709fbc0a7a2a416b0850d6cae1aaa9f7838786b518'
  '27e063df84b6dadb325fa96d13951676b44b69103bb4237b061518fbf564fcf1'
  '4b1ff9c8545c5d802fbe06ee6cd2886630e5c03bf740e269bb625b45cf934928'
  'c9167279c87da044f2ff910ad573a02ce90354cb59440ae568eb86e1630f65df'
  'SKIP'
  'SKIP'
)

_nvm_env() {
  export HOME="$SRCDEST/node-home"
  export NVM_DIR="$SRCDEST/node-nvm"

  # set up nvm
  source /usr/share/nvm/init-nvm.sh || [[ $? != 1 ]]
  nvm install $_node_version
  nvm use $_node_version

  _npm_path="$(which npm | sed -E 's&/[^/]+$&&')"
  _node_version=$(echo "$_npm_path" | sed -E 's&^\S+/v([0-9\.]+)/\S+$&\1&')
}

prepare() (
  _nvm_env
  #npm install yarn

  cd "$_pkgsrc"

  # Regenerate lockfile
  pushd "src/node/desktop" &> /dev/null
  npm install --package-lock-only --ignore-scripts
  popd &> /dev/null

  # Do not use outdated version name of pandoc
  sed -E -e '/PANDOC_VERSION/s/"[0-9\.]+"/"'${_pandoc_version}'"/' -i cmake/globals.cmake

  # Suppress _FORTIFY_SOURCE mismatch warnings
  sed -e 's/D_FORTIFY_SOURCE=2/D_FORTIFY_SOURCE=3/' -i src/cpp/CMakeLists.txt

  # fix npm/node paths
  sed -E -e 's&set\(RSTUDIO_NODE_PATH .*\)&set(RSTUDIO_NODE_PATH "/usr/bin")&' \
    -e 's&(set\((RSTUDIO_INSTALLED_NODE_VERSION|RSTUDIO_NODE_VERSION)) "\S+"&\1 "'${_node_version}'"&' \
    -i cmake/globals.cmake

  mkdir -p dependencies/common/node
  ln -sfT "$NVM_DIR/versions/node/v$_node_version" \
    dependencies/common/node/"${_node_version}-installed"

  sed -E -e 's&^external-node-path=.*$&external-node-path=/usr/bin/node&' \
    -i src/cpp/conf/rsession-dev.conf

  sed -E -e 's&"\S+/common/node/\S+"&"/usr"&' \
    -i src/cpp/session/SessionOptions.cpp

  sed -E -e '/"node\.version"/s&value="[0-9\.]+"&value="Current"&' \
    -e '/"node\.dir"/s&value="\S+"&value="/usr"&' \
    -e 's&"\S+/common/node/\S+/bin/yarn"&"/usr/bin/yarn"&' \
    -i src/gwt/build.xml

  sed -E -e 's&PATHS "/opt/rstudio-tools/dependencies/common/node/\$\{RSTUDIO_NODE_VERSION\}"&PATHS "'"${_npm_path}"'"&' \
    -e 's&"\S+CMAKE_CURRENT_LIST_DIR\S+/dependencies/common/node/\S+"&"'"${_npm_path}"'"&g' \
    -e 's&set\(RSTUDIO_NODE_VERSION "[0-9\.]+"\)&set(RSTUDIO_NODE_VERSION "Current")&' \
    -i src/node/CMakeNodeTools.txt

  # needed for system yaml-cpp
  sed '/add_subdirectory(src)/i find_package(yaml-cpp REQUIRED)' -i CMakeLists.txt

  # fix os-release path
  sed -E 's&(STRINGS) "/etc/os-release" (OS_RELEASE)&\1 "/usr/lib/os-release" \2&' \
    -i cmake/modules/OsRelease.cmake

  # bundled deps
  cd "$srcdir/$_pkgsrc/dependencies"
  mkdir -p pandoc/${_pandoc_version}
  ln -sfT /usr/bin/pandoc pandoc/${_pandoc_version}/pandoc

  ln -sfT /usr/share/myspell/dicts dictionaries
  ln -sfT /usr/share/mathjax mathjax-4

  ln -sfT "$srcdir/soci-$_soci_version" "soci-$_soci_version"

  # mathjax 2.7
  mkdir -p mathjax-27
  bsdtar -C mathjax-27 --strip-components 1 -xf "$srcdir/$_pkgsrc_mathjax.$_pkgext"

  # copilot
  install -Dm755 "$srcdir/copilot-language-server" -t "copilot-language-server"
  mkdir -p copilot-language-server-js
  bsdtar -xf "$srcdir/${_copilot_js}.zip" -C copilot-language-server-js

  # Panmirror is picked up now from Quarto repo
  ln -sfT "$srcdir/quarto" "$srcdir/$_pkgsrc/src/gwt/lib/quarto"

  # GWT
  mkdir -p common/gwtproject
  bsdtar -C common/gwtproject -xf "$srcdir/gwt-$_gwt_version.$_pkgext"

  # rig
  mkdir -p "rig/$_rig_version"
  bsdtar -C "rig/$_rig_version" -xf "$srcdir/rig-$_rig_version.$_pkgext"
)

_build_soci() (
  echo "Building SOCI..."
  local _opts_soci=(
    -B "soci-$_soci_version/build"
    -S "soci-$_soci_version"
    -G Ninja
    -DCMAKE_BUILD_TYPE=None
    -DCMAKE_INSTALL_PREFIX='/usr'
    -DCMAKE_POLICY_VERSION_MINIMUM=3.5
    -DBUILD_SHARED_LIBS=OFF
    -Wno-author

    -DSOCI_TESTS=OFF
    -DSOCI_CXX11=ON
    -DSOCI_EMPTY=OFF
    -DWITH_BOOST=ON
    -DWITH_POSTGRESQL=ON
    -DWITH_SQLITE3=ON
    -DWITH_DB2=OFF
    -DWITH_MYSQL=OFF
    -DWITH_ORACLE=OFF
    -DWITH_FIREBIRD=OFF
    -DWITH_ODBC=OFF
  )

  cmake "${_opts_soci[@]}"
  cmake --build "soci-$_soci_version/build"
)

_setup_quarto() {
  # Quarto set up
  if (pacman -Q quarto > /dev/null 2> /dev/null); then
    _quarto="ON"
    echo "Quarto is installed, linking for build"
    pushd "$srcdir/$_pkgsrc/dependencies" &> /dev/null
    mkdir -p quarto/bin/tools
    ln -sfT /usr/bin/quarto quarto/bin/quarto
    ln -sfT /usr/bin/pandoc quarto/bin/tools/pandoc
    popd &> /dev/null
  else
    _quarto="OFF"
    echo "Quarto is not installed, using Pandoc"
    pushd "$srcdir/$_pkgsrc/dependencies" &> /dev/null
    mkdir -p "pandoc/${_pandoc_version}/bin/tools"
    ln -sfT /usr/bin/pandoc "pandoc/${_pandoc_version}/bin/tools/pandoc"
    popd &> /dev/null
  fi
}

_setup_rpkg() {
  echo "Downloading and installing R packages..."
  export R_LIBS_USER="$srcdir/$_pkgsrc/dependencies/R"
  _JOBS="$(grep -oP -- "-j\s*\K[0-9]+" <<< "${MAKEFLAGS}")" || _JOBS="1"
  mkdir -p "${R_LIBS_USER}"
  local RPACKAGES=(
    digest
    purrr
    rmarkdown
    testthat
    xml2
    yaml
  )
  for RPKG in "${RPACKAGES[@]}"; do
    RINSTALLCMD="if("'!'"require($RPKG, quietly = TRUE)) { options(Ncpus = ${_JOBS} ); install.packages('$RPKG', lib='$R_LIBS_USER', repos='https://cran.rstudio.com/') }"
    echo "> $RINSTALLCMD"
    Rscript -e "$RINSTALLCMD"
  done
}

build() (
  export JAVA_HOME=/usr/lib/jvm/java-${_java_version:?}-openjdk
  export PATH="$JAVA_HOME/bin:$PATH"

  _nvm_env
  _build_soci

  _setup_quarto
  _setup_rpkg

  export RSTUDIO_TOOLS_ROOT="$srcdir/$_pkgsrc/dependencies"
  export RSTUDIO_NODE_PATH=/usr/
  export RSTUDIO_VERSION_MAJOR=$(cut -d'.' -f1 <<< "$pkgver")
  export RSTUDIO_VERSION_MINOR=$(cut -d'.' -f2 <<< "$pkgver")
  export RSTUDIO_VERSION_PATCH=$(cut -d'.' -f3 <<< "$pkgver")
  export RSTUDIO_VERSION_SUFFIX="+$(cut -d'.' -f4 <<< "$pkgver")"
  export GIT_COMMIT="${_commit::7}"
  export PACKAGE_OS=$(uname -om)

  # -DCMAKE_INSTALL_PREFIX seems ignored for sub-dependencies,
  # which results as empty '/usr/local/bin' in package
  # Following override works for cmake >3.29
  export CMAKE_INSTALL_PREFIX=/usr/lib/rstudio

  local _opts_rstudio=(
    -B build
    -S "$_pkgsrc"
    -G Ninja
    -DCMAKE_BUILD_TYPE=None
    -DBUILD_TESTING=OFF
    -Wno-author

    -DOPENSSL_ROOT_DIR=/usr
    -DOPENSSL_INCLUDE_DIR=/usr/include/openssl-3
    -DOPENSSL_SSL_LIBRARY=/usr/lib/openssl-3/libssl.so
    -DOPENSSL_CRYPTO_LIBRARY=/usr/lib/openssl-3/libcrypto.so

    -DQUARTO_ENABLED=${_quarto}
    -DRSTUDIO_DISABLE_CHECK_FOR_UPDATES=ON
    -DRSTUDIO_NODE_VERSION="Current"
    -DRSTUDIO_TARGET=Electron
    -DRSTUDIO_UNIT_TESTS_ENABLED=OFF
    -DRSTUDIO_USE_SYSTEM_BOOST=ON
    -DRSTUDIO_USE_SYSTEM_SOCI=OFF
    -DRSTUDIO_USE_SYSTEM_YAML_CPP=ON
  )

  echo "Building RStudio..."
  cmake "${_opts_rstudio[@]}"
  cmake --build build
)

package() {
  DESTDIR="$pkgdir" cmake --install build

  install -Dm755 /dev/stdin "${pkgdir}/usr/bin/rstudio" << END
#!/usr/bin/env bash

# See following script for potentially useful flags.
# https://github.com/ozankiratli/dotfiles/blob/master/.config/sway/scripts/rstudio-wayland

name=rstudio
flags_file="\${XDG_CONFIG_HOME:-\$HOME/.config}/\${name}-flags.conf"
fallback_file="\${XDG_CONFIG_HOME:-\$HOME/.config}/electron-flags.conf"

lines=()
if [[ -f "\${flags_file}" ]]; then
  mapfile -t lines < "\${flags_file}"
elif [[ -f "\${fallback_file}" ]]; then
  mapfile -t lines < "\${fallback_file}"
fi

flags=()
for line in "\${lines[@]}"; do
  if [[ ! "\${line}" =~ ^[[:space:]]*#.* ]] && [[ -n "\${line}" ]]; then
    flags+=("\${line}")
  fi
done

: \${ELECTRON_IS_DEV:=0}
export ELECTRON_IS_DEV
: \${ELECTRON_FORCE_IS_PACKAGED:=true}
export ELECTRON_FORCE_IS_PACKAGED

exec /usr/lib/rstudio/rstudio "\${flags[@]}" "\$@"
END
}
