# SideStore sources

My SideStore / AltStore Classic sources. A GitHub Action refreshes them every 6 hours.

Add either URL in SideStore → Sources → +.

## Stremio

```
https://raw.githubusercontent.com/h4rz/sidestore-sources/main/stremio.json
```

Stremio's own source only works in AltStore PAL. This one copies its app info and points each version at the matching official IPA on `dl.strem.io`. Nothing is rehosted or modified. Not affiliated with Stremio.

## Twitch (TwitchPlusK)

```
https://raw.githubusercontent.com/h4rz/sidestore-sources/main/twitch.json
```

Mirrors the [TwitchPlusK](https://github.com/Knoks1111/TwitchPlusK) source with one fix: its top-level `version` is a string, which SideStore rejects. Downloads still point to TwitchPlusK's own GitHub releases.
