# Developer Log

Dated record of every push. Times are Mountain Time (El Paso).

## 2026-10-19 13:21 MDT — Startup screen: animated layered logo

**Files**
- `packaging/android/app/src/main/res/layout/activity_init.xml`: old static `wesnoth_icon` ImageView commented out; added `logo_stack` FrameLayout with `logo_shield` and `logo_title` layers.
- `packaging/android/app/src/main/java/org/wesnoth/Wesnoth/InitActivity.java`: added `layoutLogo()` and `playLogoIntro()`, called from `onCreate()`.
- `packaging/android/app/src/main/res/drawable-nodpi/splash_shield.webp`: copy of `images/logos/logo-bg.webp`.
- `packaging/android/app/src/main/res/drawable-nodpi/splash_title.webp`: copy of `images/logos/logo.webp`.

**Behavior**
- Shield starts 3.2× size, black, blurred (Android 12+), tilted 22° toward the camera. Over 900 ms it scales into place while brightening, sharpening and leveling, with a small overshoot settle.
- The title text then does the same over 750 ms, after a 100 ms gap.
- The message, progress bar and "Tap to Start" fade in over 400 ms after the title lands.
- The logo is sized to 80% of screen width, capped at 55% of screen height, so it works in portrait and landscape.
- All tuning constants sit at the top of the startup-intro block in `InitActivity.java`.

**Status:** not yet compiled. Needs an Oracle server build and a device test.

**Pending**
- Full-screen background art under the logo. Planned at 3840×3840 with key content in the center ~1650 px.
- Theme song at startup. Will be wired in when uploaded.

## 2026-10-24 11:49 MDT — Portrait filename fixes; README cleanup

**Portraits** (new art copied onto the names the game loads; uploaded originals kept)
- `Heir_To_The_Throne_Classic/images/portraits/`: `lisar_glad` → `lisar-glad`, `lisar_mad` → `lisar-mad`, `lisar_sceptre` → `lisar-sceptre`, `lisar_defeat` → `lisar-defeat`, `delfador_mentoring` → `delfador-mentoring` (all .webp). Replaces upstream art.
- `Descent_Into_Darkness/images/portraits/`: `dela_mad.webp` → `dela-mad.webp`.
- `Sceptre_of_Fire/images/portraits/`: `haldric-II.webp` → `haldric-ii.webp` (Android filenames are case-sensitive).
- `Heir_To_The_Throne/images/portraits/`: `lisar-defeated.webp` → `lisar-defeat.webp`; `isolde-old.webp` converted to `isolde-old.png` (code loads the .png).

**README.md**
- Status disclaimers commented out (top note, illustrations line, two Development Progress sentences, Building from Source sentence).
- Konrad image alt text now names each variant.

**Known, not fixed**
- `Heir_To_The_Throne_Classic/units/Tutorial_Warrior.cfg` and `Tutorial_Fighter.cfg` reference `portraits/konrad.webp`, which does not exist (same in upstream).

## 2026-10-24 13:39 MDT — Development journal added

**Files**
- `DEVELOPMENT_JOURNAL.md`: new. Running record of everything worked on and discussed (ideas, designs, decisions, open items). First entry covers Oct 24: battle cutscenes, 2.5D diorama map design (render passes, hex mesh, fog/sky/clouds, edge rings, build order), art plan, naming rules, work done.

