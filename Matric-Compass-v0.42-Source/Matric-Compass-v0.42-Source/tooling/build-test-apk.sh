#!/usr/bin/env bash
# The test app uses a different application ID and signing key than Play.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
src="$(realpath "${1:-"$here/../app"}")"
out="$(realpath -m "${2:-"$here/Matric-Compass-Android-Preview.apk"}")"
toolchain="${MC_TOOLCHAIN:-"$here/.toolchain"}"
bundletool="${MC_BUNDLETOOL_JAR:-"$toolchain/bundletool.jar"}"
sign="${MC_APKSIGNER:-"$toolchain/sdk-build-tools/apksigner"}"
align="${MC_ZIPALIGN:-"$toolchain/sdk-build-tools/zipalign"}"
key="${MC_PREVIEW_KEY:?Set MC_PREVIEW_KEY to your local test keystore}"
pass="${MC_PREVIEW_PASS_FILE:?Set MC_PREVIEW_PASS_FILE to your local password file}"
alias="${MC_PREVIEW_KEY_ALIAS:-matric-compass-preview}"
[[ ! -e "$out" ]] || { echo "Refusing to overwrite $out" >&2; exit 2; }
[[ -r "$key" && -r "$pass" ]] || { echo 'Missing the previously used private preview signing key or password file' >&2; exit 2; }
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
MC_VARIANT=preview MC_VERSION_NAME="${MC_VERSION_NAME:-0.42-review3}" "$here/build-bundle.sh" "$src" "$work/preview.aab"
java -jar "$bundletool" build-apks --mode=universal --bundle="$work/preview.aab" --output="$work/preview.apks" --ks="$key" --ks-key-alias="$alias" --ks-pass="file:$pass" --key-pass="file:$pass"
unzip -p "$work/preview.apks" universal.apk > "$work/preview.apk"
"$sign" verify --verbose --print-certs "$work/preview.apk"
"$align" -c -P 16 4 "$work/preview.apk"
unzip -p "$work/preview.apk" assets/index.html | cmp "$src/assets/index.html" -
mkdir -p "$(dirname "$out")"
mv "$work/preview.apk" "$out"
sha256sum "$out"
