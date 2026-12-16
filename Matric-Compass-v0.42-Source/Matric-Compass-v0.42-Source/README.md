# Matric Compass v0.42 — source handoff

This is the newest identified **private review build**, Android version **0.42-review3 / versionCode 50**. It was not pushed to the public download, live website or app stores. The public Android download verified at handoff is a separate v0.42 build (versionCode 49). No releases were changed to prepare this archive.

## Start here

- **Android source:** `app/`. Edit the web UI, data and client logic in `app/assets/index.html`; its CSS and JavaScript are inline. Native Android/WebView code is `app/java/za/co/hacklaser/matriccompass/MainActivity.java`. The manifest, guide videos and posters are included.
- **Browser review:** open `web/index.html`. Keep its `guide/` subfolder next to it. For local testing, from the extracted folder run `python3 -m http.server 8080 --directory web` and open `http://localhost:8080`. That preview does not deploy anything.
- **Catalogue:** `catalogue/updates.json` is the public signed feed as retrieved on 16 December 2026. `reviewed-catalogue.json` is the decoded data for inspection or editing. It has catalogue revision 11 and 38 funding records; future draft changes are not in this snapshot. The public verification key is included, not the private signing key. Changing the decoded JSON does not change the signed feed.
- **Cloudflare reference:** `cloudflare/` contains the exact published web HTML snapshot and the matching release's Worker source retained in the project. They are separate from the newer review UI. The Worker expects a configured MONITOR KV binding and reviewed data; no binding IDs, credentials, installed KV state or publish automation are bundled. Do not deploy over the live Worker to preview changes.
- **Design and QA:** `design/` has the dashboard preview and review notes. `tests/` includes UI regression checks, their fixture and a read-only live verification script. `tooling/` includes the original build workflow and the UI polish transform. The test banner is a mock, not a real ad integration.

## Build locally

The existing tooling uses Linux x86-64 (Windows users can use WSL), Bash, Python 3, a JDK, curl, unzip and Inkscape. Tools are downloaded into `tooling/.toolchain/`; they are not archived. From the extracted source root:

```sh
bash tooling/setup-toolchain.sh
mkdir -p build
bash tooling/build-bundle.sh app build/Matric-Compass-review-unsigned.aab
```

The AAB above is unsigned. For a separately installed test APK, configure a local test keystore using `MC_PREVIEW_KEY`, a password file using `MC_PREVIEW_PASS_FILE`, and the key alias using `MC_PREVIEW_KEY_ALIAS`, then run `bash tooling/build-test-apk.sh app build/Matric-Compass-preview.apk`. The test APK uses the package name `za.co.hacklaser.matriccompass.preview`. A differently signed APK cannot update a previously installed copy in place. For a future store update use the existing production package, correct signing setup and a higher version code, only after approval. Never commit or send keys or passwords alongside the code.

The UI regression test requires Python Playwright, Chromium and OpenSSL: `python3 tests/review.py`. Set `MC_TEST_BROWSER` if you want to use an existing Chrome/Chromium binary. Run `node tests/check-release.mjs` for a read-only check of the published web app and signed feed. The polish transform can be replayed from the saved input with `python3 tooling/apply-review-polish.py build/replayed-polish`; it creates comparison output and does not overwrite the Android or browser source.

This archive intentionally contains no installer, private signing keys, passwords, preview-access links, learner data, promotion contacts or publishing credentials. Keep it private if sharing with a developer.
