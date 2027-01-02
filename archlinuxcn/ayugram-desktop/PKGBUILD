# Use environment variable MAKEPKG_AYUGRAM_API_ID and MAKEPKG_AYUGRAM_API_HASH to override default values

# Pinned commits can be found in Telegram/build/docker/centos_env/Dockerfile:
# https://github.com/AyuGram/AyuGramDesktop/blob/dev/Telegram/build/docker/centos_env/Dockerfile
_td_commit=d18edaa2992e9caf2968d44b5fb8bec52ebd1e66
_tg_owt_commit=6ead2b16525ec47a88c5fabce5169c5267577df7
_tlottie_commit=92df98dc209bc39b1e567ec74a8c86a0af5239de
_wallet_engine_commit=e59e0d89d7ee90c388bf36e3334c5b276f396697
_tinyasr_commit=bd8e59900de75a18ce1dc0041d6afb703a53c117
_tinylid_commit=dc720ee2289ff0cbf5959a888294be1b928ac072
_tmath_commit=07d318749f99f6fb876d94191fb816595eb32eb3
_tmarkdown_commit=dd7cf4866be733acc1e22becc257143f4720c198

_libyuv_commit=1e2e3a35993609da1d89ac170b907719d555f4b3
_sframe_commit=6a37f061f4eda0c6594c91ecf99b5ff498c8c124

pkgname=ayugram-desktop
pkgver=7.6.0
pkgrel=1
pkgdesc="Desktop Telegram client with good customization and Ghost mode."
arch=("x86_64" "aarch64")
url="https://github.com/AyuGram/AyuGramDesktop"
license=("GPL-3.0-or-later WITH OpenSSL-exception")
depends=('abseil-cpp'
         'cairo'
         'ffmpeg'
         'fontconfig'
         'glib2'
         'glibc'
         'hicolor-icon-theme'
         'hunspell'
         'kcoreaddons'
         'libavif'
         'libdispatch'
         'libdrm' # libdrm is dynamically loaded via dlopen by tg_owt
         'libfido2'
         'libgcc'
         'libheif'
         'libjpeg-turbo'
         'libjxl'
         'libpipewire'
         'libsrtp'
         'libstdc++'
         'libvpx'
         'libx11'
         'libxcb'
         'libxcomposite'
         'libxdamage'
         'libxext'
         'libxfixes'
         'libxkbcommon'
         'libxrandr'
         'libxtst'
         'lz4'
         'minizip'
         'openal'
         'openh264'
         'openssl'
         'opus'
         'pango'
         'pipewire'
         'qrcodegencpp-cmake'
         'qt6-base'
         'qt6-declarative'
         'qt6-imageformats'
         'qt6-svg'
         'qt6-wayland'
         'rnnoise'
         'ttf-opensans'
         'xxhash'
         'zlib')
makedepends=('boost'
             'cargo'
             'cmake'
             'glib2-devel'
             'gobject-introspection'
             'gperf'
             'libepoxy'
             'libva'
             'microsoft-gsl'
             'ninja'
             'protobuf'
             'python'
             'qt6-shadertools'
             'range-v3'
             'tl-expected'
             'vulkan-headers'
             'yasm')
optdepends=('crow-translate: translation provider'
            'enchant: system spellcheck dictionaries support'
            'geoclue: geoinformation support'
            'webkit2gtk-4.1: embedded browser features provided by webkit2gtk-4.1 (gtk3)'
            'webkitgtk-6.0: embedded browser features provided by webkitgtk-6.0 (gtk4)'
            'xdg-desktop-portal: desktop integration')
