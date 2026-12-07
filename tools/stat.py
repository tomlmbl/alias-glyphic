"""STAT for the static release fonts, run by `make build` after gftools builder.

  stat.py              fonts/ttf/*.ttf and fonts/otf/*.otf in place, then fonts/webfonts/*.woff2 from the TTFs
  stat.py FILE...      those files only (no woff2)

gftools builder makes STAT for variable fonts only. Every font gets the same three design axes, wght wdth
ital (ital last, as fontbakery's opentype/STAT/ital_axis wants), and one value per axis: its own location,
read from the font (OS/2 usWeightClass, usWidthClass, fsSelection ITALIC). A static font lists only its own
values (fontbakery reads the first value of an axis as the font's). Names are the Google Fonts axis
registry's fallback names (axisregistry): wght 400 Regular, wdth 100 Normal / 75 Condensed, ital 0 Roman /
1 Italic. Regular, Normal and Roman are elidable; Roman links to Italic (format 3, LinkedValue 1).
ElidedFallbackNameID 2. The three axes link the families Alias Glyphic and Alias Glyphic Condensed for
apps that read STAT.
"""
import argparse
import subprocess
import sys
from pathlib import Path

from axisregistry import AxisRegistry
from fontTools.otlLib.builder import buildStatTable
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
FONTS = ROOT / "fonts"
WIDTH = {1: 50, 2: 62.5, 3: 75, 4: 87.5, 5: 100, 6: 112.5, 7: 125, 8: 150, 9: 200}  # usWidthClass -> wdth
ELIDABLE = 0x2
REG = AxisRegistry()


def fallback_name(tag, value):
    for f in REG[tag].fallback:
        if f.value == value:
            return f.name
    raise SystemExit(f"stat: no registry name for {tag} {value}")


def location(font):
    os2 = font["OS/2"]
    return {"wght": os2.usWeightClass, "wdth": WIDTH[os2.usWidthClass], "ital": int(bool(os2.fsSelection & 1))}


def axes_for(loc):
    axes = []
    for order, tag in enumerate(("wght", "wdth", "ital")):
        v = loc[tag]
        value = {"value": v, "name": fallback_name(tag, v)}
        if REG[tag].default_value == v:          # wght 400, wdth 100, ital 0
            value["flags"] = ELIDABLE
        if tag == "ital" and v == 0:
            value["linkedValue"] = 1
        axes.append({"tag": tag, "name": REG[tag].display_name, "ordering": order, "values": [value]})
    return axes


def add_stat(path):
    font = TTFont(path)
    loc = location(font)
    if "STAT" in font:
        del font["STAT"]
    buildStatTable(font, axes_for(loc), elidedFallbackName=2, macNames=False)
    font.save(path)
    names = " ".join(f"{t} {v:g}" for t, v in loc.items())
    print(f"stat: {path.relative_to(ROOT) if path.is_relative_to(ROOT) else path}: {names}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("files", nargs="*", type=Path)
    a = ap.parse_args()
    files = [p.resolve() for p in a.files] or sorted(FONTS.glob("ttf/*.ttf")) + sorted(FONTS.glob("otf/*.otf"))
    if not files:
        sys.exit("stat: no fonts (run make build)")
    for p in files:
        add_stat(p)
    if not a.files:                              # webfonts follow the patched TTFs
        out = FONTS / "webfonts"
        out.mkdir(exist_ok=True)
        for p in sorted(FONTS.glob("ttf/*.ttf")):
            w = out / f"{p.stem}.woff2"
            subprocess.run([sys.executable, "-m", "fontTools.ttLib.woff2", "compress", "-o", str(w), str(p)],
                           check=True)
            print(f"stat: {w.relative_to(ROOT)} recompressed")


if __name__ == "__main__":
    main()
