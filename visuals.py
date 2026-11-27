"""Render validated, offline teaching diagrams from Markdown front matter."""
from pathlib import Path
from textwrap import wrap
from xml.etree import ElementTree as ET

from markupsafe import Markup


# Small pictograms keep the diagram legible at catalog-card sizes.
ICONS = {
    "code": "m8 6-6 6 6 6m8-12 6 6-6 6m-3-15-2 18",
    "box": "m12 2 9 5v10l-9 5-9-5V7zM3 7l9 5 9-5m-9 5v10",
    "database": "M3 6c0-5 18-5 18 0s-18 5-18 0zm0 0v12c0 5 18 5 18 0V6M3 12c0 5 18 5 18 0",
    "cloud": "M6 18a5 5 0 0 1-1-10 7 7 0 0 1 13-1 6 6 0 0 1 0 12H6z",
    "chart": "M3 3v18h19M7 16v-5m5 5V6m5 10v-8",
    "document": "M5 2h10l4 4v16H5zM14 2v5h5M8 11h8m-8 4h8m-8 4h5",
    "network": "M9 3h6v5H9zM2 16h6v5H2zm14 0h6v5h-6zM12 8v4H5v4m7-4h7v4",
    "target": "M21 12a9 9 0 1 1-9-9m5 9a5 5 0 1 1-5-5m0 5 9-9m-5 0h5v5",
    "search": "M16 9a7 7 0 1 1-14 0 7 7 0 0 1 14 0zm-2 6 7 7",
    "gauge": "M2 18a10 10 0 0 1 20 0zM12 16l5-8M4 13l2 1m6-7v2",
    "clock": "M22 12a10 10 0 1 1-20 0 10 10 0 0 1 20 0zM12 5v7l5 3",
    "check": "M2 12l6 6L22 4",
}


def prepare_visual(meta, source):
    spec = meta.get("visual")
    if spec is None:
        return None
    if not isinstance(spec, dict):
        raise ValueError(f"{source}: visual must be a mapping")
    layout, steps = spec.get("layout"), spec.get("steps")
    if layout not in {"flow", "fork", "join"} or not isinstance(steps, list) or not 2 <= len(steps) <= 4:
        raise ValueError(f"{source}: use flow, fork or join and two to four steps")
    if not isinstance(spec.get("title"), str) or not spec["title"].strip():
        raise ValueError(f"{source}: add a visual title")
    for step in steps:
        if not isinstance(step, dict) or not all(isinstance(step.get(k), str) and step[k].strip() for k in ("label", "note")):
            raise ValueError(f"{source}: each visual step needs a label and a note")
        if len(wrap(step["label"], 14)) > 2 or step.get("icon", "document") not in ICONS:
            raise ValueError(f"{source}: check the step label length or icon in {step['label']!r}")
    return {**spec, "svg": Markup(diagram_svg(spec))}


def diagram_svg(spec):
    steps, layout = spec["steps"], spec["layout"]
    n = len(steps)
    if layout == "flow":
        width, height = n * 152, 144
        points = [(76 + i * 152, 72) for i in range(n)]
        edges = [(i, i + 1) for i in range(n - 1)]
    else:
        width, height = 390, max(2, n - 1) * 100
        branches = [height * (i + .5) / (n - 1) for i in range(n - 1)]
        if layout == "fork":
            points = [(83, height / 2)] + [(307, y) for y in branches]
            edges = [(0, i) for i in range(1, n)]
        else:
            points = [(83, y) for y in branches] + [(307, height / 2)]
            edges = [(i, n - 1) for i in range(n - 1)]
    root = ET.Element("svg", xmlns="http://www.w3.org/2000/svg", viewBox=f"0 0 {width} {height}",
                      role="img", attrib={"aria-label": spec["title"], "class": "teaching-svg", "style": f"--diagram-min:{round(width * .83)}px"})
    def add(parent, tag, **attrs):
        return ET.SubElement(parent, tag, {key: str(value) for key, value in attrs.items()})
    add(root, "title").text = spec["title"]
    add(root, "rect", width=width, height=height, fill="#202a28", rx=6)
    dots = " ".join(f"M{x} {y}h.2" for x in range(10, width, 18) for y in range(10, height, 18))
    add(root, "path", d=dots, stroke="#46544b", **{"stroke-width": 1.5, "stroke-linecap": "round"})
    for a, b in edges:
        x, y = points[a]
        tx, ty = points[b]
        start, end = x + 60, tx - 62
        mid = (start + end) / 2
        group = add(root, "g", fill="none", stroke="#ec9766", **{"stroke-width": 2, "data-edge-to": b})
        add(group, "path", d=f"M{start} {y}C{mid} {y} {mid} {ty} {end} {ty}")
        add(group, "path", d=f"M{end-6} {ty-4}l6 4-6 4")
    for i, (step, (x, y)) in enumerate(zip(steps, points)):
        group = add(root, "g", transform=f"translate({x} {y})", **{"data-node": i})
        add(group, "rect", x=-59, y=-39, width=118, height=78, rx=9,
            fill="#2f3b36", stroke="#819487", **{"class":"node-face","stroke-width":"1.4"})
        add(group, "path", d=ICONS[step.get("icon", "document")], transform="translate(-10 -30) scale(.84)",
            fill="none", stroke="#ffc096", **{"stroke-width":1.9,"stroke-linecap":"round","stroke-linejoin":"round"})
        lines = wrap(step["label"], 14)
        for j, line in enumerate(lines):
            add(group, "text", x=0, y=(15 if len(lines) == 1 else 6) + j*18,
                fill="#f3f3e9", **{"text-anchor":"middle","font-family":"Arial,sans-serif","font-size":15,"font-weight":600}).text=line
    return ET.tostring(root, encoding="unicode")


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