**Update to earlier known issue**
- `portraits/konrad.webp` for the Classic tutorial units now exists (George's upload, commit `437be11`).

## 2026-10-24 13:44 MDT — Journal: music notes

**Files**
- `DEVELOPMENT_JOURNAL.md`: added a Music section to the Oct 24 entry (track inventory, campaign-only tracks, plan to replace all music after graphics).

## 2026-10-26 13:55 MDT — Roadmap

**Files**
- `ROADMAP.md`: new. Full plan, phases 0–9, from the Oracle build and phone playability through the mobile interface, art, battle scenes and the 2.5D map, to music and release.
- `DEVELOPMENT_JOURNAL.md`: Oct 26 entry with the roadmap and repo findings (app ID still `org.wesnoth.Wesnoth`; three README-linked docs missing; refork not yet compiled).

## 2026-10-26 14:38 MDT — Journal: sprite sheets and high-res sprites

**Files**
- `DEVELOPMENT_JOURNAL.md`: cutting AI sprite sheets into frames (process, risks, team-color remap) and the case for high-res sprites (engine support, cost, 2× proposal).

## 2026-10-26 14:53 MDT — Campaign logos and theme songs

**Files**
- `DEVELOPMENT_JOURNAL.md`: campaign_image can be a logo; plan for each campaign to open with its logo and a theme song (opening story part with `music=`).
- `ROADMAP.md`: Phase 3 item 7, campaign logos plus opening logo screen with theme song.

## 2026-10-26 14:55 MDT — Journal: logo and theme timing

**Files**
- `DEVELOPMENT_JOURNAL.md`: logos in progress; theme music after each campaign's story screens are done and it has been played.

## 2026-10-30 13:48 MDT — Priority: phone UI

**Files**
- `ROADMAP.md`: marked Phases 1–2 (phone UI) as top priority.
- `DEVELOPMENT_JOURNAL.md`: Oct 30 entry; noted Secrets of the Ancients `image=` points to the deleted `campaign-image.webp`.

## 2026-10-30 20:23 MDT — Journal: Secrets of the Ancients image resolved

**Files**
- `DEVELOPMENT_JOURNAL.md`: campaign image now matches `_main.cfg` (George's upload `1fde389`).

## 2026-10-30 20:26 MDT — Eastern Invasion: campaign image no longer mirrored

**Files**
- `data/campaigns/Eastern_Invasion/_main.cfg`: `image=` no longer ends in `~FL()`, so the new logo displays the right way round. Original line commented out above it.
- `DEVELOPMENT_JOURNAL.md`: campaign image naming notes and this change.

## 2026-10-30 21:36 MDT — Journal: The Deceiver's Gambit replaces Delfador's Memoirs

**Files**
- `DEVELOPMENT_JOURNAL.md`: Delfador's Memoirs dropped in favour of The Deceiver's Gambit; README section and logo done by George; open item for the in-game selection image.

## 2026-10-31 18:18 MDT — Wesnoth Mobile GUI theme started

**Files**
- `data/gui/themes/mobile/_main.cfg`: new theme, id `mobile` ("Wesnoth Mobile").
- `data/gui/themes/mobile/widgets/`: button_default, menu_button_default, text_box_default, slider_default, vertical_scrollbar_default, horizontal_scrollbar_default, each enlarged for touch.
- `data/gui/_main.cfg`: registers the Wesnoth Mobile theme.
- `src/preferences/preferences.cpp`: Android first launch uses the Wesnoth Mobile theme (desktop logic kept under `#else`).
- `ROADMAP.md`, `DEVELOPMENT_JOURNAL.md`: progress and the pixel-scale finding.

**Status:** wmllint clean; not compiled or run yet (no build server).


## 2026-10-31 18:25 MDT — History cleanup (force push)

- Private planning notes removed from `DEVELOPMENT_JOURNAL.md`, `ROADMAP.md`, `DEVELOPER_LOG.md` and from commit messages, across commits from 2026-10-24 13:50 onward. History on `master` was rewritten and force-pushed.
- Any other clone of this repo made before this push needs a fresh clone.
- Some commit hashes quoted in the journal from Oct 24 onward refer to the pre-cleanup commits.

## 2026-11-01 00:59 MDT — Phone pixel scale; phone main menu

**Files**
- `src/preferences/preferences.hpp`: Android minimum logical window 540×540 (desktop values kept under `#else`).
- `src/video.cpp`: Android automatic pixel scale keeps the short side ≥ 540 logical px (desktop logic kept under `#else`).
- `data/gui/themes/mobile/dialogs/title_screen.cfg`: new phone main menu, portrait and landscape layouts.
- `data/gui/themes/mobile/widgets/image_mobile.cfg`: `mobile_logo` image definition (logo capped at 480×160).
- `data/gui/themes/mobile/_main.cfg`: loads `dialogs/`.
- `DEVELOPMENT_JOURNAL.md`, `ROADMAP.md`: progress.

**Status:** wmllint clean; not compiled or run yet.

## 2026-11-01 07:22 MST — Mobile UI: campaign selection

**Files**
- `data/gui/themes/mobile/dialogs/campaign_dialog.cfg`: new, portrait and landscape layouts.
- `ROADMAP.md`: item 2 (Campaign selection) marked written.
- `DEVELOPMENT_JOURNAL.md`: entry added.

## 2026-11-01 08:37 MST — Smooth camera plan; momentum panning

**Files**
- `src/display.hpp`, `src/display.cpp`: momentum panning functions and state.
- `src/mouse_events.cpp`: drag pan feeds `pan_sample`.
- `src/mouse_handler_base.cpp`: touch down cancels, touch release starts the fling.
- `src/controller_base.cpp`: fling applied each frame; edge stops it.
- `ROADMAP.md`: "Smooth camera (2D now, 2.5D later)" plan.
- `DEVELOPMENT_JOURNAL.md`: entry.

**Status:** not compiled or run yet (no build server).

## 2026-11-01 12:56 MST — 2.5D normal map notes

**Files**
- `ROADMAP.md`: "Normal maps (investigated 2026-11-01)" under Phase 6.
- `DEVELOPMENT_JOURNAL.md`: entry.

**Status:** notes only, no code.

## 2026-11-01 13:19 MST — Decision: terrain-only normal maps

**Files**
- `ROADMAP.md`: normal map decision recorded in Phase 6.
- `DEVELOPMENT_JOURNAL.md`: entry.

**Status:** notes only, no code.

## 2026-11-01 13:20 MST — Cloud layer in art spec

**Files**
- `ROADMAP.md`: clouds added to Phase 4 spec; draw order and shadow notes in Phase 6.
- `DEVELOPMENT_JOURNAL.md`: entry.

**Status:** notes only, no code.

## 2026-11-01 13:22 MST — Campaign portraits complete

**Files**
- `DEVELOPMENT_JOURNAL.md`: entry.

**Status:** notes only, no code.

## 2026-11-01 13:24 MST — Core portraits progress

**Files**
- `DEVELOPMENT_JOURNAL.md`: entry.

**Status:** notes only, no code.

## 2026-11-01 13:24 MST — Plan note

**Files**
- `DEVELOPMENT_JOURNAL.md`: entry.

**Status:** notes only, no code.

## 2026-11-01 15:40 MST — Backdrop crop method decision

**Files**
- `DEVELOPMENT_JOURNAL.md`: entry.

**Status:** notes only, no code.

## 2026-11-02 22:28 MST — Portrait renames to match stock file names

**Files**
- 11 new portraits renamed over the stock file of the same portrait so the WML loads them: Liberty/dommel, Son_Of_The_Black_Eye/kapoue-angry, The_Deceivers_Gambit/lionel-old and methor-old, The_Rise_Of_Wesnoth/addroran, core humans/javelineer, nagas/naga-mace_warrior1-3, undead/bone-shooter, undead/skeletal_rider.
- Old misspelled names removed (drommel, kapoue_angry, lionel_old, methor_old, addoran, javelinier, naga-mace-warrior1-3, bone-shoiter, skeletal-rider).

**Status:** file renames only, no code. Not built or run.

## 2026-11-08 10:53 MST — Difficulty selection screen (mobile theme)

**Files**
- `data/gui/themes/mobile/dialogs/campaign_difficulty.cfg`: new. Portrait (base resolution): title, message, tall difficulty rows, Play and Cancel side by side. Landscape (800x400 and up): title, message and buttons left, rows right. Widget ids kept from the default theme (title, message, listbox, icon, victory, label, ok, cancel). Row padding raised from 5 to 10 for touch.
- `ROADMAP.md`: screen 3 marked written.

**Status:** written, not built or run. Tag balance and widget ids checked by script only.

## 2026-11-08 10:57 MST — Story screen (mobile theme)

**Files**
- `data/gui/themes/mobile/dialogs/story_viewer.cfg`: new. Portrait: tall text panel at the bottom (at least 260 logical px, a third of the screen), with Back / Skip / Next as a row of touch-size buttons under the text (the default theme's two 128 px arrows would take 256 of 540 px of width). Landscape: default layout (arrows at the sides, Skip under the text), text panel at least 170 px and 2/7 of the screen height.
- `ROADMAP.md`: screen 4 marked written.

**Status:** written, not built or run. Tag balance and widget ids checked by script only. The stacked_widget layer order (spacer, panel, controls) is kept because story_viewer.cpp reads text_panel from the background layer.

## 2026-11-08 11:08 MST — Character dialogue screens (mobile theme)

**Files**
- `data/gui/themes/mobile/dialogs/wml_message.cfg`: new. Replaces the windows wml_message_left, wml_message_right and wml_message_double, each with a landscape and a portrait layout. Six new window definitions (mobile_wml_message_{left,right,double}_{landscape,portrait}).
- `ROADMAP.md`: screen 5 marked written. `DEVELOPER_LOG.md`: corrected a wording slip in the story screen entry ("3.5th" should read 2/7).

**What changed from the default theme:** the default scales a portrait by width/500, assuming ~400 px stock portraits. The replacement portraits are about 1000 to 1500 px, which would draw far too large. Each portrait is now fitted (aspect kept) into a fixed box: landscape 34% of the game width by 88% of the window height (27% wide each for two portraits); portrait 62% of the width by 38% of the screen height (46% by 30% for two). The dialog cannot know the image size, so it reserves the box and the window definition draws the image inside it using image_original_width and image_original_height. Portrait layout: window fills the lower 74% of the screen, portrait box on top inside the text panel, message, input list and OK underneath. Message and input widgets are copies of the default ones with 10 px borders.

**Status:** written, not built or run. wmllint reports nothing; tag balance checked by script. Risk: macros with arguments inside quoted formulas were written from the default theme's patterns but have not been through the real WML preprocessor.

## 2026-11-08 11:10 MST — Objectives and confirmation dialogs (mobile theme)

**Files**
- `data/gui/themes/mobile/dialogs/transient_message.cfg`: new. Scenario objectives are shown with this dialog (play_controller::show_objectives), as are many short notices. Portrait and landscape resolutions; width is the screen width minus 20 (at most 900 in landscape) instead of a fixed 800, 10 px borders, height capped to the screen. Click anywhere to close, as before. The message must stay a label (the engine registers it as one), so a very long message is cut off rather than scrolled.
- `data/gui/themes/mobile/dialogs/message.cfg`: new. Confirmation and notice dialog with up to four buttons (left_side, ok, cancel, right_side). Portrait: nearly full width, buttons stacked and full width. Landscape: buttons in one row at the right, 10 px borders.
- `ROADMAP.md`: screens 6 and 19 marked written.

**Status:** written, not built or run. wmllint reports nothing; tag balance checked by script. The macro for the buttons passes an empty argument `()` for the two buttons that have no fixed label.

## 2026-11-08 11:11 MST — Units dialog: recruit, recall and unit list (mobile theme)

**Files**
- `data/gui/themes/mobile/dialogs/units_dialog.cfg`: new. One window (units_dialog) serves recruit, recall, the unit list and debug unit creation. Portrait: fills the screen; title, search, the list (all spare height), the preview pane under it, the gender/variation row, then two rows of full-width buttons. Landscape: fills the screen; title and search on one row, preview pane left and list right, then one row of buttons (help at left; dismiss, rename, favorite, ok, cancel at right). The default theme window can be 750 tall and does not fit a 540 tall landscape screen.
- `ROADMAP.md`: screens 7, 8 and 11 marked written.

**Kept on purpose:** the list (header, sort toggles and row template, macro _GUI_RECALL_LIST) is copied unchanged from the default theme, because units_dialog.cpp registers a sort option for every header column id. Only the row padding changed (8 instead of 5). Wide rows scroll sideways in portrait.

**Status:** written, not built or run. wmllint reports nothing; tag balance checked by script. Risk: the preview pane has a natural size that may be tall; in portrait it is placed under the list, and if it is too tall the list gets squeezed.

## 2026-11-08 11:12 MST — Attack selection dialog (mobile theme)

**Files**
- `data/gui/themes/mobile/dialogs/unit_attack.cfg`: new. Portrait: fills the screen; attacker panel above defender panel, weapon list takes the spare height, Attack and Cancel side by side, Damage Calculation as a full-width row under them. Landscape: fills the screen; panels side by side as in the default theme, weapon list under them, one row of buttons (Damage Calculation at the left, Attack and Cancel at the right) so it fits 540 tall.
- `ROADMAP.md`: screen 9 noted: attack selection written, the damage prediction dialog is not done.

**Status:** written, not built or run. wmllint reports nothing; tag balance checked by script. The weapon list is the default theme's with 8 px borders. Widget ids match unit_attack.cpp.

## 2026-11-08 11:16 MST — Load game and save game dialogs (mobile theme)

**Files**
- `data/gui/themes/mobile/dialogs/game_load.cfg`: new. Portrait: fills the screen; title, saves folder row, search box, saved games list and details pane share the spare height, then toggles with Delete, then Load and Cancel as full-width buttons. Landscape: fills the screen; left column title, saved games list and folder row; right column search box, details pane and option toggles; one bottom row with Delete at the left and Load and Cancel at the right. The default window is two columns and up to 850 tall, which does not fit a phone. All widget ids the engine requires are kept. The widget blocks (list, folder row, details pane, toggles, buttons) were copied from the default theme by script; the saved games list has 8 px row padding instead of 5.
- `data/gui/themes/mobile/dialogs/game_save.cfg`: new. Placed at the TOP of the screen because the on-screen keyboard covers the lower half; the default theme centers it, which puts the name box under the keyboard. Portrait: nearly full width, Save and Cancel as equal buttons side by side. Landscape: up to 900 wide, buttons at the right.
- `ROADMAP.md`: screens 13 and 14 marked written.

**Status:** written, not built or run. wmllint reports nothing; tag balance checked by script. Not covered: the game_save_message and game_save_oos windows (small prompts) still use the default theme.

## 2026-11-08 11:18 MST — Preferences dialog (mobile theme)

**Files**
- `data/gui/themes/mobile/dialogs/preferences.cfg`: new. The six pages are the default theme's, included unchanged from `data/gui/themes/default/dialogs/preferences/`. The default window is up to 650 tall and its pages do not scroll, so on a 540 tall landscape screen the lower part of each page would be cut off. Now: the window fills the screen in both orientations; the tab container sits inside a scrollbar_panel so a page taller than the screen scrolls; portrait uses the existing "horizontal" tab container (page tabs in a row across the top) so the page gets the full width; landscape keeps the vertical tab list on the left. Bottom buttons have 10 px borders. The macros the pages use were copied from the top of the default preferences.cfg (it removes them at its end) and removed again at the end of this file.
- `ROADMAP.md`: screen 15 marked written.

**Status:** written, not built or run. wmllint reports nothing; tag balance checked by script. Risks: (1) the engine finds the tab container by id "pager" inside a scroll panel, which I expect to work (find_widget recurses) but have not confirmed in tab_container.cpp; (2) pages are wider than 540 in portrait and will scroll sideways.

## 2026-11-08 11:19 MST — Help browser (mobile theme)

**Files**
- `data/gui/themes/mobile/dialogs/help_browser.cfg`: new. The default window is a fixed 1350x800 centered, larger than a phone in either orientation. Landscape: fills the screen; topic tree at the left; at the right the title/contents/back/next/search row, the scrollable text and Close. Portrait: fills the screen, stacked: the top row, the topic tree, the scrollable text, Close as a full-width button. The Contents toggle hides the tree (the engine toggles the tree panel) so the text can use the whole screen. The tree, top row, text panel and Close button were copied from the default theme by script; ids unchanged.
- `ROADMAP.md`: screen 16 marked written.

**Status:** written, not built or run. wmllint reports nothing; tag balance checked by script. Risk: in portrait the tree and the text share the height equally until Contents is pressed.

## 2026-11-08 11:20 MST — Damage calculations dialog; roadmap checks for screens 10, 12, 17, 18

**Files**
- `data/gui/themes/mobile/dialogs/attack_predictions.cfg`: new. Fills the screen in both orientations. The two data columns (attacker, defender) are inside a scrollbar_panel so they scroll when too tall for the screen. Landscape: attacker and defender side by side as in the default theme. Portrait: attacker above defender (two columns would get only about 250 px each). Close is a full-width button in portrait, at the right in landscape. The column macros are copied unchanged from the default theme.
- `ROADMAP.md`: screen 9 both halves written. Screens 10, 12, 17 and 18 re-examined in the source: 10 is the help browser (screen 16); 12 is not a GUI2 dialog (it belongs to the in-game theme, 2c); 17 and 18 are the transient message dialog (screen 6). Notes in the roadmap explain each.

**Status:** written, not built or run. wmllint reports nothing; tag balance checked by script.

## 2026-11-08 11:31 MST — Create game / map settings dialog (mobile theme), last of the 20 screens

**Files**
- `data/gui/themes/mobile/dialogs/mp_create_game.cfg`: new. The default theme has three size variants (1200x700, 900x700 switched off, 800x600), all at least 600 tall, so on a 540 tall landscape screen the engine falls back to the 800x600 one (it picks the closest variant when none fits: gui_definition.cpp, get_best_resolution). That variant is full screen and tabbed but cannot show a whole page. This file is based on it with two changes: the pages (stacked_widget "pager") are inside a scrollbar_panel so a page taller than the screen scrolls; landscape (window 800x400 and up) keeps the header as one row, portrait (base resolution) puts the tab bar on its own row under the title. Widget ids and all macros are unchanged (macros copied from the default file, removed again at the end of this one). The window definition "mp_create" comes from the default theme.
- `ROADMAP.md`: screen 20 marked written.

**Status:** written, not built or run. wmllint reports nothing; tag balance checked by script. Risk: the engine looks up the pager inside a scroll panel; I expect find_widget to recurse but have not confirmed it in mp_create_game.cpp.

## 2026-11-08 11:39 MST — Additional mobile dialogs from the full dialog scan

**Files (all in `data/gui/themes/mobile/dialogs/`)**
- `drop_down_list.cfg`: drop-down menu popup. Same as the default, with taller rows (9 px padding instead of 5) for touch. Its height formula already adapts to the free space above or below the button.
- `unit_advance.cfg`: level-up choice. Portrait: choice list on top (spare height), preview below, full-width OK. Landscape: fills the screen with the default arrangement (preview left, list right). The default window can be 700 tall.
- `edit_text.cfg`, `edit_label.cfg`, `prompt.cfg`: copies of the default dialogs placed at the top of the screen because the on-screen keyboard covers the lower half; width capped to the screen (at most 900).
- `wml_error.cfg`, `language_selection.cfg`, `sp_options_configure.cfg`: copies with the 600 to 900 wide and 600 to 800 tall caps replaced by the screen size minus 20.
- `ROADMAP.md`: new list of additional dialogs with what is written, what needed no change (surrender_quit, game_save_overwrite, game_delete) and what is still to do.

**Status:** written, not built or run. wmllint reports nothing; tag balance checked by script. The size-cap changes assume maximum_width and maximum_height accept formulas, as they do in the dialogs written earlier today.

## 2026-11-08 12:36 MST — Mobile dialogs, second batch (statistics and Tier 2)

**Files (all in `data/gui/themes/mobile/dialogs/`)**
- `statistics_dialog.cfg`, `game_stats.cfg`: copies of the default dialogs. The window fills the screen (the defaults are centered with height caps of 500 and about 750) and the middle part (the statistics lists; the game status pager) is inside a scrollbar_panel so it scrolls instead of being cut off. The title row, tab bar and buttons stay in view. One layout serves both orientations.
- `achievements_dialog.cfg`, `game_version.cfg`, `label_settings.cfg`, `theme_list.cfg`, `simple_item_selector.cfg`: copies with the size caps (up to 1200 wide, 600 to 750 tall) replaced by the screen size minus 20, at most 900 wide.
- `ROADMAP.md`: additional dialog list updated. end_credits, loading_screen and outro need no change (already full screen).

**Status:** written, not built or run. wmllint reports nothing; tag balance checked by script. Risks: the engine looks up the pager in game_stats inside a scroll panel (expected to work: find_widget recurses); text in game_version may wrap more at 900 wide than at the default 1200.

## 2026-11-08 13:51 MST — Tooltips checked, no change written

**Files**
- `ROADMAP.md`: tooltip entry updated.

**Findings:** tooltip_floating and tooltip_large place themselves from the screen size and the pointer position (formulas choose Above, Below or TooBig and keep the tooltip on screen), so no layout change is needed for the phone screen. Unknown without running the game: whether a tap or long press on Android makes the tooltips appear (they depend on pointer hover). Text for keyboard shortcuts will not be useful on a phone.

**Status:** notes only, no code.

## 2026-11-08 13:57 MST — In-game theme (2c)

**Files**
- `data/themes/mobile.cfg`: new theme "Wesnoth Mobile" (id Mobile). Two resolutions, landscape first because the engine takes the first one that fits the screen (theme.cpp, theme::set_resolution): landscape 1000x480 and up, portrait 480x1000 and up. Top bar 48 high; bottom bar 60 high (portrait: two bottom bars). Elements use plain coordinates and anchors: a left or top anchored one stretches with the extra screen size, a right or bottom anchored one moves with it (theme.cpp, theme::object::location), so the same file fits the A26 at about 1170x540 and 540x1170 logical pixels.
- `images/buttons/mobile/button-96*.png`, `button-112*.png` (normal, pressed, active, active-pressed, touched): the stock large button (168x44) cut into a 9-slice and resized by script. Buttons draw at their image size (button.cpp, calculate_size), so a 44 high image is the touch target (88 px on the A26).
- `data/core/images/themes/mobile/top-bar.png`, `bottom-bar.png`: flat placeholder panel tiles (dark brown with a thin gold edge line).
- `src/preferences/preferences.cpp`: on Android, prefs::theme() returns "Mobile" instead of "Default" when no theme has been chosen. The old line is kept inside the #else branch.
- `ROADMAP.md`: 2c updated with what is written and what is not.

**Status:** written, not built or run. wmllint reports nothing; tag balance and duplicate ids checked by script. Risks: (1) the theme parser has never seen this file, so a typo shows up as a theme load error when the game starts; (2) the logical screen size reported by Android may be a little smaller than 1170x540, so the 1000x480 minimum was chosen with room to spare; (3) a phone that already saved a theme choice keeps the old one.

## 2026-11-08 15:53 MST — Android launcher icon from the transparent logo

**Files (all under `packaging/android/app/src/main/res/`)**
- `mipmap-mdpi`, `-hdpi`, `-xhdpi`, `-xxhdpi`, `-xxxhdpi`/`wesnoth_icon.png` (48, 72, 96, 144, 192 px): the stock Wesnoth icon replaced by the shield-and-swords art (`images/logos/logo-bg.png`, alpha trimmed) at 80% of the square, on the dark blue #343D4D.
- `drawable/wesnoth_logo.png`: adaptive-icon foreground, now 432x432 (was 108x108), art at 60% of the square so it sits inside the 66% safe zone that Android keeps when it crops to a circle or squircle.
- `drawable/wesnoth_logo_bw.png`: monochrome version for themed icons, 432x432, black from the logo's alpha.
- `mipmap-anydpi-v26/wesnoth_icon.xml`: adaptive background changed from colorAccent (tan #DFBE7E) to colorPrimary (dark blue); the old line is kept as a comment.
- `ROADMAP.md`: 2d app icon line updated.

**Status:** images generated and viewed on a contact sheet; not built or run. Not covered: `drawable/wesnoth_icon.png` (441x198, the old static logo, only referenced from a commented-out block) and the in-game window icon (`data/core/images/wesnoth-icon.png`, already George's 128x128 icon).

## 2026-11-08 16:26 MST — Logo-free splash backgrounds on the title screen

**Files**
- `data/core/images/maps/splash-landscape.webp` (2400x1080), `splash-portrait.webp` (1080x2400), `splash-square.webp` (2400x2400): George's logo-free splash art, converted to WebP at quality 90 (0.6, 0.65 and 1.27 MB) from his landscape PNG, portrait PNG and the lossless square WebP.
- `data/gui/themes/mobile/dialogs/title_screen.cfg`: the title screen window definition now draws one splash image stretched to the window, chosen by the window shape (wider than 1.25x the height: landscape; taller than 1.25x the width: portrait; otherwise square). The two stock images it used before (`maps/background.webp` and `maps/titlescreen.webp`) are kept as comments.
- `ROADMAP.md`: 2d background line updated.

**Not used:** `logo-icon-1024` (PNG and WebP, 1024x1024): it is the shield and swords with the title text and a soft shadow, so the launcher icon built from the shield-only logo (`images/logos/logo-bg.png`) was left as it is. The splash images with the logo baked in are kept for the Android start-up screen, not wired yet.

**Status:** written, not built or run. wmllint reports nothing. The image name is a formula (an if chain), which the canvas accepts (canvas.cpp evaluates names in parentheses as formulas), but I have not seen it load. The menu, tips and animated logo are drawn over the faces; the layout may need changes once seen on the phone.

## 2026-11-08 16:36 MST — Title screen background: cover instead of stretch

**Files**
- `data/gui/themes/mobile/dialogs/title_screen.cfg`: the splash background is no longer stretched to the window. It keeps its shape, is scaled by the larger of (window height / image height) and (window width / image width), and is centered, so what does not fit spills off the edges (new macro _GUI_COVER_RATIO, modeled on the default theme's _GUI_BG_RATIO). The previous stretched image block is kept as a comment.
- `ROADMAP.md`: 2d background line updated.

**Check by arithmetic:** window 1170x540 (landscape) draws the image 1200x540 at x -15, so 15 logical px are cut off each side; window 540x1170 (portrait) draws 540x1200 at y -15; square images are used for near-square windows. A window of the exact image shape is not cropped at all.

**Status:** written, not built or run. wmllint reports nothing. Risk: the image x and y are negative; the canvas passes them straight to the blit, which clips to the window, but I have not seen it draw.

## 2026-11-08 16:38 MST — Splash backgrounds restored to George's own files

**Files**
- `data/core/images/maps/splash-landscape.webp`, `splash-portrait.webp`, `splash-square.webp`: replaced my re-encoded quality-90 copies with byte-for-byte copies of the files George uploaded (`splash-horizontal-background.webp`, `splash-vertical-background.webp` and the lossless `splash-square-background.webp`, 3.1, 3.4 and 8.3 MB). The files are only renamed, not altered; md5 checked against the uploads.
- `ROADMAP.md`: note added.

**Why:** the earlier commit converted George's images without being asked. His assets are not to be re-saved, resized or converted.

**Still derived from his art (his originals untouched):** the Android launcher icons (resized and composited from `images/logos/logo-bg.png`). Android needs fixed sizes, so those are generated, but only on request.

**Status:** files copied; not built or run.

## 2026-11-08 18:14 MST — Launcher icons replaced with George's own files

**Files (all under `packaging/android/app/src/main/res/`; exact copies of the files George uploaded, only renamed, md5 checked)**
- `mipmap-mdpi/wesnoth_icon.png` (48x48), `mipmap-hdpi` (72x72), `mipmap-xhdpi` (96x96), `mipmap-xxhdpi` (144x144).
- `drawable/wesnoth_logo.png` (432x432, adaptive icon foreground) and `drawable/wesnoth_logo_bw.png` (432x432, single-color version for themed icons).

**Still mine, to be replaced:** `mipmap-xxxhdpi/wesnoth_icon.png` (192x192, generated from `images/logos/logo-bg.png`) until George supplies his 192x192. The adaptive icon background in `mipmap-anydpi-v26/wesnoth_icon.xml` is still the dark blue I chose (colorPrimary), until George gives the color he wants.

**Not placed:** a 432x432 colour shield that fills most of the square; George has not said what it is for.

**Status:** files copied; not built or run.

## 2026-11-08 18:18 MST — 192 launcher icon from George's own file

**Files**
- `packaging/android/app/src/main/res/mipmap-xxxhdpi/wesnoth_icon.png` (192x192): exact copy of George's `shield-192.png`, replacing the one I had generated. md5 checked.
- Already in place and byte-identical to George's new uploads (names now known): `shield-48.png` (mdpi), `shield-72.png` (hdpi), `shield-96.png` (xhdpi), `shield-144.png` (xxhdpi), `shield432b.png` (drawable/wesnoth_logo.png, the 432 foreground scaled into the 66% area), `shield432b-gold.png` (drawable/wesnoth_logo_bw.png, single color).
- Not placed: `shield432.png` (432x432, the larger version he made first).

**Still mine:** the adaptive icon background (dark blue colorPrimary, set in `mipmap-anydpi-v26/wesnoth_icon.xml`) until George gives the color he wants. No generated icon images remain in the launcher set.

**Status:** files copied; not built or run.

## 2026-11-08 18:26 MST — Adaptive icon background set to black

**Files**
- `packaging/android/app/src/main/res/mipmap-anydpi-v26/wesnoth_icon.xml`: the adaptive icon background is now `@color/black` (#000000, already defined in values/colors.xml) instead of colorPrimary (dark blue, my earlier choice). The old lines are kept as comments. Foreground is still George's `drawable/wesnoth_logo.png` and the themed-icon layer his `drawable/wesnoth_logo_bw.png`.
- No image files changed. George's `adaptive.png` and `adaptive.webp` (432x432, shield already on opaque black) were not added to the repo: the background is a color, the shield layer stays transparent.

**Status:** XML edited and parsed; not built or run, so the icon has not been seen on a phone.

## 2026-11-11 07:08 MST — Force Mobile theme on Android

**Files**
- `src/gui/gui.cpp`: `switch_theme` parameter renamed `requested_theme_id`; under `__ANDROID__` the theme id is always `"mobile"` (requested id ignored); other platforms use the requested id as before. Nothing deleted.
- `ROADMAP.md`: note added to the in-game theme item (2c).
- `DEVELOPMENT_JOURNAL.md`: entry added.

**Status:** edited only; not compiled or run.

## 2026-11-11 10:58 MST — Quattrocento default font

**Files**
- `fonts/Quattrocento-Regular.ttf`, `fonts/Quattrocento-Bold.ttf`, `fonts/Quattrocento-OFL.txt`: added.
- `fonts/COPYING`: Quattrocento license entry added.
- `data/hardwired/fonts.cfg`: `family_order` set to Quattrocento; Lato line commented out. Nothing deleted.
- `DEVELOPMENT_JOURNAL.md`: entry added.

**Status:** edited only; not compiled or run.

## 2026-11-11 14:20 MST: linear texture filtering

**Files**
- `src/picture.cpp`: default `get_texture` quality changed to linear; lit textures created with linear. Old lines commented out.
- `src/gui/core/canvas.cpp`: GUI image scale quality always linear. Old block commented out.
- `DEVELOPMENT_JOURNAL.md`: entry added.

**Status:** edited only; not compiled or run.

## 2026-11-11 14:27 MST: long-press inspect

**Files**
- `src/controller_base.cpp`: Android long press runs unit description (else terrain description) instead of the context menu. Old line kept in `#else`.
- `DEVELOPMENT_JOURNAL.md`: entry added.

**Status:** edited only; not compiled or run.

## 2026-11-11 14:28 MST: touch replacements, step 1

**Files**
- `data/themes/mobile.cfg`: `actions-menu` items extended (both resolutions); old line commented.
- `src/mouse_handler_base.cpp`: no right-click on long-touch release on Android (`#ifndef __ANDROID__`).
- `DEVELOPMENT_JOURNAL.md`: entry added.

**Status:** edited only; not compiled or run.

## 2026-11-11 14:31 MST: Android always uses Mobile in-game theme

**Files**
- `src/preferences/preferences.cpp`: `prefs::theme()` returns "Mobile" on Android whatever is saved.
- `DEVELOPMENT_JOURNAL.md`: entry added.

**Status:** edited only; not compiled or run.

## 2026-11-11 14:32 MST: long-press menu on empty ground

**Files**
- `src/controller_base.cpp`: Android long-press with no unit opens the context menu. Old code commented out.
- `DEVELOPMENT_JOURNAL.md`: entry added.

**Status:** edited only; not compiled or run.

## 2026-11-11 14:35 MST: touch-size buttons and bars

**Files**
- `src/display.cpp`: Android keeps theme rect for buttons; larger button font.
- `src/widgets/button.cpp`: label centred in the button on Android.
- `data/themes/mobile.cfg`: bars and buttons enlarged (64 high buttons); unit info bottom-anchored. Old rects commented.
- `DEVELOPMENT_JOURNAL.md`: entry added.

**Status:** edited only; not compiled or run.

## 2026-11-11 14:40 MST: mip map system

**Files**
- `src/sdl/texture.hpp`, `src/sdl/texture.cpp`: mip chain built from the surface, `choose_mip()`, new third constructor argument.
- `src/draw.cpp`: `blit(tex, dst)` and `flipped(tex, dst, ...)` use the mip level; old code commented out.
- `src/picture.cpp`: image textures request mips.
- `DEVELOPMENT_JOURNAL.md`: entry added.

**Status:** edited only; not compiled or run.

## 2026-11-15 21:20 MST: mip level uses real pixel size (branch `fix/mip-pixel-scale`)

**Files**
- `src/draw.cpp`: `choose_draw_texture()` multiplies the destination size by `video::get_pixel_scale()` before choosing a mip. Old line commented out. Added `#include <algorithm>`.
- `DEVELOPMENT_JOURNAL.md`: entry added.

**Status:** edited only; not compiled or run. Branch only, not merged to master.

## 2026-11-16 04:10 MST: API 23 safe file code, status file (branch `fix/mip-pixel-scale`)

**Files**
- `packaging/android/app/src/main/java/org/wesnoth/Wesnoth/InitActivity.java`: Clear data uses `deleteGameDataTree()` instead of `Files.walk`; delete list read with `FileInputStream` instead of `Files.newBufferedReader` (both API 26, minSdk is 23); `initStatusFile` checks the file exists before opening it. Old code commented out.
- `DEVELOPMENT_JOURNAL.md`: entry added.

**Status:** edited only; not compiled or run. Branch only.

## 2026-11-16 04:12 MST: app ID com.essoth.game (branch `fix/mip-pixel-scale`)

**Files**
- `packaging/android/app/build.gradle`: `applicationId` changed from `org.wesnoth.Wesnoth` to `com.essoth.game`. `namespace` (Java package) unchanged.
- `packaging/android/app/src/main/AndroidManifest.xml`: FileProvider authority is `${applicationId}.fileprovider` (was hard-coded to the old ID; the Java code already builds it from the package name).
- `packaging/android/app/src/main/res/xml/file_paths.xml`: `external-files-path` instead of a path naming the old ID.
- Old lines commented out. `DEVELOPMENT_JOURNAL.md`: entry added.

**Status:** edited only; not compiled or run. Branch only.

## 2026-11-16 04:11 MST: branch `fix/mip-pixel-scale` merged to master

- Fast-forward of master to the branch: mip pixel-scale fix, API 23 safe `InitActivity` code, app ID `com.essoth.game`. George asked for the push to master.
- No builds run on push (only manual workflows remain).

**Status:** not compiled or run.

## 2026-11-16 04:23 MST: touch target sizes; story text background removed (branch `mobile-ui`)

**Files**
- `src/gui/widgets/styled_widget.cpp`: Android only. Buttons, menu buttons and repeating buttons get at least a 48 dp square; toggle buttons, text boxes, comboboxes and sliders at least 48 dp tall. Worked out from screen density and pixel scale (about 63 logical px on the A26), clamped 44 to 96. Applied to the theme's minimum, default and (non-zero) maximum sizes.
- `data/gui/themes/mobile/dialogs/story_viewer.cfg`: text panel uses the empty `default` panel instead of `story_viewer_panel`, so no dark background over the story art. Old line commented out.
- `DEVELOPMENT_JOURNAL.md`: entry added.

**Status:** edited only; not compiled or run. Size helper tested standalone (A26 values: 63x63 button). Branch only.

## 2026-11-16 05:19 MST: spacing between tappable controls; list rows finger height (branch `mobile-ui`)

**Files**
- `src/gui/widgets/grid.cpp`: Android only. Buttons, menu buttons, repeating buttons, checkboxes, comboboxes and sliders get at least 6 dp of space on every side (about 8 logical px on the A26, so about 16 between two buttons). Old lines commented out.
- `src/gui/widgets/styled_widget.cpp`: list rows (`toggle_panel`) also get the 48 dp minimum height.
- `DEVELOPMENT_JOURNAL.md`: entry added.

**Status:** edited only; not compiled or run. Branch only.

## 2026-11-16 05:21 MST: branch `mobile-ui` merged to master

- Fast-forward of master to `mobile-ui`: 48 dp touch targets, spacing between tappable controls, finger-height list rows, no story text background. George asked for the push to master.
- No builds run on push.

**Status:** not compiled or run.

## 2026-11-16 14:58 MST: Android app lifecycle, background save and low memory (branch `android-lifecycle`)

**Files**
- `src/play_controller.hpp`, `src/play_controller.cpp`: Android only. New `do_background_save()`. An SDL event watch catches `SDL_EVENT_WILL_ENTER_BACKGROUND` (home button, call, app switch) and writes a quiet save named "<campaign>-Background-Save" (one file, overwritten). Only saves when the player could act (no animation, AI turn, WML event or move in progress); otherwise skips. Never asks to overwrite.
- `src/events.cpp`: Android only. `SDL_EVENT_LOW_MEMORY` flushes the image caches.
- Music: SDL 3.4 already pauses audio in the background, so no change.
- `DEVELOPMENT_JOURNAL.md`: entry added.

**Status:** edited only; not compiled or run. Branch only.

## 2026-11-16 15:01 MST: image cache memory limits (branch `image-cache-limits`, built on `android-lifecycle`)

**Files**
- `src/picture.cpp`: `cache_type` now tracks bytes and last use. On Android each decoded-image cache (RAM) is capped at 64 MB and each GPU texture cache at 128 MB; when over, the least recently used images are dropped down to 3/4 of the cap. Dropped images reload from disk when next drawn. Desktop: no limit (unchanged behaviour). Old class kept as a comment. Added `<algorithm>`, `<cstdint>`, `<vector>`.
- `DEVELOPMENT_JOURNAL.md`: entry added.

**Status:** edited only; not compiled in the game. Cache class tested standalone (40 x 16 MB images into a 64 MB cache: keeps the newest 4). Branch only.

## 2026-12-18 18:50 MST: terrain handoff records procedural plus raster approach

**Files**
- `docs/CLAUDE-HANDOFF-TERRAIN.md`: new section "Approach: procedural plus raster", placed before "Next approved slice only". Records George's account (18 Dec, 6:44 PM MT), since the ChatGPT notes may be incomplete: replace as much hex terrain raster art as practical with procedural materials, tuned against a high-quality rendered target (about an hour per terrain); decent results for one water and one grass; final plan mixes prerendered raster and procedural terrain.
- `DEVELOPER_LOG.md`: this entry.

**Status:** documentation only. No code change, no build.

## 2026-12-18 MST — Android release audit and graphics workbench status

**Historical Android build (verified in GitHub Actions).** The latest successful Android run found in this audit is [Android CI run 42910531040](https://github.com/purdygeorgeedward-dev/Wesnoth-Mobile/actions/runs/42910531040), from November 10 at commit `d3ec967abd493a5cf428c057208e065053601a05` on `master`. The successful job bundled the fork's tracked game assets and produced APKs for arm64-v8a, armeabi-v7a, x86 and x86_64 plus an AAB. The debug build step succeeded; the release-signing build step was skipped. The Android version name was `1.19.28+dev`, base version code `1192800` and package `org.wesnoth.Wesnoth`. The [ARM64 artifact](https://github.com/purdygeorgeedward-dev/Wesnoth-Mobile/actions/runs/42910531040/artifacts/13809902583) and [AAB artifact](https://github.com/purdygeorgeedward-dev/Wesnoth-Mobile/actions/runs/42910531040/artifacts/13809827827) were available at audit time. The November journal records oversized portraits and campaign logos on George's Galaxy with that baseline, not a full handset pass.

| Android CI run(s) | Commit | What changed in that snapshot |
|---|---|---|
| [42700931299](https://github.com/purdygeorgeedward-dev/Wesnoth-Mobile/actions/runs/42700931299), [42713287472](https://github.com/purdygeorgeedward-dev/Wesnoth-Mobile/actions/runs/42713287472) | `cc7303e` | Make CI fail when the expected ARM64 APK is missing. |
| [42717759241](https://github.com/purdygeorgeedward-dev/Wesnoth-Mobile/actions/runs/42717759241) | `97ce388` | Disable automatic upstream asset downloads. |
| [42718841619](https://github.com/purdygeorgeedward-dev/Wesnoth-Mobile/actions/runs/42718841619) | `37770df` | Add Android packaging for the fork's tracked game assets. |
| [42910461631](https://github.com/purdygeorgeedward-dev/Wesnoth-Mobile/actions/runs/42910461631), [42910531040](https://github.com/purdygeorgeedward-dev/Wesnoth-Mobile/actions/runs/42910531040) | `d3ec967` | Trust the checkout directory before asset packaging; two runs of the same commit. |

These runs used the same nominal Android version and are build history, not six product releases. The November archive is not the current Essoth package: later source switched to `com.essoth.game` and changed touch targets, story-text layout and mip selection. Those later changes are not in the cited APK. The December art-review attempts [49673664700](https://github.com/purdygeorgeedward-dev/Wesnoth-Mobile/actions/runs/49673664700) and [49673673211](https://github.com/purdygeorgeedward-dev/Wesnoth-Mobile/actions/runs/49673673211) ended at startup without a successful Android package.

**December graphics work, separate from a build.** The first land batch contains meadow, forest, desert and tundra, each with a directly rendered overhead point-up hex and a separate angled review image. The overhead batch used 600 × 540 straight-alpha RGBA images, world radius 3 and orthographic scale 7; the pictured coverage exercise does not establish in-game seams. Forest density and animated water were exploratory studies. The nine water/shore variants reused an animated water mesh, with changes isolated to colors, roughness, wave and normal settings, caustics, flow, and test overlays. Shallow water was the reference look; the foam line test did not implement map-aware coast blending. Spring Meadow kept offline and shader settings separately; the shader was checked with Mesa software GLES, not measured on Android. Windblown Desert retained the first shader and the timed tuning pass; the broader crest candidate was selected from archived trial data, not newly rendered. See [the terrain handoff](docs/CLAUDE-HANDOFF-TERRAIN.md) for methods and review limits. The working images, presets and comparison notes are intentionally kept outside the shipped game assets.

The earlier art-branch revert (969 terrain PNGs and 89 stock UI PNGs restored) is separate from those prototypes. The new studies were not merged and this entry does not start a render, asset integration or build. Before a future authorized integration, check point-up placement, seams and transitions at play zoom, shoreline adjacency and rotations, then measure memory and frame times on Android. Continue selecting raster or procedural per terrain based on fidelity to George's designated target; a visually promising prototype is not a release.

## December 18, 2026 (MST) · Release publication audit

Published one historical 1.19.28+dev Android prerelease with its exact November 10 CI run and artifact links. Post-publication verification found its new tag points to the default-branch documentation head, not d3ec967. Until fixed, use the exact historical commit and CI run in this ledger; do not use the automatically generated tag source archive as the November baseline.


## 2026-12-20 19:36 MT
- Terrain handoff: hex orientation set to flat-top, with reasons (engine directions, odd-column offset, terrain WML and image names, map/campaign conversion, MP compatibility). Point-up 600 x 540 batch marked superseded. Docs only, no build.

## 2026-12-23 13:24 MT
- Added docs/2026-12-22_Wesnoth-Mobile_Terrain-Object-Art-Master-List.docx (terrain and object art master list, prepared Dec 22). Contents unchanged; it still shows both 4x and 8x, and 4x (288 x 288) has since been selected. Docs only, no build.

## 2026-12-31 03:31 MST: phone completion pass (branch `mobile-complete`)

Base: `master` b072941f. Nothing merged into `master`.

**Merged in**
- `ui/mobile-hud-refresh`: minimap and unit details on demand, replay controls, HUD touch isolation.
- `image-cache-limits` (includes `android-lifecycle`): quiet save when the app goes to the background, image cache memory limits.

**Added**
- Rotation: both activities follow the phone (`fullUser`); portrait hint; the screen holds still while a game dialog is open. Camera cutout padding.
- Pinch to zoom on the map.
- Every dialog without a hand-made phone layout is wrapped in a scrollbar_panel on Android (`gui_definition.cpp`), so it scrolls instead of failing with "doesn't fit on the screen".
- Title font: `fonts/Messoth-Kerned.otf` (George's font, copied unchanged; internal family name `source_image`) for dialog titles and story chapter headings. Body font unchanged.
- Brighter body, title and disabled text on Android.

**Fixed (these were already on `master` or the merged branch)**
- `AndroidManifest.xml`: a comment inside the `<provider>` tag made the XML invalid.
- `controller_base.cpp`: long press called protected methods (did not compile).
- `play_controller.cpp`: `background_save_watch` used before it was declared (did not compile).
- `mobile/widgets/button_default.cfg`: two leftover lines from the HUD refresh broke WML preprocessing.
- Finger positions were scaled twice, so finger-drag scrolling in dialogs could not work.

**Checked:** syntax-only compile of every game .cpp with the Android code paths on (547 files, host compiler with stand-in Android log headers, not the NDK); WML preprocessed with Wesnoth 1.16's preprocessor and `ANDROID` defined; `utils/CI/check_mobile_hud.py`; Android XML parses. Java was not compiled. **No build, nothing run or seen on a phone.**

**Test on the phone**
- Turn the phone on the title screen, then in a scenario.
- Pinch zoom; drag-scroll a long list; long-press a unit and empty ground.
- Camera cutout: nothing hidden in either orientation.
- Messoth titles: tops of capitals not clipped.
- Multiplayer, Add-ons and Map Editor screens: they scroll, but have no hand-made portrait layout.

**Not done:** hand-made layouts for multiplayer, add-on and editor screens; startup theme song (no audio file yet).
