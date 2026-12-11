"""Build a SideStore/AltStore Classic source for Stremio's official IPA.

Stremio publishes an AltStore PAL source whose downloads are PAL-only manifests.
Its plain IPAs live on the same CDN, so this script keeps Stremio's metadata
and points each version at the matching official .ipa file.
"""

import json
import urllib.request

OFFICIAL_SOURCE = "https://dl.strem.io/apple/altstore/source.json"
IPA_URL = "https://dl.strem.io/apple/{version}b{build}/ios/stremio_iOS.ipa"
SOURCE_URL = "https://raw.githubusercontent.com/h4rz/stremio-sidestore-source/main/source.json"
MAX_VERSIONS = 5


def fetch_json(url):
    with urllib.request.urlopen(url, timeout=30) as response:
        return json.load(response)


def ipa_size(url):
    """Return the IPA's size in bytes, or None if the file isn't there."""
    request = urllib.request.Request(url, method="HEAD")
    try:
        with urllib.request.urlopen(request, timeout=30) as response:
            return int(response.headers["Content-Length"])
    except Exception:
        return None


def main():
    official = fetch_json(OFFICIAL_SOURCE)
    app = official["apps"][0]

    versions = []
    for v in app["versions"]:
        url = IPA_URL.format(version=v["version"], build=v["buildVersion"])
        size = ipa_size(url)
        if size is None:
            continue
        versions.append({**v, "downloadURL": url, "size": size})
        if len(versions) == MAX_VERSIONS:
            break

    if not versions:
        raise SystemExit("No official IPAs found; leaving source.json unchanged.")

    app = {k: v for k, v in app.items() if k != "marketplaceID"}
    app["versions"] = versions

    source = {
        "name": "Stremio (official IPA)",
        "identifier": "io.github.h4rz.stremio-sidestore-source",
        "sourceURL": SOURCE_URL,
        "subtitle": official.get("subtitle", ""),
        "description": "Stremio's official iOS app from dl.strem.io, repackaged as a SideStore source. Not affiliated with Stremio.",
        "iconURL": official.get("iconURL", ""),
        "website": official.get("website", ""),
        "tintColor": official.get("tintColor", ""),
        "apps": [app],
        "news": [],
    }

    with open("source.json", "w") as f:
        json.dump(source, f, indent=2)
        f.write("\n")
    print(f"Wrote {len(versions)} versions, latest {versions[0]['version']} ({versions[0]['buildVersion']})")


if __name__ == "__main__":
    main()
