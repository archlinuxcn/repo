#!/bin/bash

set -e
set -o pipefail

if [[ -z "$1" ]]
then
    echo "$0 <version>"
    exit 1
fi

VERSION=$1

sed -i "s/^pkgver=.*/pkgver=$VERSION/" PKGBUILD
makepkg --printsrcinfo >| .SRCINFO
makepkg -f
git add .
git commit -m "update: version $VERSION"
echo '=== update complete, please use `git push` to push to the remote ==='
