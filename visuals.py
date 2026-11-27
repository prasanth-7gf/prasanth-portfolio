"""Validate the miniature illustrations selected by article front matter."""
from pathlib import Path


def prepare_visual(meta, source):
    spec = meta.get("visual")
    if spec is None:
        return None

    def fail(message):
        raise ValueError(f"{source}: {message}")

    def has_text(value):
        return isinstance(value, str) and bool(value.strip())

    if not isinstance(spec, dict):
        fail("visual must be a mapping")
    # Old articles retain a readable summary when rebuilt with the new renderer.
    if "scene" not in spec and isinstance(spec.get("steps"), list) and spec["steps"]:
        steps = spec["steps"]
        if not all(isinstance(s, dict) and has_text(s.get("label")) and has_text(s.get("note")) for s in steps):
            fail("legacy visual steps need a label and note")
        spec = dict(scene="page", label=spec.get("title"), items=[s["label"] for s in steps],
                    caption=steps[-1]["note"])
    if not has_text(spec.get("caption")):
        fail("write a plain-English visual.caption")
    scene = spec.get("scene")
    if scene == "meter":
        value = spec.get("value")
        if type(value) not in (int, float) or not 0 <= value <= 100:
            fail("meter value must be a percentage from 0 to 100")
        return dict(spec, angle=round(1.8 * value, 2))
    if scene == "compare":
        bars = spec.get("bars")
        if not isinstance(bars, list) or not 2 <= len(bars) <= 4:
            fail("compare needs two to four bars")
        for bar in bars:
            if not isinstance(bar, dict) or not has_text(bar.get("label")) or type(bar.get("value")) not in (int,float) or not 0 <= bar["value"] < float("inf"):
                fail("each bar needs a label and a finite nonnegative number")
        scale = max(b["value"] for b in bars) or 1
        return dict(spec, bars=[dict(b, width=100*b["value"]/scale) for b in bars])
    if not has_text(spec.get("label")):
        fail("add a short visual.label")
    if scene == "rollout":
        ready, total = spec.get("ready"), spec.get("total")
        if type(ready) is not int or type(total) is not int or not 0 <= ready <= total <= 12 or total < 1:
            fail("use one to twelve slots and a ready count within the total")
        return dict(spec, items=[i < ready for i in range(total)])
    if scene == "page":
        items = spec.get("items")
        if not isinstance(items, list) or not 1 <= len(items) <= 4 or not all(map(has_text, items)):
            fail("add one to four short text items")
    elif scene == "search":
        if not has_text(spec.get("focus")):
            fail("supply the text to highlight in visual.focus")
    else:
        fail(f"unknown visual scene {scene!r}")
    return spec


def cover_info(meta, source, asset_root):
    cover = meta.get("cover")
    if cover is None:
        return None
    if not isinstance(cover, dict) or not isinstance(cover.get("alt"), str) or not cover["alt"].strip():
        raise ValueError(f"{source}: supply cover.file and descriptive cover.alt")
    name = cover.get("file")
    if (not isinstance(name, str) or Path(name).name != name
            or Path(name).suffix.lower() not in {".svg", ".png", ".webp"}
            or not (asset_root / "covers" / name).is_file()):
        raise ValueError(f"{source}: cover.file must name an existing file under assets/covers")
    return {"url": f"assets/covers/{name}", "alt": cover["alt"]}
