# Essoth: Windblown Desert prototype

Art target: the renderer-produced **Desert Sands** tile on the **Essential Biomes** sheet from the Essoth procedural-materials conversation (original image 1000459371.webp, Library ID libfile_ce052c5581bc819196244e26af6e2b82). Starter sheets are inputs for the renderer only. Do not tune a material against a starter sheet. If no rendered target exists, mark the material untuned.

The prototype focuses on wind-shaped ridges, gold sand, and small groups of dark rocks and dry tufts. The output is top-down, whereas the target is an angled miniature. It does not reproduce the target's raised silhouette or cast shadows from full 3D geometry. All previews use the actual OpenGL ES 3 shader. The renderer creates no animation or Android build.

The four style controls are dune height, phase warp, ripple relief and plain-sand relief. Grade controls grid opacity, warmth, the radius of the preview map (zero disables its mask), and sun elevation offset. Use detail 1 for sand only, 2 to include rocks and tufts, or 0 to drop fine ripple work. The transparent PNG is a fallback sample, not a repeatable standalone texture. For seamless adjacent tiles, use one map seed and pass world coordinates continuously; never reseed per hex. Camera pan test at equal zoom: overlapping pixels agreed within 1 RGB level; a different seed changed the image. Tested on Mesa software; Android performance is unverified.

Example (Python + Pillow on a machine with EGL/GLES 3):
```sh
MESA_SHADER_CACHE_DISABLE=true python render_egl.py tile.png --size 1536 --seed 4417 --cx .64 --cy .24 --style .83 .72 1 1 --grade 0 .06 0 .10
MESA_SHADER_CACHE_DISABLE=true python render_egl.py map.png --size 1050 --height 890 --span 14 --field --seed 4417 --style .83 .72 1 1 --grade .23 .06 3 .10
```