source=("AyuGramDesktop-$pkgver-full.tar.gz::https://github.com/AyuGram/AyuGramDesktop/releases/download/v$pkgver/AyuGramDesktop-$pkgver-full.tar.gz"
        "td-$_td_commit.tar.gz::https://github.com/tdlib/td/archive/$_td_commit.tar.gz"
        # tg_owt and its submodules
        "tg_owt-$_tg_owt_commit.tar.gz::https://github.com/desktop-app/tg_owt/archive/$_tg_owt_commit.tar.gz"
        "libyuv-$_libyuv_commit.tar.gz::https://gitlab.com/chromiumsrc/libyuv/-/archive/$_libyuv_commit/libyuv-$_libyuv_commit.tar.gz"
        "sframe-$_sframe_commit.tar.gz::https://github.com/cisco/sframe/archive/$_sframe_commit.tar.gz"
        # Upstream combines all Rust dependencies into a single static archive
        "tlottie-$_tlottie_commit.tar.gz::https://github.com/dkaraush/tlottie/archive/$_tlottie_commit.tar.gz"
        "wallet-engine-$_wallet_engine_commit.tar.gz::https://github.com/i582/wallet-engine/archive/$_wallet_engine_commit.tar.gz"
        "tinyasr-$_tinyasr_commit.tar.gz::https://github.com/dkaraush/tinyasr/archive/$_tinyasr_commit.tar.gz"
        "tinylid-$_tinylid_commit.tar.gz::https://github.com/dkaraush/tinylid/archive/$_tinylid_commit.tar.gz"
        "tmath-$_tmath_commit.tar.gz::https://github.com/desktop-app/tmath/archive/$_tmath_commit.tar.gz"
        "tmarkdown-$_tmarkdown_commit.tar.gz::https://github.com/desktop-app/tmarkdown/archive/$_tmarkdown_commit.tar.gz"
        # Crate entry point from the tdesktop_rust part in snap/snapcraft.yaml
        "tdesktop-rust.lib.rs")

sha256sums=('245fb6f75a2051984cbe08466522c98a91c37dceaba608b45c2ad0600421d764'
            '8b3e5b7f2c81dd2f9db7d57fa4b0ce33f7d5f91311cb3bdaab72875c1c802781'
            '52f42c941c7132053753637aa8b65511aa65e3c35eef6ddc2d8c8261aac78105'
            'f335d89dbd544f6016fc43aea7521df225fa4e51f152032bd1d70f56536483bd'
            '91528ae4a8dbb2c39915b5335d8d382d4daa8e41961da20341955992090dc388'
            '7855c45912e59c51fbc530af5e849d6867e52e4d64a0117815add728e5cbee92'
            '45d22ed481dc4fab07390abfa811c095c424e11c745e87b9d0d27b40efa17da2'
            '442b365491ad94a883265c207b644f1842814e944c9e85d6199c6c0f386744f2'
            '3022b6d7f279ac760235d3b616d6c47359a6ebc1b87ee48837470991cd526520'
            '1d766ae406eb0499f0dabddd30ac89dbd5221dee849f5b5e99183f3a07bdb1fb'
            'c4568ae93feb714d717d046918a002a077ff4a5eebb8d9471cdfbe8968bdbaeb'
            '9c4e9d9a3eea9e0032a4126f289076f8bd3b6b7b350132061c8becbc21a5b228')

prepare() {
    ln -srfv tinyasr-$_tinyasr_commit tinyasr
    ln -srfv tinylid-$_tinylid_commit tinylid
    ln -srfv tlottie-$_tlottie_commit tlottie
    ln -srfv tmarkdown-$_tmarkdown_commit tmarkdown
    ln -srfv tmath-$_tmath_commit tmath
    ln -srfv wallet-engine-$_wallet_engine_commit wallet-engine

    # Avoid conflicting to telegram-desktop
    sed -i '245 s/Telegram/Ayugram/' "$srcdir/AyuGramDesktop-$pkgver-full/Telegram/cmake/telegram_widget_helper.cmake"

    local _patches="$srcdir/AyuGramDesktop-$pkgver-full/Telegram/ThirdParty/patches"

    cd "$srcdir/tg_owt-$_tg_owt_commit"
    cp -r "../libyuv-$_libyuv_commit/." src/third_party/libyuv
    cp -r "../sframe-$_sframe_commit/." src/third_party/sframe/src
    rmdir src/third_party/{abseil-cpp,libsrtp}

    # Telegram's wallet bindings depend on the patched wallet-engine API
    patch -d "$srcdir/wallet-engine-$_wallet_engine_commit" -Np1 -i "$_patches/wallet-engine.patch"
    cargo fetch --locked --manifest-path "$srcdir/wallet-engine-$_wallet_engine_commit/bindgen/cpp/bindgen/Cargo.toml" --target host-tuple

    install -Dm644 "$_patches"/tdesktop_rust/Cargo.{toml,lock} -t "$srcdir/tdesktop_rust/"
    install -Dm644 "$srcdir/tdesktop-rust.lib.rs" "$srcdir/tdesktop_rust/src/lib.rs"

    cd "$srcdir/tdesktop_rust"
    cargo fetch --locked --target host-tuple
    cargo fetch --locked --manifest-path "$srcdir/AyuGramDesktop-$pkgver-full/Telegram/ThirdParty/twidget/rust/Cargo.toml" --target host-tuple
}

