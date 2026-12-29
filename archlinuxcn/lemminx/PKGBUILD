# Maintainer: Bart Libert <bart plus aur at libert dot email>

pkgname=lemminx
pkgver=0.40.1
pkgrel=2
pkgdesc='Eclipse XML language server'
arch=(any)
url='https://github.com/eclipse-lemminx/lemminx'
license=('EPL-2.0')
depends=('java-runtime>=11' 'sh')
makedepends=(git maven 'java-environment>=11' strip-nondeterminism)
conflicts=(lemminx-bin)

# Built from git instead of the release tarball: the build generates
# git.properties from the repository, and lemminx needs that file at runtime.
source=("$pkgname::git+$url.git#tag=$pkgver"
        'launcher.sh')
sha512sums=('ddb5d2110b8f59c9c8656c4017aa314dfdb6b2c700bb66827fb109a083ffc2e3b685b34a3d4360fa39b6ad0589b8615b241bf4f373fc75cdbd03f6598d7ed9e9'
            '5c7d71cec147b89eafd0cd11d1665f802d501ed77940a42508cfdb9a319cfe2572d6f614837f422727150f223a1c2d7c0b22a5e77d462510bc8435dc426cfdf6')

_jar=org.eclipse.lemminx/target/org.eclipse.lemminx-uber.jar

_mvn() {
  mvn -B -Dmaven.repo.local="$srcdir/m2" "$@"
}

build() {
  cd "$pkgname"
  _mvn clean package -DskipTests

  # Strip non-deterministic information from the jar file (e.g. timestamps and filesystem ordering)
  # Required for reproducible builds
  strip-nondeterminism "$_jar"
}

check() {
  cd "$pkgname"
  # testVersion requires a version suffix such as -SNAPSHOT, so it always fails on releases
  _mvn test -Dtest='!PlatformTest#testVersion'
}

package() {
  cd "$pkgname"
  install -Dm644 "$_jar" "$pkgdir/usr/share/java/$pkgname/$pkgname-$pkgver.jar"
  install -Dm755 "$srcdir/launcher.sh" "$pkgdir/usr/bin/lemminx"
}
