# Maintainer: nlsdt <nlsdt@archlinuxcn.org>

pkgname=pilinara
_pkgname=pilinara
pkgver=2.2.2
_tag=2.2.2
pkgrel=4
epoch=1
url="https://github.com/Starfallan/PiliNara"
pkgdesc="PiliPlus 的第三方Fork版本，做了一些自用改动"
arch=('x86_64')
license=('GPL-3.0-or-later')
depends=('gtk3' 'mpv' 'webkit2gtk-4.1')
makedepends=('clang' 'cmake' 'git' 'ninja' 'fvm' 'patchelf')
provides=('pilinara')
conflicts=('pilinara-bin' 'pilinara-git')
options=('!debug')

source_x86_64=("${_pkgname}::git+${url}.git#tag=${_tag}"
               "0001-fix-refresh-layout-semantics.patch"
               "0002-fix-linux-luajit-unwinder.patch")
sha256sums_x86_64=('676e5de85be3fe103e00fa0809170a5df6a5958dc2ab59d8d676d0157cee3392'
                   '75d7a11411bbb713665e0c3eb1ed6a666b1641bb95fe3dd5c4b89aaeebe08906'
                   'a1a9319acdbf8ce1e67531405d25a1ad717574fd12afa70e30f93d7a2b1e7315')

prepare() {
  cd "${_pkgname}/"

  printf "正在生成编译参数...\n"
  local _vername _vercode _verhash _buildtime
  _vername="$(grep -m1 '^version:' pubspec.yaml | sed -E 's/^version:[[:space:]]*([0-9.]+).*/\1/')"
  _vercode="$(git rev-list --count HEAD)"
  _verhash="$(git rev-parse HEAD)"
  _buildtime="$(date +%s)"
  printf '{"pili.name":"%s","pili.code":%s,"pili.hash":"%s","pili.time":%s}\n' \
    "${_vername}" "${_vercode}" "${_verhash}" "${_buildtime}" > pili_release.json
  sed -i "s/^version:.*/version: ${_vername}+${_vercode}/" pubspec.yaml

  # 回归补丁
  patch -Np1 < "${srcdir}/0001-fix-refresh-layout-semantics.patch"
  patch -Np1 < "${srcdir}/0002-fix-linux-luajit-unwinder.patch"

  fvm install
  fvm flutter --disable-analytics

  local _sdk _scripts
  _sdk="$(readlink -f .fvm/flutter_sdk)"
  _scripts="${PWD}/lib/scripts"

  # 修补 flutter SDK
  local _patches=(modal_barrier text_selection mouse_cursor image_anim
                  layout_builder navigation_drawer popup_menu fab
                  null_safety_for_selectable_region selectable_region
                  editable_text text_field scroll_position scrollable
                  scrollable_gesture draggable_scrollable_sheet scaffold
                  text text_painter sliver refresh_indicator hero
                  double_tap_gesture media_query sliver_list
                  sliver_persistent_header)

  printf "正在应用 Flutter 引擎补丁...\n"
  git -C "${_sdk}" reset --hard HEAD
  for _patch in "${_patches[@]}"; do
    [[ -f "${_scripts}/${_patch}.patch" ]] || continue
    git -C "${_sdk}" apply "${_scripts}/${_patch}.patch"
  done

  local _pubcache _material _cupertino _mp _cp
  _pubcache="${PUB_CACHE:-${HOME}/.pub-cache}/hosted/pub.dev"
  rm -rf "${_pubcache}"/material_ui-* "${_pubcache}"/cupertino_ui-*
  fvm flutter --no-version-check pub get

  printf "正在应用 material_ui 包补丁...\n"
  _material="$(ls -d "${_pubcache}"/material_ui-* 2>/dev/null | sort -V | tail -1)"
  if [[ -z "${_material}" ]]; then
    printf "警告: 未找到 material_ui, 跳过其补丁。\n"
  else
    for _mp in "${_scripts}"/material/*.patch; do
      [[ -f "${_mp}" ]] || continue
      case "$(basename "${_mp}")" in
        bottom_sheet_android.patch|bottom_sheet_ios_flutter_material.patch) continue ;;
      esac
      sed -i 's/\r$//' "${_mp}"
      git -C "${_material}" apply "${_mp}"
    done
  fi

  if [[ -d "${_scripts}/cupertino" ]]; then
    printf "正在应用 cupertino_ui 包补丁...\n"
    _cupertino="$(ls -d "${_pubcache}"/cupertino_ui-* 2>/dev/null | sort -V | tail -1)"
    if [[ -z "${_cupertino}" ]]; then
      printf "警告: 未找到 cupertino_ui, 跳过其补丁。\n"
    else
      for _cp in "${_scripts}"/cupertino/*.patch; do
        [[ -f "${_cp}" ]] || continue
        case "$(basename "${_cp}")" in
          bottom_sheet_ios_flutter.patch) continue ;;
        esac
        sed -i 's/\r$//' "${_cp}"
        git -C "${_cupertino}" apply "${_cp}"
      done
    fi
  fi
}

build() {
  cd "${_pkgname}/"

  local _sdk
  _sdk="$(readlink -f .fvm/flutter_sdk)"

  if fvm flutter build linux --no-pub --release --dart-define-from-file=pili_release.json; then
    git -C "${_sdk}" reset --hard HEAD
  else
    _rc=$?
    printf "构建失败, 正在恢复 Flutter SDK...\n"
    git -C "${_sdk}" reset --hard HEAD
    return ${_rc}
  fi
  printf "构建完成, Flutter SDK 已恢复.\n"
}

package() {
  cd "${_pkgname}/"
  local _srcdir=build/linux/x64/release/bundle

  install -d "${pkgdir}/opt/${_pkgname}"
  install -d "${pkgdir}/usr/bin"
  install -Dm755 "${_srcdir}/${_pkgname}" "${pkgdir}/opt/${_pkgname}/${_pkgname}"
  cp -a "${_srcdir}/lib" "${pkgdir}/opt/${_pkgname}/"
  cp -a "${_srcdir}/data" "${pkgdir}/opt/${_pkgname}/"

  find "${pkgdir}/opt/${_pkgname}/lib" -type f -name "*.so*" -exec \
  patchelf --set-rpath '$ORIGIN' {} \;

  install -Dm644 "assets/images/logo/logo.png" \
    "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${_pkgname}.png"
  install -Dm644 "assets/linux/com.example.${_pkgname}.desktop" \
    "${pkgdir}/usr/share/applications/com.example.${_pkgname}.desktop"
  ln -s "/opt/${_pkgname}/${_pkgname}" "${pkgdir}/usr/bin/${_pkgname}"
}