_build_tdesktop_rust() {
    # Build unified tdesktop_rust archive
    # Refer to upstream's tdesktop_rust part in snap/snapcraft.yaml
    cd "$srcdir/tdesktop_rust"
    export CARGO_PROFILE_RELEASE_LTO=true
    export CARGO_PROFILE_RELEASE_CODEGEN_UNITS=1
    # rustc has no stable DWARF64 flag, but its LLVM backend accepts llvm-args.
    RUSTFLAGS="${RUSTFLAGS} -C llvm-args=-dwarf64" \
        cargo rustc --frozen --lib --release --crate-type staticlib,cdylib
    install -Dm644 target/release/libtdesktop_rust.a -t install/lib/
    install -Dm644 ../tlottie-$_tlottie_commit/include/tlottie.h -t install/include/tlottie/
    install -Dm644 ../tinyasr-$_tinyasr_commit/include/tinyasr.h -t install/include/tinyasr/
    install -Dm644 ../tinylid-$_tinylid_commit/include/tinylid.h -t install/include/tinylid/
    install -Dm644 ../tmath-$_tmath_commit/include/tmath.h -t install/include/tmath/
    cp -r ../tmath-$_tmath_commit/replay/. install/include/tmath/
    install -Dm644 ../tmarkdown-$_tmarkdown_commit/include/tmarkdown.h -t install/include/tmarkdown/
    install -d install/include/wallet_engine
    cargo run --frozen --manifest-path ../wallet-engine-$_wallet_engine_commit/bindgen/cpp/bindgen/Cargo.toml -- \
        --library --out-dir install/include/wallet_engine \
        target/release/libtdesktop_rust.so
}

_build_td() {
    cmake -S "$srcdir/td-$_td_commit" -B "$srcdir/td-$_td_commit/build" -G Ninja \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX="$srcdir/td-$_td_commit/install" \
        -DCMAKE_INSTALL_LIBDIR=lib \
        -Wno-dev \
        -DTD_E2E_ONLY=ON
    cmake --build "$srcdir/td-$_td_commit/build"
    cmake --install "$srcdir/td-$_td_commit/build"
}

_build_tg_owt() {
    # Upstream stated that only static builds are really supported so that's what we'll do.
    # https://github.com/desktop-app/tg_owt/issues/75#issuecomment-992061171
    cmake -S "$srcdir/tg_owt-$_tg_owt_commit" -B "$srcdir/tg_owt-$_tg_owt_commit/build" -G Ninja \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_PREFIX="$srcdir/tg_owt-$_tg_owt_commit/install" \
        -DCMAKE_INSTALL_LIBDIR=lib \
        -DBUILD_SHARED_LIBS=OFF
    cmake --build "$srcdir/tg_owt-$_tg_owt_commit/build"
    cmake --install "$srcdir/tg_owt-$_tg_owt_commit/build"
}

build() {
    # Final-link debug info overflows R_X86_64_32; use 64-bit DWARF while retaining LTO.
    CFLAGS+=' -gdwarf64'
    CXXFLAGS+=' -gdwarf64'
    _build_tdesktop_rust
    _build_td
    _build_tg_owt

    # https://github.com/AyuGram/AyuGramDesktop/blob/dev/docs/building-linux.md#building-the-project
    # for API_ID and API_HASH
    cmake -B "$srcdir/build" -S "$srcdir/AyuGramDesktop-$pkgver-full" -G Ninja \
        -DCMAKE_INSTALL_PREFIX="/usr" \
        -DCMAKE_BUILD_TYPE=None \
        -DCMAKE_INSTALL_LIBEXECDIR=lib \
        -DCMAKE_PREFIX_PATH="$srcdir/tdesktop_rust/install" \
        -DTDESKTOP_API_ID="${MAKEPKG_AYUGRAM_API_ID:-2040}" \
        -DTDESKTOP_API_HASH="${MAKEPKG_AYUGRAM_API_HASH:-b18441a1ff607e10a989891a5462e627}" \
        -DDESKTOP_APP_DISABLE_AUTOUPDATE=ON \
        -DDESKTOP_APP_USE_PACKAGED_FONTS=ON \
        -Dtde2e_DIR="$srcdir/td-$_td_commit/install/lib/cmake/tde2e" \
        -Dtg_owt_DIR="$srcdir/tg_owt-$_tg_owt_commit/install/lib/cmake/tg_owt"
    cmake --build "$srcdir/build"
}
package() {
    DESTDIR="$pkgdir" cmake --install build
}
