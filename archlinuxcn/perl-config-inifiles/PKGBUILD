# Maintainer: Donald Webster <fryfrog@gmail.com>
# Contributor: Phillip Smith <pkgbuild@phs.id.au>
# Contributor: TDY <tdy@gmx.com>
# Contributor: Max Nemeth <max.nemeth@gmail.com>

pkgname=perl-config-inifiles
pkgver=3.003000
pkgrel=1
pkgdesc="A Perl module for reading .ini-style configuration files"
arch=('any')
url="http://search.cpan.org/dist/Config-IniFiles/"
license=('GPL' 'PerlArtistic')
depends=('perl' 'perl-list-moreutils' 'perl-io-stringy')
makedepends=('perl-module-build')
options=('!emptydirs')
source=("http://search.cpan.org/CPAN/authors/id/S/SH/SHLOMIF/Config-IniFiles-$pkgver.tar.gz")
md5sums=('017c009abafe1e060ce3d4038bca62b9')

build() {
  cd "$srcdir"/Config-IniFiles-$pkgver
  unset PERL5LIB PERL_MM_OPT PERL_MB_OPT PERL_LOCAL_LIB_ROOT
  export PERL_MM_USE_DEFAULT=1 PERL_AUTOINSTALL=--skipdeps
  /usr/bin/perl Build.PL
  ./Build
}

check() {
  cd "$srcdir"/Config-IniFiles-$pkgver
  unset PERL5LIB PERL_MM_OPT PERL_MB_OPT PERL_LOCAL_LIB_ROOT
  export PERL_MM_USE_DEFAULT=1
  ./Build test
}

package() {
  cd "$srcdir"/Config-IniFiles-$pkgver
  unset PERL5LIB PERL_MM_OPT PERL_MB_OPT PERL_LOCAL_LIB_ROOT
  ./Build install installdirs=vendor destdir="$pkgdir"
}

# vim:set ts=2 sw=2 et:
