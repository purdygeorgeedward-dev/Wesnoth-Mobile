# Wesnoth Mobile developer handoff

**Parked while Krimble comes first.** No merge, Play release or Android approval comes from this snapshot. See the [developer journal](DEVELOPER_JOURNAL.md) for the chronology and test results.

## Source of truth

- [Combined visual review](https://github.com/purdygeorgeedward-dev/Wesnoth-Mobile/commit/a86cc2a379f6975c6f18e126a35947c6019abaeb) is the best checkpoint for seeing the assembled art. [Terrain/UI draft PR](https://github.com/purdygeorgeedward-dev/Wesnoth-Mobile/pull/1) is the smaller asset review. [Spearman pilot](https://github.com/purdygeorgeedward-dev/Wesnoth-Mobile/commit/8b572f54ceb7be841f60f7ba1fbe8ac660a36168) is the isolated renderer checkpoint.
- Preserve the user's portraits, small items, campaign logos and story scenes. Keep the original widescreen title composition and README crest. 2.5D browser demos are proofs of concept, not native game features; full 3D prop/unit conversion is deferred.

## When work resumes

1. For sprite validation, run [Android CI](https://github.com/purdygeorgeedward-dev/Wesnoth-Mobile/actions/workflows/android.yml) on the **Spearman pilot** branch; verify the checkout SHA and use that run's artifact. No pilot APK was verified. Use landscape on Galaxy A26 5G: both teams, first attack, repeated animations, waterline clipping, flipped poses, hit tint, memory and crowded-map smoothness. Compare with native; desktop can disable smoothing via `WESNOTH_HD_SPRITES=0`. Do not batch bake/recolor every sprite or enable the filter globally until measured on the phone.
2. Terrain: use *Heir to the Throne → The Elves Besieged* as the visual acceptance map. Inventory counted 536 deciduous-summer and 247 mixed-summer overlays there. Start with those canopy families and ground shadows, paired with a rich but quiet base; then hills, shore reeds and prop/fire layering as needed. Keep native anchors and transparency; check at game zoom. Keep the **thick black** board edges readable. Preserve the point-up requirement for the new map renderer without rotating native art in place.
3. For the 2.5D proof, the six-triangle hex mesh and camera are render-only; don't change pathfinding or terrain codes for appearances. Clouds belong high above the field, with small irregular forms, slow drift, a dense perimeter, nonplayable terrain beyond the map and a gradual fade to darkness. Keep central play space open.

Record APK SHA and handset evidence separately from mockups, renderer checks, and asset counts.
