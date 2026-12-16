"""Stage the manifest, framework theme and Java source copy for a Play build."""
from pathlib import Path
import re
import shutil
import sys
from xml.etree import ElementTree as ET

app, work, logo = map(Path, sys.argv[1:4])
version_code, version_name, app_id = sys.argv[4:]
assert version_code.isdecimal() and 0 < int(version_code) <= 2100000000
android = "http://schemas.android.com/apk/res/android"
ET.register_namespace("android", android)
A = "{%s}" % android
root = ET.parse(app / "AndroidManifest.xml").getroot()
assert app_id in {"za.co.hacklaser.matriccompass", "za.co.hacklaser.matriccompass.preview"}
root.set("package", app_id)
root.set(A + "versionCode", version_code)
root.set(A + "versionName", version_name)
sdk = root.find("uses-sdk")
if sdk is None:
    sdk = ET.Element("uses-sdk")
    root.insert(0, sdk)
sdk.set(A + "minSdkVersion", "23")
sdk.set(A + "targetSdkVersion", "36")
application = root.find("application")
for k, v in {
    "label": "Matric Compass",
    "theme": "@style/CompassTheme",
    "icon": "@drawable/matric_compass_launcher",
    "debuggable": "false",
    "allowBackup": "false",
    "usesCleartextTraffic": "false",
}.items():
    application.set(A + k, v)
# Keep Activity.onBackPressed routing until the source has migrated to predictive back.
if application.get(A + "enableOnBackInvokedCallback") is None:
    application.set(A + "enableOnBackInvokedCallback", "false")
for activity in application.findall("activity"):
    if activity.get(A+"name") == ".MainActivity":
        activity.set(A+"name", "za.co.hacklaser.matriccompass.MainActivity")
ET.ElementTree(root).write(work / "AndroidManifest.xml", encoding="utf-8", xml_declaration=True)
(work / "res/values/themes.xml").write_text("""<resources>
<style name="CompassTheme" parent="android:style/Theme.Material.Light.NoActionBar">
<item name="android:windowLightStatusBar">true</item>
<item name="android:windowLightNavigationBar">true</item>
<item name="android:windowActionModeOverlay">true</item>
<item name="android:windowBackground">#FFFFFF</item>
</style>
</resources>""")
mark = re.search(r'<g id="mark">(.*?)</g>', logo.read_text(), re.S).group(1)
(work / "launcher.svg").write_text('<svg xmlns="http://www.w3.org/2000/svg" width="256" height="256" viewBox="0 0 256 256">'+mark+'</svg>')
shutil.copytree(app / "java", work / "java")
src = work / "java/za/co/hacklaser/matriccompass/MainActivity.java"
data = src.read_text()
if "getInsets(" not in data and "WindowInsetsCompat" not in data:
    anchor = "setContentView(web);"
    if data.count(anchor) != 1:
        raise SystemExit("Could not set system bar insets safely; review MainActivity.")
    # Android 16 enforces edge-to-edge. Pad the hosting view, not the HTML.
    data=data.replace(anchor, '''if (android.os.Build.VERSION.SDK_INT >= 35) {
            web.setOnApplyWindowInsetsListener((view, insets) -> {
                android.graphics.Insets safe = insets.getInsets(
                    android.view.WindowInsets.Type.systemBars()
                    | android.view.WindowInsets.Type.displayCutout()
                    | android.view.WindowInsets.Type.ime());
                view.setPadding(safe.left, safe.top, safe.right, safe.bottom);
                return android.view.WindowInsets.CONSUMED;
            });
        }
        setContentView(web);
        if (android.os.Build.VERSION.SDK_INT >= 35) web.requestApplyInsets();''')
    src.write_text(data)
