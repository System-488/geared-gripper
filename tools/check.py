#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml"]
# ///
"""Check a System 85 package against the package format (reference/package-format.md).

    uv run tools/check.py [package root]

Checks every system85.yaml: the required fields, the values the site accepts,
that every file it names exists, and that every reference inside the package
points at an item. Fields the format does not define are reported as
warnings, so they can be proposed for the format or removed.

There is no schema yet (system85.schema.json is planned); the rules are
written out below from the draft of 15 December 2026.
"""
import sys
from pathlib import Path

import yaml

KINDS = {"part", "assembly", "build", "bought"}
STATUS = {"draft", "proven"}
KITS = {"nezha", "cutebot-pro", "xrp", "spike-prime"}          # the site's kits, December 2026
GROUPS = {"grippers", "robots", "frames", "cameras"}           # the site's groups

COMMON = {"system85", "kind", "title", "summary", "status", "kits", "licence", "authors", "facts", "tags"}
FIELDS = {
    "part": COMMON | {"group", "hardware", "uses", "source", "pieces", "prints"},
    "assembly": COMMON | {"group", "hardware", "uses", "source", "pieces", "prints"},
    "build": COMMON | {"buy", "print", "code", "assembly", "competitions", "techniques", "cost"},
    "bought": COMMON | {"maker", "where", "measured", "pieces", "step"},
}
PIECE = {"id", "label", "note", "stl", "model", "colour", "bought", "step"}
PRINT = {"title", "set", "stl", "count", "note"}
HARDWARE = {"item", "count"}
PACKAGE = {"title", "summary", "licence", "authors", "homepage", "ignore"}

errors, warnings = [], []


def err(where, msg): errors.append(f"{where}: {msg}")
def warn(where, msg): warnings.append(f"{where}: {msg}")


def external(ref): return ref.startswith(("github:", "https://", "http://"))


def check_file(where, item_dir, rel):
    if external(rel):
        return
    if not (item_dir / rel).exists():
        err(where, f"file not found: {rel}")


def check_ref(where, root, items, ref):
    if external(ref):
        warn(where, f"external reference, not checked: {ref}")
    elif (root / ref.split("@")[0]).resolve() not in items:
        err(where, f"reference is not an item in this package: {ref}")


def extra_keys(where, d, allowed, what):
    for k in d:
        if k not in allowed:
            warn(where, f"{what} field not in the format: {k}")


def main(root):
    root = root.resolve()
    manifest = yaml.safe_load((root / "system85.yaml").read_text())
    if manifest.get("system85") != 1:
        err("system85.yaml", "needs `system85: 1`")
    pkg = manifest.get("package") or {}
    for f in ("title", "summary", "licence"):
        if f not in pkg:
            err("system85.yaml", f"package needs `{f}`")
    extra_keys("system85.yaml", pkg, PACKAGE, "package")
    ignore = [root / p for p in pkg.get("ignore", [])]

    found = [p.parent.resolve() for p in root.rglob("system85.yaml")
             if ".git" not in p.parts and not any(i in p.parents for i in ignore)]
    items = {d for d in found if d != root}
    for d in items:
        for other in items:
            if other != d and d in other.parents:
                err(str(d.relative_to(root)), f"contains another item: {other.relative_to(root)}")

    for d in sorted(items):
        where = str(d.relative_to(root))
        y = yaml.safe_load((d / "system85.yaml").read_text())
        if y.get("system85") != 1:
            err(where, "needs `system85: 1`")
        kind = y.get("kind")
        if kind not in KINDS:
            err(where, f"kind must be one of {sorted(KINDS)}, not {kind!r}")
            continue
        for f in ("title", "summary", "status"):
            if f not in y:
                err(where, f"needs `{f}`")
        ok_status = STATUS | ({"planned"} if kind == "build" else set())
        if y.get("status") not in ok_status:
            err(where, f"status must be one of {sorted(ok_status)}")
        extra_keys(where, y, FIELDS[kind], "item")
        for k in y.get("kits", []):
            if k not in KITS:
                err(where, f"unknown kit: {k}")
        if kind in ("part", "assembly") and y.get("group") not in GROUPS:
            err(where, f"group must be one of {sorted(GROUPS)}")
        for f in ("README.md", "DESIGN.md"):
            if not (d / f).exists():
                (err if f == "README.md" else warn)(where, f"no {f}")

        if "source" in y:
            check_file(where, d, y["source"])
        for h in y.get("hardware", []):
            if isinstance(h, dict):
                extra_keys(where, h, HARDWARE, "hardware")
        for r in y.get("uses", []):
            check_ref(where, root, items, r)

        named = set()
        for p in y.get("pieces", []):
            pw = f"{where} piece {p.get('id', '?')}"
            extra_keys(pw, p, PIECE, "piece")
            if "stl" in p:
                check_file(pw, d, p["stl"]); named.add((d / p["stl"]).resolve())
            elif "bought" not in p:
                err(pw, "needs `stl` or `bought`")
            if "bought" in p:
                check_ref(pw, root, items, p["bought"])
            if "item" in p:
                check_ref(pw, root, items, p["item"])
            if "model" in p and "scad" in p["model"]:
                check_file(pw, d, p["model"]["scad"])
        for p in y.get("prints", []):
            pw = f"{where} print {p.get('title', '?')!r}"
            extra_keys(pw, p, PRINT, "print")
            for s in p.get("stl", []):
                check_file(pw, d, s); named.add((d / s).resolve())
            if "item" in p:
                check_ref(pw, root, items, p["item"])
            elif not p.get("stl"):
                err(pw, "needs `stl`")
        for s in sorted(d.rglob("*.stl")):   # meshes in src/ are inputs: scans, measured models
            if "src" not in s.relative_to(d).parts and s.resolve() not in named:
                warn(where, f"STL not named in system85.yaml: {s.relative_to(d)}")

    print(f"{len(items)} items in {root.name}")
    for w in warnings:
        print("warning:", w)
    for e in errors:
        print("error:", e)
    print(f"{len(errors)} errors, {len(warnings)} warnings")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main(Path(sys.argv[1] if len(sys.argv) > 1 else ".")))
