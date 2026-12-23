# Reference

The parts of the System 488 standard this package was made against, copied from the specification repository (`system488-spec`, commit d18ec8f, 15 December 2026).

- [package-format.md](package-format.md): the package and item layout, and the fields of `system488.yaml`
- [glossary.md](glossary.md): terms

The physical standard (grid, pin holes, tolerances) is not written yet. Until it is, the geometry in [../lib/lego.scad](../lib/lego.scad) is the working definition: an 8 mm grid unit, 4.8 mm pin holes with a 6.2 mm counterbore.
