# Alias Glyphic

Alias Glyphic is a revamp of [Faculty Glyphic](https://github.com/DylanYoungKoto/FacultyGlyphic) v1.004 (Koto Studio, 2024) by Tom Le Masson Banning Lover (https://tlmbl.fr). It keeps the original's flared, incised structure and softens its geometry:

- round dots where the original had diamonds (`i j`, punctuation, accents);
- a zero without its centre diamond;
- a rounded junction on the left of `t`;
- two new styles, **Condensed** (0.80 of the Regular's width) and **Condensed Italic** (an oblique at 12°).

| Family | Style | Files |
|---|---|---|
| Alias Glyphic | Regular | `AliasGlyphic-Regular` |
| Alias Glyphic Condensed | Regular | `AliasGlyphicCondensed-Regular` |
| Alias Glyphic Condensed | Italic | `AliasGlyphicCondensed-Italic` |

The files follow Google Fonts' naming for static styles, so apps list two families; the Condensed Regular and Italic are linked as regular and italic. A STAT table (weight, width, italic) relates the two widths.

## Download

The fonts are in [`fonts/`](fonts) (`otf`, `ttf`, `webfonts`). Each [release](https://github.com/tomlmbl/alias-glyphic/releases) has two archives: the desktop fonts (OTF, TTF) and a web pack (WOFF2 and a CSS file).

## Build

Python 3.14 and `make`:

```sh
make build   # sources/ -> fonts/: gftools builder, then tools/stat.py adds STAT and writes the woff2
make test    # fontbakery (Google Fonts profile), one report per family in reports/
```

The sources are Glyphs 3 packages, one per style. They keep their upstream names: `sources/FacultyGlyphic.glyphspackage`, `FacultyGlyphic-Condensed.glyphspackage` and `FacultyGlyphic-CondensedItalic.glyphspackage`.

## The original: Faculty Glyphic

Faculty Glyphic is a typeface that captures the essence of Faculty, a global leader in applied AI. Designed at Koto London in 2024, it reflects London’s rich history and innovative legacy in computing, drawing inspiration from carved typography and the works of Berthold Wolpe and Edward Johnston.

This typeface is a modern tribute to Wolpe's iconic Albertus, which appears on the street signs of the City of London, becoming a defining symbol of the City’s identity post World War II.

By marrying timeless design with contemporary digital optimization, Faculty Glyphic pays homage to its home city while seamlessly merging tradition and modernity.

## License

Alias Glyphic is licensed under the SIL Open Font License v1.1, like Faculty Glyphic (see [`OFL.txt`](OFL.txt)).

- Copyright 2024 The Faculty Glyphic Project Authors (https://github.com/DylanYoungKoto/FacultyGlyphic)
- Copyright 2026 Tom Le Masson Banning Lover (https://tlmbl.fr)
