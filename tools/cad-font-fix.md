# Fixing missing SHX fonts in AutoCAD

Drawings from other teams often reference SHX fonts (hztxt, gbcbig, tssdeng,
...) that are not installed locally, which pops up a "missing font" dialog and
shows `?` in place of Chinese text.

What works:

1. Put the SHX files into the AutoCAD `Fonts` folder (find the real install
   path in the registry under `HKLM\SOFTWARE\Autodesk\AutoCAD`, some installs
   live on D: instead of Program Files), or add a folder containing them to
   the support file search path.
2. Set `FONTALT` to `gbcbig.shx` so unknown fonts fall back silently instead
   of prompting on every open.
3. Add substitution rules to `acad.fmp` for fonts you do not have, e.g.
   `tssdeng.shx;simplex.shx` and `tssdchn.shx;hztxt.shx`. Note that some
   drawings reference big fonts without the `.shx` extension
   (`intecad` instead of `intecad.shx`), so add extension-less rules too:
   `intecad;hztxt.shx`.
4. Rebar symbols (%%130-%%133) only render correctly with the original
   TSSD/Tangent fonts; a substituted font keeps text readable but the symbols
   may be wrong.
