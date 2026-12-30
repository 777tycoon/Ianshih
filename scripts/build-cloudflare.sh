#!/usr/bin/env bash
set -euo pipefail

# Keep Cloudflare Pages and GitHub Actions on the locally validated toolchain.
hugo version | grep -Eq 'hugo v0\.171\.0(-| )'
[[ "$(uname -m)" == "x86_64" ]]
tools_dir="$(mktemp -d)"
archive="$tools_dir/dart-sass.tar.gz"
curl --fail --location --retry 3 \
  https://github.com/sass/dart-sass/releases/download/1.108.2/dart-sass-1.108.2-linux-x64.tar.gz \
  --output "$archive"
printf '%s  %s\n' '32d2eb5b83cbc180fce9657ff3c57401a9006c59eccfe0bfdde0aa755a66d42f' "$archive" | sha256sum --check -
tar -xzf "$archive" -C "$tools_dir"
export PATH="$tools_dir/dart-sass:$PATH"
[[ "$(sass --version)" == "1.108.2" ]]
if [[ "$(git rev-parse --is-shallow-repository)" == "true" ]]; then
  git fetch --unshallow
fi
hugo --gc --minify

test -f public/links/index.html
test ! -e public/p/stack-v4-feature-check/index.html
if grep -R -l -i -E 'player\.bilibili\.com|bili-user-fingerprint|s1\.hdslb\.com' public --include='*.html' --include='*.js'; then
  echo 'Unexpected Bilibili resource in production output' >&2
  exit 1
fi
