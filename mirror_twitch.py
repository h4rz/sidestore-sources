"""Mirror the TwitchPlusK source in a form SideStore can read.

The upstream source sets the top-level "version" to a string ("2.0.6"),
but SideStore expects that field to be an integer source-format version,
so it refuses the whole source. Everything else is passed through as-is.
"""

import json
import urllib.request

UPSTREAM = "https://raw.githubusercontent.com/Knoks1111/TwitchPlusK/main/update.json"
SOURCE_URL = "https://raw.githubusercontent.com/h4rz/stremio-sidestore-source/main/twitch.json"


def main():
    with urllib.request.urlopen(UPSTREAM, timeout=30) as response:
        source = json.load(response)

    if not source.get("apps"):
        raise SystemExit("Upstream source has no apps; leaving twitch.json unchanged.")

    if not isinstance(source.get("version"), int):
        source.pop("version", None)
    source["sourceURL"] = SOURCE_URL
    source["identifier"] = "io.github.h4rz.twitchplusk-mirror"

    with open("twitch.json", "w") as f:
        json.dump(source, f, indent=2)
        f.write("\n")
    print("Wrote twitch.json")


if __name__ == "__main__":
    main()
