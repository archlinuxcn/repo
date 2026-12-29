# Maintainer: Horror Proton <https://github.com/horror-proton>
# Maintainer: Cryolitia <cryolitia at gmail dot com>
# Maintainer: CommDServ <commdserv at outlook dot com>

# shellcheck disable=SC2034 disable=SC2164

: ${WITH_CUDA:=1}

_pkgname=maa-assistant-arknights
pkgname=(maa-assistant-arknights)
_pkgver=6.24.0-beta.1
pkgver=${_pkgver//-/}
pkgrel=1
_pkgdesc="An Arknights assistant"
arch=(x86_64)
url="https://github.com/MaaAssistantArknights/MaaAssistantArknights"
license=('AGPL-3.0-only')
depends=(glibc libgcc libstdc++ opencv onnxruntime zlib)
optdepends=('android-tools: connect to Android devices with adb'
            'python: use the Python bindings'
            'python-requests: run the bundled Python sample')
makedepends=(boost eigen git cmake nlohmann-json)
_fastdeploy_ref=e11935e4595360e7038573db1a7ab08dd0e096ec
source=("git+$url.git#tag=v${_pkgver}"
"git+https://github.com/MaaXYZ/MaaUtils.git"
"FastDeploy-${_fastdeploy_ref}.tar.gz::https://github.com/MaaXYZ/FastDeploy/archive/$_fastdeploy_ref.tar.gz")
install="${_pkgname}.install"
md5sums=('df0d0582e4fcd0df15be413d4c8ecf75'
         'SKIP'
         '4d8a06e81d5f3ccfe12ddcdaed8bbfcf')

if ((WITH_CUDA)); then
    pkgname+=(maa-assistant-arknights-cuda)
    makedepends+=(cuda)
fi

prepare() {
    sed -e 's/35 50 52 60 61 70//g;' -i "${srcdir}/FastDeploy-${_fastdeploy_ref}/cmake/cuda.cmake"

    cd "${srcdir}/MaaAssistantArknights"

    git submodule init
    git config submodule.src/MaaUtils.url "${srcdir}/MaaUtils"
    git -c protocol.file.allow=always submodule update src/MaaUtils

    sed -e '/^find_package(fast/s/^/# /;' \
        -e '/maadeps/s/^/# /;' \
        -e 's/imgproc/imgproc calib videoio xfeatures2d/' \
        -e 's/COMPONENTS system/COMPONENTS process/'\
        -i CMakeLists.txt -i src/MaaUtils/MaaUtils.cmake

    sed -e '/copy_and_add_rpath_library(/s/^/# /;' \
        -e '/add_compile_options/s/^/# /;' \
        -i {,src/MaaUtils/}cmake/config.cmake
    sed -e '/maadeps/s/^/# /;' \
        -e 's/Boost::system/Boost::process/g;' \
        -i {,src/MaaUtils/}cmake/utils.cmake -i src/MaaCore/CMakeLists.txt

    sed -e '/MAADEPS_DIR/s/^/# /;' \
        -e '/system/s/^/# /;' \
        -i src/MaaUtils/MaaUtils.cmake
    sed -e 's/Boost::system//g' \
        -i src/MaaUtils/source/CMakeLists.txt

    cat <<_EOF >>CMakeLists.txt
add_subdirectory(\${fastdeploy_SOURCE_DIR} \${fastdeploy_BINARY_DIR} EXCLUDE_FROM_ALL SYSTEM)
target_include_directories(MaaCore SYSTEM PRIVATE \${fastdeploy_SOURCE_DIR})
install(TARGETS fastdeploy_ppocr MaaUtils)
_EOF

    # fix for boost 1.89
    cat <<_EOF >>src/MaaUtils/include/MaaUtils/IOStream/BoostIO.hpp
// #define BOOST_PROCESS_VERSION 1
#include <boost/process/v1/child.hpp>
#include <boost/process/v1/io.hpp>
#include <boost/process/v1/pipe.hpp>
#include <boost/process/v1/search_path.hpp>
#include <boost/process/v1/start_dir.hpp>
_EOF
    sed -e 's/address::from_string/make_address/g' \
        -e 's/\*ios\.rdbuf/ios\.socket/' \
        -i src/MaaUtils/source/IOStream/SockIOStream.cpp

    sed -e '4i #include <unordered_map>' \
        -i src/MaaCore/Config/Roguelike/RoguelikeMapConfig.h
    #sed -e '24i #include <cstring>' \
    #    -i src/MaaCore/./Utils/ExceptionStacktrace.hpp

    # opencv5
    sed -e '1i #include <opencv2/geometry.hpp>' \
        -i "${srcdir}/FastDeploy-${_fastdeploy_ref}/fastdeploy/vision/ocr/ppocr/utils/"{ocr_utils.h,ocr_postprocess_op.h} \
        -i "${srcdir}/MaaAssistantArknights/src/MaaUtils/include/MaaUtils/NoWarningCV.hpp" \
        -i "${srcdir}/MaaAssistantArknights/src/MaaCore/Vision/Roguelike/BlackFlow/EdgeDetector.cpp"

    sed -e 's/cv::BRISK/cv::xfeatures2d::BRISK/g;' \
        -e 's/cv::KAZE/cv::xfeatures2d::KAZE/g;' \
        -e 's/cv::AKAZE/cv::xfeatures2d::AKAZE/g;' \
        -i "${srcdir}/MaaAssistantArknights/src/MaaCore/Vision/FeatureMatcher.cpp"
}

build() {
    local _cmake_flags=(
        -DCMAKE_BUILD_TYPE=None
        -DUSE_MAADEPS=OFF
        -DINSTALL_RESOURCE=ON
        -DINSTALL_PYTHON=ON
        -DINSTALL_FLATTEN=OFF
        -DBUILD_SHARED_LIBS=ON
        -DCMAKE_POSITION_INDEPENDENT_CODE=ON
        -DCMAKE_INSTALL_PREFIX="$pkgdir"/usr
        -DMAA_VERSION="v$_pkgver"
        -DMAA_HASH_VERSION="v$_pkgver" # taken from ci workflow
        -Dfastdeploy_SOURCE_DIR="$srcdir"/FastDeploy-"$_fastdeploy_ref"
        -Dfastdeploy_BINARY_DIR="$srcdir"/build-FastDeploy
    )
    CXXFLAGS+=" -DBOOST_PROCESS_VERSION=1"
    
    CXXFLAGS+=" -fmacro-prefix-map=$srcdir=${DBGSRCDIR:-/usr/src/debug}/${pkgbase:?}"
    
    cmake -B build -S "MaaAssistantArknights" "${_cmake_flags[@]}"
    cmake --build build
    
    if ((WITH_CUDA)); then
        local _cmake_flags+=(
            -DWITH_CUDA=ON
            -DCUDA_DIRECTORY=/opt/cuda
            -DCUDAToolkit_ROOT=/opt/cuda
            -DCMAKE_CUDA_COMPILER=/opt/cuda/bin/nvcc
            -DCUDA_ARCH_NAME=Auto
        )
        
        source /etc/profile # for variables in /etc/profile.d/cuda.sh
        cmake -B build-cuda -S "MaaAssistantArknights" "${_cmake_flags[@]}"
        cmake --build build-cuda
    fi
}

_package() {
    cd "$pkgdir"/usr/
    mkdir -p share/"$_pkgname"
    mv Python resource share/"$_pkgname"
    ln -sr lib/* share/"$_pkgname"
}

package_maa-assistant-arknights() {
    pkgdesc="${_pkgdesc}"

    cmake --install "$srcdir"/build --prefix "$pkgdir"/usr
    
    _package
}

package_maa-assistant-arknights-cuda() {
    pkgdesc="${_pkgdesc} (with CUDA)"
    provides=(maa-assistant-arknights)
    conflicts=(maa-assistant-arknights)
    depends+=(cuda)

    cmake --install "$srcdir"/build-cuda --prefix "$pkgdir"/usr
    
    _package
}
