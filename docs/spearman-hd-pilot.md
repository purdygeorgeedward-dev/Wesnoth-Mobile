# Spearman sprite pilot

This experimental branch runs 2× xBRZ edge smoothing on the Loyalist
Spearman's map sprite. It leaves the source PNGs and animation definitions
intact. Standing (including wounded), idle, melee and ranged poses, defense,
and death use the same timing, dimensions, anchors, and offsets. The shared
javelin projectile is not changed; neither are other units, portraits, item
icons, story scenes, or terrain.

The renderer keeps the logical canvas size and retrieves a separate enhanced
texture from the existing image cache. Recoloring and WML compositing run
before xBRZ, so no generated magenta pixels are presented to the color-key
stage. The tint mask gets the same edge treatment. The normal map clip,
including waterline and facing, is expressed in original canvas coordinates.
If a required enhanced texture is unavailable or the wrong size, both layers
fall back to native. The low-memory xBRZ path avoids allocating its full
color-distance lookup table; existing `~XBRZ(n)` users keep the default mode.

## Local regression checks

From the repository root, with a C++17 compiler, Python and Pillow:

```sh
T=tests/hd-sprites
B=$(mktemp -d)
c++ -std=c++17 -O2 -Isrc "$T/test-selection.cpp" -o "$B/test-selection"
"$B/test-selection"
c++ -std=c++17 -O2 -Isrc/xBRZ "$T/xbrz-cli.cpp" src/xBRZ/xbrz.cpp -o "$B/xbrz"
python3 "$T/test-frames.py" . "$B/xbrz"
```

The test fixture covers all 64 stock PNGs for this unit (58 unique active
WML body/effect references, plus six unused idle frames). The checks do not run
the Wesnoth WML interpreter. An optional SDL3 software-renderer check exercises
the actual engine texture wrapper on clipped and flipped 70×74 frames:

```sh
c++ -std=c++17 -O2 -ffunction-sections -fdata-sections -Isrc \
  $(pkg-config --cflags sdl3) "$T/test-sdl-clip.cpp" src/sdl/texture.cpp \
  src/sdl/rect.cpp src/log.cpp -Wl,--gc-sections $(pkg-config --libs sdl3) -o "$B/test-sdl-clip"
"$B/test-sdl-clip"
```

## In-game checks before expanding

- Compare the same map in builds from this branch and its parent. On desktop,
  `WESNOTH_HD_SPRITES=0` disables smoothing for a direct A/B.
- In landscape on Android, use red and blue Spearmen; view north and south
  standing loops, wounded poses, both attacks, defense and death. Watch the
  feet, spear tip, and shield across consecutive frames.
- In shallow water and during hit flashes or selection highlights, confirm
  the waterline and tint cover the same silhouette at several zoom levels.
- Check first-use frame time and memory after playing a crowded map. Do not
  broaden the filter to other units until those measurements look acceptable.

This is a renderer pilot, not a replacement asset pack or a released APK.
