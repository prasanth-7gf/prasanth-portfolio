"""Generate a portable static portfolio from the Markdown content tree."""
from pathlib import Path
import math
import os
import re
import shutil
import tempfile

import markdown
import yaml
from jinja2 import Environment, FileSystemLoader, StrictUndefined, select_autoescape
from markupsafe import Markup

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content"
env = Environment(loader=FileSystemLoader([ROOT / "templates", ROOT]),
                  autoescape=select_autoescape(["html"]), undefined=StrictUndefined,
                  trim_blocks=True, lstrip_blocks=True)


def read_page(source, fields):
    raw = source.read_text(encoding="utf-8-sig")
    header, sep, body = raw.removeprefix("---\n").partition("\n---\n")
    if not raw.startswith("---\n") or not sep:
        raise ValueError(f"{source}: missing YAML front matter")
    meta = yaml.safe_load(header)
    if not isinstance(meta, dict) or any(not meta.get(key) for key in fields):
        raise ValueError(f"{source}: required fields are {fields}")
    slug = source.parent.name if source.stem == "index" else source.stem
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
        raise ValueError(f"{source}: use a lowercase hyphenated filename")
    md = markdown.Markdown(extensions=["fenced_code", "tables", "toc"])
    html = md.convert(body)
    return {**meta, "slug": slug, "body": Markup(html), "toc": md.toc_tokens,
            "minutes": max(1, math.ceil(len(body.split()) / 190))}


def ordered(items):
    return sorted(items, key=lambda item: (item["order"], item["slug"]))


def collect():
    cases = ordered(read_page(p, ("title", "summary", "category", "tags", "order"))
                    for p in (CONTENT / "case-studies").glob("*.md"))
    for index, case in enumerate(cases):
        case["url"] = f"case-studies/{case['slug']}/index.html"
        case.setdefault("art", ["platform", "delivery", "operations"][index % 3])
        if case["art"] not in {"platform", "delivery", "operations"}:
            raise ValueError(f"Unknown illustration: {case['art']}")
    tracks = []
    for folder in sorted((CONTENT / "learning-paths").iterdir()):
        if not folder.is_dir():
            continue
        track = read_page(folder / "index.md", ("title", "summary", "level", "order"))
        track["url"] = f"learning-paths/{folder.name}/index.html"
        lessons = ordered(read_page(p, ("title", "summary", "order"))
                          for p in folder.glob("*.md") if p.name != "index.md")
        if not lessons:
            raise ValueError(f"{folder}: add at least one module")
        for lesson in lessons:
            lesson["url"] = f"learning-paths/{folder.name}/{lesson['slug']}/index.html"
        track["lessons"] = lessons
        tracks.append(track)
    return cases, ordered(tracks)


def build(out):
    cases, tracks = collect()
    profile = read_page(CONTENT / "profile.md", ("title", "summary", "experience"))
    context = dict(cases=cases, tracks=tracks, profile=profile,
                   categories=sorted({c["category"] for c in cases}),
                   module_count=sum(len(t["lessons"]) for t in tracks))

    def render(url, template, title, section, description, **extra):
        dest = out / url
        dest.parent.mkdir(parents=True, exist_ok=True)
        def link(target):
            return os.path.relpath(out / target, dest.parent).replace(os.sep, "/")
        html = env.get_template(template).render(**context, **extra, title=title,
            section=section, description=description, link=link, url=url)
        dest.write_text(html, encoding="utf-8")

    render("index.html", "index.html", "DevOps engineering portfolio", "Dashboard", profile["summary"])
    for section, url, desc in [
        ("Case studies", "case-studies/index.html", "Technical decisions from cloud delivery and operations."),
        ("Learning paths", "learning-paths/index.html", "Hands-on modules for infrastructure, Kubernetes and cloud cost analysis.")]:
        render(url, "collection.html", section, section, desc)
    for i, case in enumerate(cases):
        render(case["url"], "reader.html", case["title"], "Case studies", case["summary"],
               entry=case, siblings=cases, position=i, kind="case", track=None)
    for track in tracks:
        render(track["url"], "track.html", track["title"], "Learning paths", track["summary"], track=track)
        for i, lesson in enumerate(track["lessons"]):
            render(lesson["url"], "reader.html", lesson["title"], "Learning paths", lesson["summary"],
                   entry=lesson, siblings=track["lessons"], position=i, kind="module", track=track)
    shutil.copytree(ROOT / "assets", out / "assets")
    (out / ".nojekyll").touch()


if __name__ == "__main__":
    with tempfile.TemporaryDirectory(dir=ROOT) as staging:
        output = Path(staging) / "site"
        build(output)
        destination = ROOT / "dist"
        if destination.exists():
            shutil.rmtree(destination)
        output.rename(destination)
    print(f"Generated {len(list(destination.rglob('*.html')))} pages in dist/")
