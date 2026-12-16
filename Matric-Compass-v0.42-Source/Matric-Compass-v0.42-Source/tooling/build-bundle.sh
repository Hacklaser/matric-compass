#!/usr/bin/env bash
# Creates an unsigned Android App Bundle. Sign with the owner's upload key separately.
set -euo pipefail
here="$(cd "$(dirname "$0")" && pwd)"
app="$(realpath "${1:-"$here/../app"}")"
out="$(realpath -m "${2:-"$here/Matric-Compass-unsigned.aab"}")"
toolchain="$(realpath -m "${MC_TOOLCHAIN:-"$here/.toolchain"}")"
platform="${MC_PLATFORM_JAR:-"$toolchain/android-36/android.jar"}"
aapt2="${MC_AAPT2:-"$toolchain/aapt2"}"
app_id="za.co.hacklaser.matriccompass"
[[ "${MC_VARIANT:-release}" != preview ]] || app_id="$app_id.preview"
d8="${MC_D8:-"$toolchain/sdk-build-tools/d8"}"
ecj="${MC_ECJ_JAR:-"$toolchain/ecj.jar"}"
bundletool="${MC_BUNDLETOOL_JAR:-"$toolchain/bundletool.jar"}"
for p in "$platform" "$aapt2" "$d8" "$ecj" "$bundletool"; do [[ -f "$p" ]] || { echo "Missing tool: $p" >&2; exit 2; }; done
mkdir -p "$(dirname "$out")"
[[ ! -e "$out" ]] || { echo "Refusing to overwrite $out" >&2; exit 2; }
work="$(mktemp -d)"
trap 'rm -rf "$work"' EXIT
mkdir -p "$work"/{classes,dex,res/drawable,res/values}
python3 "$here/prepare-release.py" "$app" "$work" "$here/launcher-source.svg" "${MC_VERSION_CODE:-50}" "${MC_VERSION_NAME:-0.42-review3}" "$app_id"
XDG_CACHE_HOME="$work" XDG_CONFIG_HOME="$work" inkscape "$work/launcher.svg" --export-width=192 --export-filename="$work/res/drawable/matric_compass_launcher.png"
mapfile -d '' -t sources < <(find "$work/java" -name '*.java' -print0 | sort -z)
java -jar "$ecj" -proc:none -source 1.8 -target 1.8 -classpath "$platform" -d "$work/classes" "${sources[@]}"
mapfile -d '' -t classes < <(find "$work/classes" -name '*.class' -print0 | sort -z)
"$d8" --release --min-api 23 --lib "$platform" --output "$work/dex" "${classes[@]}"
aapt2="$(realpath "$aapt2")"
(cd "$work"; "$aapt2" compile --dir res -o compiled-res.zip)
platform="$(realpath "$platform")"
(cd "$work"; "$aapt2" link --proto-format -o res.apk --manifest AndroidManifest.xml -I "$platform" -A "$app/assets" compiled-res.zip)
python3 - "$work" <<'PY'
from pathlib import Path
from zipfile import ZipFile, ZipInfo, ZIP_DEFLATED
import sys
p = Path(sys.argv[1])
def write(out, name, data):
    info = ZipInfo(name, (2000, 1, 1, 0, 0, 0))
    info.compress_type = ZIP_DEFLATED
    out.writestr(info, data)
with ZipFile(p/'res.apk') as source, ZipFile(p/'base.zip','w') as module:
    for f in sorted(source.namelist()):
        if f == 'AndroidManifest.xml':
            write(module, 'manifest/' + f, source.read(f))
        elif f == 'resources.pb' or f.startswith(('res/', 'assets/')) and not f.endswith('/'):
            write(module, f, source.read(f))
    for f in sorted((p/'dex').glob('*.dex')):
        write(module, 'dex/' + f.name, f.read_bytes())
PY
java -jar "$bundletool" build-bundle --modules="$work/base.zip" --output="$work/release.aab"
java -jar "$bundletool" validate --bundle="$work/release.aab"
java -jar "$bundletool" dump manifest --bundle="$work/release.aab" > "$work/decoded-manifest.xml"
python3 - "$work/decoded-manifest.xml" "$app_id" <<'PY'
import sys
from xml.etree import ElementTree as ET
p=ET.parse(sys.argv[1]).getroot()
a='{http://schemas.android.com/apk/res/android}'
assert p.get('package') == sys.argv[2]
assert p.find('uses-sdk').get(a+'targetSdkVersion') == '36'
assert p.find('application').get(a+'debuggable') == 'false'
assert p.find('application').get(a+'allowBackup') == 'false'
assert p.find('application').get(a+'usesCleartextTraffic') == 'false'
assert {i.get(a+'name') for i in p.findall('uses-permission')} <= {'android.permission.INTERNET'}
print('Application ID, target API, permission set, backup, and cleartext settings verified')
PY
unzip -tq "$work/release.aab"
unzip -p "$work/release.aab" base/assets/index.html | cmp "$app/assets/index.html" -
mv "$work/release.aab" "$out"
sha256sum "$out"
