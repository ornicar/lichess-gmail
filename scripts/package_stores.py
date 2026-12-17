#!/usr/bin/env python3
"""Build Chrome Web Store and Firefox Add-ons zip packages.

The unpacked manifest.json in the repo root stays valid for both browsers.
Each zip gets a manifest for one store, with manifest.json at the zip root.
"""

import argparse
import json
import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DIST = ROOT / "dist"

# Runtime files only. Store reviewers flag README, editor settings, and VCS metadata.
PACKAGE_FILES = [
    "background.js",
    "common.js",
    "inject.js",
    "styles.css",
    "options.html",
    "options.js",
    "popup.html",
    "popup.js",
    "dompurify.min.js",
    "mousetrap.min.js",
    "LICENSE",
    "icons/icon16.png",
    "icons/icon16-invert.png",
    "icons/icon32.png",
    "icons/icon32-invert.png",
    "icons/icon48.png",
    "icons/icon48-invert.png",
    "icons/icon128.png",
]


def load_manifest():
    with (ROOT / "manifest.json").open(encoding="utf-8") as fh:
        return json.load(fh)


def chrome_manifest(manifest):
    packaged = json.loads(json.dumps(manifest))
    packaged.pop("browser_specific_settings", None)
    action = packaged.get("action", {})
    action.pop("theme_icons", None)
    background = packaged.get("background", {})
    background.pop("scripts", None)
    if "service_worker" not in background:
        sys.exit("manifest.json is missing background.service_worker, which the Chrome package needs.")
    packaged["background"] = background
    return packaged


def firefox_manifest(manifest):
    packaged = json.loads(json.dumps(manifest))
    background = packaged.get("background", {})
    background.pop("service_worker", None)
    if "scripts" not in background:
        sys.exit("manifest.json is missing background.scripts, which the Firefox package needs.")
    gecko = packaged.get("browser_specific_settings", {}).get("gecko", {})
    if "id" not in gecko or "data_collection_permissions" not in gecko:
        sys.exit(
            "manifest.json is missing browser_specific_settings.gecko.id or "
            "data_collection_permissions, which the Firefox package needs."
        )
    packaged["background"] = background
    return packaged


TARGETS = {
    "chrome": ("lichess-gmail-chrome.zip", chrome_manifest),
    "firefox": ("lichess-gmail-firefox.zip", firefox_manifest),
}


def build(target, manifest):
    filename, transform = TARGETS[target]
    packaged = transform(manifest)
    missing = [name for name in PACKAGE_FILES if not (ROOT / name).is_file()]
    if missing:
        sys.exit("Missing extension files:\n" + "\n".join(missing))

    DIST.mkdir(exist_ok=True)
    destination = DIST / filename
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(
            "manifest.json",
            json.dumps(packaged, indent=2) + "\n",
        )
        for name in PACKAGE_FILES:
            archive.write(ROOT / name, arcname=name)
    print(f"{target}: {destination.relative_to(ROOT)} (version {packaged['version']})")


def main():
    parser = argparse.ArgumentParser(description="Build store zip packages.")
    parser.add_argument(
        "target",
        nargs="?",
        default="all",
        choices=["all", "chrome", "firefox"],
        help="which package to build (default: both)",
    )
    args = parser.parse_args()
    manifest = load_manifest()
    targets = ["chrome", "firefox"] if args.target == "all" else [args.target]
    for target in targets:
        build(target, manifest)


if __name__ == "__main__":
    main()
