# Wesnoth Mobile developer journal

## 2026-12-10 to 2026-12-11 · Visual integration

- Terrain/UI first pass: `art/hd-terrain-and-ui` (`75a63e8`) contains 969 terrain replacements and 89 UI updates. Terrain work covered grass, roads, a subset of water, bridges, caves, settlements and pines. Asset paths, dimensions and alpha were retained in the native-size pack. Packaging checks are not Android play tests.
- Integrated review: `art/visual-integration-review` (`a86cc2a`) has the same 969 terrain replacements plus the jewel-enamel HUD, the campaign presentation and the Spearman pilot. Use the README crest at `images/logos/wesnoth-logo.webp`; the rejected wordmark is not a fallback. No rebrand.
- Spearman: isolated pilot `art/hd-spearman-sprites` (`8b572f5`). xBRZ 2× runs once per derived texture after team recoloring and compositing; the game reuses it from cache. Native size, anchors, timing and WML remain untouched. The shared projectile and all other units remain stock. [Pilot notes](spearman-hd-pilot.md) describe the existing checks.
- Desktop benchmark: SDL software renderer, 48 Spearmen with body and tint layers, clipped and flipped. Cached draw medians were 1.82–2.22 ms smoothed versus 0.91–1.25 ms native. Cold body+tint creation medians were 0.21–0.38 ms smoothed. The backing RGBA storage for a 70 × 74 body plus tint is 41,440 bytes native versus 165,760 bytes at 2×, before cache bookkeeping. This benchmark does not measure the whole game or a phone GPU.
- Art decision: use **thick black grid borders** for a classic tabletop wargame look. This supersedes earlier thin silver borders. Define terrain by the hex edges; don't invest in elaborate transition-piece sets. Tree canopies, rocks, reeds and fires may overlap cells and break up boundaries without obscuring paths or unit icons. Long-term direction is point-up, low-profile deformable hexes. The native grid and the browser proof of concept are separate.

See the [developer handoff](DEVELOPER_HANDOFF.md) before resuming.
