#!/usr/bin/env bash
# Linux x86-64. Requires curl, unzip, sha1sum, sha256sum. Only fetches official tool releases.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
cache="${MC_TOOLCHAIN:-"$here/.toolchain"}"
mkdir -p "$cache"
cd "$cache"
get() {
  local file="$1" algorithm="$2" sum="$3"
  shift 3
  if [[ ! -f "$file" ]] || ! echo "$sum  $file" | "${algorithm}sum" --check --status; then
    rm -f "$file.download"
    local url
    for url in "$@"; do
      if curl -fLsS --retry 1 --connect-timeout 10 --max-time 180 "$url" -o "$file.download"; then break; fi
    done
    echo "$sum  $file.download" | "${algorithm}sum" -c
    mv "$file.download" "$file"
  fi
}
# SDK SHA1 entries are from Google's Android repository2-3 release manifest.
get platform.zip sha1 2c1a80dd4d9f7d0e6dd336ec603d9b5c55a6f576 https://dl.google.com/android/repository/platform-36_r02.zip
get build-tools.zip sha1 b0b6376977657e8ad9b969bacf4093601da2c6fb https://dl.google.com/android/repository/build-tools_r36_linux.zip
get bundletool.jar sha256 a099cfa1543f55593bc2ed16a70a7c67fe54b1747bb7301f37fdfd6d91028e29 https://github.com/google/bundletool/releases/download/1.18.3/bundletool-all-1.18.3.jar
aapt_version=8.13.2-14304508
get aapt2.jar sha256 839609d6d776d6dd60a02aa577d97193ce3e650cf1deaabf062321e23bbd6bf6 "https://dl.google.com/dl/android/maven2/com/android/tools/build/aapt2/$aapt_version/aapt2-$aapt_version-linux.jar" "https://dl.google.com/android/maven2/com/android/tools/build/aapt2/$aapt_version/aapt2-$aapt_version-linux.jar"
get ecj.jar sha256 01f5a92ac19bb2b3bf85e295a68f2c73c264369109158b566ce9b490af982948 https://repo.maven.apache.org/maven2/org/eclipse/jdt/ecj/3.39.0/ecj-3.39.0.jar
unzip -qo platform.zip 'android-36/android.jar'
unzip -qo aapt2.jar aapt2
chmod +x aapt2
sdkdir="$(python3 -c 'from zipfile import ZipFile; print(next(s.rsplit("/",1)[0] for s in ZipFile("build-tools.zip").namelist() if s.endswith("/d8")))' )"
[[ "$sdkdir" =~ ^android-[A-Za-z0-9._-]+$ ]] || { echo "Unexpected Android build-tools ZIP directory" >&2; exit 2; }
unzip -qo build-tools.zip "$sdkdir/d8" "$sdkdir/apksigner" "$sdkdir/lib/*" "$sdkdir/zipalign"
ln -sfn "$sdkdir" sdk-build-tools
echo 'Pinned Android build tools verified and ready.'
