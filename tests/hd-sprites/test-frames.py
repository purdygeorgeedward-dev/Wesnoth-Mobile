"""Stock asset and pixel checks for the experimental Spearman renderer."""
import hashlib
from pathlib import Path
import re
import subprocess
import sys

from PIL import Image

root, scaler = (Path(arg).resolve() for arg in sys.argv[1:])
fixture = Path(__file__).resolve().parent
table = dict(line.split()[::-1] for line in (fixture / "stock-spearman.sha1").read_text().splitlines())
folder = "data/core/images/units/human-loyalists/"
sources = {str(p.relative_to(root)) for p in (root / folder).glob("spearman*.png")}
assert len(sources) == 64 and sources == table.keys()
cfg = (root / "data/core/units/humans/Loyalist_Spearman.cfg").read_text()
cfg = "\n".join(line for line in cfg.splitlines() if not line.lstrip().startswith("#"))
references = set()
for raw in re.findall(r"units/human-loyalists/(spearman(?:[-\w]+)?(?:\[[\w,~]+\])?\.png)", cfg):
    if "[" not in raw:
        references.add(folder + raw)
        continue
    start, values, tail = re.fullmatch(r"(.*?)\[([^]]+)\](.*)", raw).groups()
    for v in values.split(","):
        if "~" in v:
            lo, hi = map(int, v.split("~"))
            step = 1 if hi >= lo else -1
            references.update(folder + start + str(i) + tail for i in range(lo, hi + step, step))
        else:
            references.add(folder + start + v + tail)
assert len(references) == 58 and references <= sources, (len(references), references - sources)

for name, sha in table.items():
    data = (root / name).read_bytes()
    assert hashlib.sha1(f"blob {len(data)}\0".encode() + data).hexdigest() == sha, name
    with Image.open(root / name) as src:
        frame = src.convert("RGBA")
    # Apply a representative team palette before sampling, just as the game
    # performs its team-color modifications before xBRZ. This is not a WML test.
    frame.putdata([
        (15 + r // 8, 75 + g // 2, 100 + b // 2, a) if a and r > 2 * g and b > 2 * g else (r, g, b, a)
        for r, g, b, a in frame.getdata()
    ])
    w, h = frame.size
    backing = (2 * w, 2 * h)
    result = subprocess.check_output(
        [str(scaler), str(w), str(h), "2"], input=frame.tobytes("raw", "BGRA"),
    )
    hd = Image.frombytes("RGBA", backing, result, "raw", "BGRA")
    nearest = frame.resize(backing, Image.Resampling.NEAREST)
    bounds = zip(nearest.getchannel("A").getbbox(), hd.getchannel("A").getbbox())
    assert max(abs(a - b) for a, b in bounds) <= 2, name
    assert hd.getchannel("A").getextrema()[0] == 0, name

print(f"Passed {len(sources)} stock PNG hashes and 2× alpha bounds; {len(references)} active WML references.")
