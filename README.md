# Stremio source for SideStore

A SideStore / AltStore Classic source for Stremio's official iOS app.

Stremio's own source only works in AltStore PAL. This repo copies its app info and points each version at the matching official IPA on `dl.strem.io`. Nothing is rehosted or modified. A GitHub Action checks for new versions every 6 hours.

Add this URL in SideStore → Sources → +:

```
https://raw.githubusercontent.com/h4rz/stremio-sidestore-source/main/source.json
```

Not affiliated with Stremio.
