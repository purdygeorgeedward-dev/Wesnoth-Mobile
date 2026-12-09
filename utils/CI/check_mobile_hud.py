#!/usr/bin/env python3
"""Static Android HUD regression checks. Run from any cwd; no game dependencies."""
from itertools import combinations
from pathlib import Path
import re
import struct

ROOT = Path(__file__).resolve().parents[2]
THEME = ROOT / "data/themes/mobile.cfg"


def blocks(text):
    stack = []
    result = []
    for row in text.splitlines():
        row = row.strip()
        if row.startswith("#") or not row:
            continue
        tag = re.fullmatch(r"\[(/?)(\w+)\]", row)
        if tag:
            close, name = tag.groups()
            if close:
                assert stack.pop()["tag"] == name, row
            else:
                child = {"tag": name, "children": []}
                (stack[-1]["children"] if stack else result).append(child)
                stack.append(child)
        elif "=" in row and stack:
            key, val = row.split("=", 1)
            stack[-1][key.strip()] = val.strip().removeprefix('_ ').strip('"')
    assert not stack
    return result


def anchor(pos, extent, design, actual, mode):
    # theme::object::location. WML inputs here are absolute within ref=screen.
    if mode in ("left", "top"):
        return pos, max(0, extent + actual - design)
    if mode in ("right", "bottom"):
        return max(0, pos + actual - design), extent
    return pos, extent


def geometry(node, w, h, dw, dh):
    assert node.get("ref", "screen") == "screen", node
    x, y, x2, y2 = map(int, node["rect"].split(","))
    x, width = anchor(x, x2 - x, dw, w, node.get("xanchor", "fixed"))
    y, height = anchor(y, y2 - y, dh, h, node.get("yanchor", "fixed"))
    return x, y, x + width, y + height


def overlaps(a, b):
    return max(a[0], b[0]) < min(a[2], b[2]) and max(a[1], b[1]) < min(a[3], b[3])


def is_inside(b, w, h):
    return 0 <= b[0] < b[2] <= w and 0 <= b[1] < b[3] <= h


def shape_png(p):
    png = p.read_bytes()
    assert png[:8] == b"\x89PNG\r\n\x1a\n" and png[12:16] == b"IHDR", p
    width, height, depth, color = struct.unpack(">IIBB", png[16:26])
    assert depth == 8 and color == 6, (p, depth, color)  # full RGBA
    return width, height


def main():
    res = [n for n in blocks(THEME.read_text())[0]["children"] if n["tag"] == "resolution"]
    lookups = {}
    for w, h in ((1170, 540), (540, 1170), (1000, 480), (480, 1000),
                 (960, 540), (540, 960), (1200, 1800), (480, 720)):
        direction = "portrait" if w < h else "landscape"
        options = [r for r in res if r["orientation"] == direction]
        chosen = next((r for r in options if w >= int(r["width"]) and h >= int(r["height"])),
                      min(options, key=lambda r: int(r["width"]) * int(r["height"])))
        nodes = chosen["children"]
        nodes = nodes + [c for n in nodes if n["tag"] == "status" for c in n["children"]]
        by_id = {n["id"]: n for n in nodes if "id" in n and "rect" in n}
        dw, dh = int(chosen["width"]), int(chosen["height"])
        rects = {k: geometry(v, w, h, dw, dh) for k, v in by_id.items()}
        buttons = {k: rects[k] for k, n in by_id.items() if n["tag"] in ("menu", "action")}
        assert len(buttons) == 7, buttons
        assert all(is_inside(b, w, h) and b[3] - b[1] >= 48 for b in buttons.values())
        assert all(not overlaps(a, b) for a, b in combinations(buttons.values(), 2))
        nonpanel = [k for k,n in by_id.items() if n["tag"] not in ("panel","screen","menu","action","mini_map","main_map")]
        assert all(not overlaps(b, rects[c]) for b in buttons.values() for c in nonpanel), (w,h)
        for k in ("button-mobile-minimap", "button-mobile-unit-details"):
            assert by_id[k]["items"] == "mobile-hud-toggle"
        mini = rects["mobile-minimap"]
        assert is_inside(mini,w,h)
        assert not overlaps(mini,rects["main-map"])
        assert not any(overlaps(mini, b) for b in buttons.values())
        assert not overlaps(mini,rects["image-tod"])
        for k, n in by_id.items():
            if k in buttons:
                stem = n["image"]
                assert stem.startswith("mobile/refresh/")
                lookups[stem] = ("images/buttons/", ["", "-active", "-pressed", "-disabled"])
            if n["tag"] == "panel":
                lookups[n["image"][:-4]] = ("data/core/images/", [""])
        print(f"PASS {w}×{h}: {direction}, 7 contained non-overlapping buttons, clear minimap slot")
    for stem,(prefix,states) in lookups.items():
        paths=[ROOT / (prefix + stem + s + ".png") for s in states]
        dims={shape_png(p) for p in paths}
        assert len(dims)==1
        if len(states)>1:
            assert next(iter(dims))[1] == 128
            assert len({p.read_bytes() for p in paths}) == len(states)
        print(f"PASS {stem}: {len(states)} RGBA file(s), {next(iter(dims))}")
    commands=(ROOT / "src/hotkey/hotkey_command.cpp").read_text()
    for command in ("playreplay", "stopreplay", "replaynextturn", "replaynextside",
                    "replaynextmove", "resetreplay", "replayskipanimation"):
        assert f'"{command}"' in commands
        assert THEME.read_text().count("," + command + ",") == 2
    for f in ("button_default.cfg","menu_button_default.cfg"):
        text=(ROOT / "data/gui/themes/mobile/widgets" / f).read_text()
        assert text.count("#define ") == text.count("#enddef")
        blocks(text)
        assert all(f"[state_{s}]" in text for s in ("enabled","focused","pressed","disabled"))
        assert 'text_markup = "(text_markup)"' in text
        assert "GUI__BUTTON_NORMAL_FRAME" not in text
    print("PASS replay hotkey references and mobile-only GUI2 frame/state definitions")


if __name__ == "__main__":
    main()
