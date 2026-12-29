# Maintainer: George Hu <integral@archlinux.org>

pkgname=piliplus
_srcname=PiliPlus
pkgver=2.2.2pre2
_tag=2.2.2-pre2
pkgrel=1
pkgdesc="A third-party Bilibili client developed in Flutter"
url="https://github.com/bggRGjQaUbCoE/${_srcname}"
license=('GPL-3.0-or-later')
arch=('x86_64')
depends=('gtk3' 'mpv' 'webkit2gtk-4.1')
makedepends=('git' 'clang' 'cmake' 'ninja' 'fvm' 'patchelf')
options=('!debug')
source=("git+${url}.git#tag=${_tag}")
sha256sums=('2cfb306d6995039ea6979cff755c22e585c62448da03cadd40261d6a55944497')

prepare() {
	cd "${_srcname}/"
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
	                text text_painter sliver hero double_tap_gesture
	                media_query sliver_list sliver_persistent_header)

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
	cd "${_srcname}/"
	local _sdk
	_sdk="$(readlink -f .fvm/flutter_sdk)"

	if fvm flutter build linux --no-pub --release \
		--dart-define pili.name="$(grep -m1 '^version:' pubspec.yaml | sed -E 's/^version:[[:space:]]*([0-9.]+).*/\1/')" \
		--dart-define pili.code="$(git rev-list --count HEAD)" \
		--dart-define pili.hash="$(git rev-parse HEAD)" \
		--dart-define pili.time="$(date +%s)"; then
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
	cd "${_srcname}/"

	# 建立目录
	install -d "${pkgdir}/opt/${pkgname}"
	install -d "${pkgdir}/usr/bin"
	# 安装文件
	install -Dm755 "build/linux/x64/release/bundle/${pkgname}" "${pkgdir}/opt/${pkgname}/${pkgname}"
	cp -a "build/linux/x64/release/bundle/lib" "${pkgdir}/opt/${pkgname}/"
	cp -a "build/linux/x64/release/bundle/data" "${pkgdir}/opt/${pkgname}/"

	# 设置库文件的 RPATH 为 $ORIGIN
	find "${pkgdir}/opt/${pkgname}/lib" -type f -name "*.so*" -exec \
	patchelf --set-rpath '$ORIGIN' {} \;

	# 安装图标
	cd assets
	install -Dm644 images/logo/logo.png "${pkgdir}/usr/share/icons/hicolor/512x512/apps/${pkgname}.png"
	# 安装 .desktop
	install -Dm644 "linux/com.example.${pkgname}.desktop" -t "${pkgdir}/usr/share/applications/"
	# 链接主程序
	ln -s "/opt/${pkgname}/${pkgname}" "${pkgdir}/usr/bin/${pkgname}"
}
