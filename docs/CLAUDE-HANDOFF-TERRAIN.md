# Claude handoff: Wesnoth Mobile / Essoth terrain

1. **Questions are not instructions.** Answer questions without changing code, behavior, settings, assets, or build and release state unless the owner separately directs the change.

Snapshot: 18 December 2026

## Aim and constraints
Use Battle for Wesnoth's terrain vocabulary as the compatibility target while building an original Essoth art set. The 2D map has to work with standalone raster art first. Keep procedural materials as counterparts for motion and variation, not a requirement to display a playable map. Use George's chosen renders as visual targets; starter/sample sheets are inputs only. **Do not schedule or start a render pass, integrate assets, or change the game without George's explicit approval.**

## What exists
- Source inventory pinned to Wesnoth upstream `fd1526d424e1105c3767506e2aefd11739f803b0`: **330 terrain definitions** with codes, aliases, symbols and WML paths; **6,490 terrain asset files** with exact paths and blob hashes. Ask George for those CSVs and the two archived settings/art kits; the assets are not committed here. File count includes variants, transitions and overlays; it is not a count of base terrain types.
- **Water and shoreline settings kit**: nine first-pass looks using the same animated water mesh, camera and light. Shallow water from George's reference sheet was the baseline. Per-look settings tune color, roughness, waves, normal strength, caustics, highlights and flow. Rocky river, ford, reef, reeds and kelp used separately seeded geometry to test placement; the current foam line is only a mask demonstration. Separate deep-ocean and desert calibration presets exist in review.
- **First land batch + coverage manifest**: meadow, forest, desert and tundra, each rendered both at an angle for review and exactly overhead for placement. Straight-alpha RGBA, ~~600 × 540, point-up hex~~ (superseded: see Hex orientation below), world radius 3, orthographic scale 7. The overhead art was rendered directly, not stretched. Separate forest density and animated-water proof assets also exist.
- The current coverage example uses *The Elves Besieged*, 1,624 map cells. It is a mapping aid, not an integration or device performance result.

## Approach: procedural plus raster (George, 18 Dec 2026, 6:44 PM MT)
George's account, because the earlier ChatGPT notes may be incomplete:
- **Goal:** replace as much of the hex terrain raster art as practical with procedural materials. This cuts the space spent on raster art and can make terrain look less repetitive.
- **Method used:** pick a high-quality rendered target image, then tune the procedural material settings until the result comes close to that target. ChatGPT spent about an hour per terrain doing this.
- **Results so far:** decent procedural results for **one form of water** and **one type of grass**. Sometimes the tuning matched the target well; other times it did not.
- **Decision:** the game uses a **combination**. Some terrain will be prerendered raster images and some will be procedural, chosen per terrain by which method reaches the target.

## Hex orientation: flat-top (George, 20 Dec 2026, 7:35 PM MT)
**Decision:** all new terrain art uses **flat-top hexes**, matching stock Wesnoth. The point-up 600 × 540 first land batch does not fit the game and is reference only.

**Why:** George prefers the look of point-up hexes, but the engine is built around flat-top hexes:
- The six hex directions are hard-coded as north, northeast, southeast, south, southwest, northwest (`src/map/location.hpp`). Point-up hexes have east and west neighbors instead of north and south.
- The odd-column offset appears in display, minimap, editor, map generator and vision code.
- About 16,600 lines of terrain-graphics WML, and every transition image is named by those directions (`dry-n`, `dry-ne`, and so on).
- Existing maps would convert only by turning them 90 degrees, changing every map's shape.
- Campaigns hold about 1,500 hard-coded `x=` positions plus event coordinates and directions that would need the same conversion.
- Multiplayer compatibility with stock Wesnoth maps and add-ons would be lost.

**Scale:** stock terrain tiles are 72 × 72 (`data/core/images/terrain/grass/green.png`). Use a whole multiple (for example 4x = 288 or 8x = 576) so transitions and overlays stay aligned. Final scale not chosen yet.

## Next approved slice only
Choose one terrain code and its actual target render. Compare silhouette, edges, palette and surface at map scale; adjust only the matching settings. Before integration, prepare overhead water, terrain-aware shore masks and separate canopy/rocks/reeds/roads/rivers/junction overlays. Check bridge orientation, banks, keeps and villages against real scenario rotations. Verify seams, transitions and fallback pixels on the sample map, then measure memory and performance on Android. Do not mark prototypes as shipped. The original Essoth campaign, good-versus-evil dynamic, and broader sound/music/art replacement are separate work.
