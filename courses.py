"""Collect and render the Kubernetes course with the portfolio's static builder."""
import json
import re

import markdown
from markupsafe import Markup
import yaml

SOURCE = "courses/kubernetes-course"
ROUTE = "cource/kubernetes-course"
ICONS = {"node", "api", "image", "container", "pod", "network"}
CHOICE_TYPES = {"choice", "boolean", "command", "yaml"}


def load_questions(path, expected):
    questions = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(questions, list) or len(questions) not in expected:
        raise ValueError(f"{path}: expected {expected} questions")
    for question in questions:
        for key in ("prompt", "hint", "explanation"):
            if not question.get(key):
                raise ValueError(f"{path}: question needs {key}")
        kind = question["type"]
        if kind == "order":
            steps = question["steps"]
            if len(steps) < 2 or len(set(steps)) != len(steps):
                raise ValueError(f"{path}: ordering steps must be distinct")
        elif kind in CHOICE_TYPES:
            options = question["options"]
            answer = question["answer"]
            if len(options) < 2 or type(answer) is not int or not 0 <= answer < len(options):
                raise ValueError(f"{path}: invalid answer index")
            if any(not option.get("label") or not option.get("feedback") for option in options):
                raise ValueError(f"{path}: every option needs a label and feedback")
        else:
            raise ValueError(f"{path}: unsupported question type {kind}")
    return questions


def formatted(source):
    html = markdown.markdown(source, extensions=["fenced_code", "tables"])
    return Markup(html.replace("<pre><code", '<pre tabindex="0" role="region" aria-label="Code example"><code'))


def read_lesson(path, quiz_path, glossary):
    head, sep, body = path.read_text(encoding="utf-8-sig").removeprefix("---\n").partition("\n---\n")
    if not sep or not body.strip():
        raise ValueError(f"{path}: expected front matter and an explanation")
    data = yaml.safe_load(head)
    required = ("objectives", "story", "diagrams", "mapping", "lab", "mistakes",
                "mnemonic", "rule", "recap", "reference", "docs")
    if any(not data.get(key) for key in required):
        raise ValueError(f"{path}: missing a required teaching section")
    if len(data["diagrams"]) < 2 or len(data["recap"]) != 3 or not 2 <= len(data["objectives"]) <= 3:
        raise ValueError(f"{path}: check diagram, recap, and objective counts")
    for diagram in data["diagrams"]:
        if not diagram.get("title") or not diagram.get("description") or not 2 <= len(diagram["steps"]) <= 4:
            raise ValueError(f"{path}: diagrams need a title, description and two to four steps")
        for step in diagram["steps"]:
            if step["icon"] not in ICONS or not step["label"] or not step["caption"]:
                raise ValueError(f"{path}: invalid diagram step")
    if any(key not in glossary for key in data["mapping"]):
        raise ValueError(f"{path}: a mapping term is missing from the glossary")
    before, _, after = body.partition("<!-- second-diagram -->")
    return {**data, "body_before": formatted(before), "body_after": formatted(after),
            "lab": formatted(data["lab"]), "questions": load_questions(quiz_path, (5,))}


def render_course(content, render):
    source = content / SOURCE
    course = json.loads((source / "syllabus.json").read_text(encoding="utf-8"))
    course["url"] = f"{ROUTE}/index.html"
    course["cheat_url"] = f"{ROUTE}/cheat-sheet/index.html"
    course["project_url"] = f"{ROUTE}/final-project/index.html"
    course["completion_url"] = f"{ROUTE}/completion/index.html"
    course["glossary_url"] = f"{ROUTE}/glossary/index.html"
    course["glossary"] = yaml.safe_load((source / "glossary.yml").read_text(encoding="utf-8"))
    planned = []
    for level in course["levels"]:
        number = level["number"]
        slug = level["slug"]
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
            raise ValueError(f"Invalid level slug: {slug}")
        folder = f"{number:02d}-{slug}"
        level["id"] = f"level-{number}"
        level_dir = source / "levels" / folder
        for order, lesson in enumerate(level["lessons"], 1):
            slug = lesson["slug"]
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug):
                raise ValueError(f"Invalid lesson slug: {slug}")
            stem = f"{order:02d}-{slug}"
            path = level_dir / f"{stem}.md"
            lesson["id"] = f"{level['id']}-{slug}"
            lesson["number"] = order
            lesson["url"] = None
            if path.is_file():
                lesson["url"] = f"{ROUTE}/{folder}/{slug}/index.html"
                lesson["content"] = read_lesson(path, level_dir / f"{stem}.quiz.json", course["glossary"])
            planned.append((level, lesson))
        quiz = level_dir / "level-quiz.json"
        level["quiz_url"] = f"{ROUTE}/{folder}/quiz/index.html" if quiz.is_file() else None
        if level["quiz_url"]:
            level["questions"] = load_questions(quiz, range(12, 16))

    course["count"] = len(planned)
    course["minutes"] = sum(item["minutes"] for _, item in planned)
    course["available"] = sum(item["url"] is not None for _, item in planned)
    course["first_url"] = next((item["url"] for _, item in planned if item["url"]), None)
    section = "Learning paths"
    for url, template, title in (
        (course["url"], "home.html", course["title"]),
        (course["glossary_url"], "glossary.html", "Pizza glossary"),
    ):
        render(url, f"course/{template}", title, section, course["summary"], course=course)
    project = json.loads((source / "final-project.json").read_text(encoding="utf-8"))
    render(course["cheat_url"], "course/resource.html", "kubectl cheat sheet", section, course["summary"],
           course=course, resource=formatted((source / "cheat-sheet.md").read_text(encoding="utf-8")))
    render(course["project_url"], "course/project.html", "Build a three-tier pizza order app", section, course["summary"],
           course=course, project=project, resource=formatted((source / "final-project.md").read_text(encoding="utf-8")))
    criteria = {"lessons": [item["id"] for _, item in planned], "tests": [level["id"] for level in course["levels"]],
                "project": [item["id"] for item in project["checklist"]]}
    render(course["completion_url"], "course/completion.html", "Course completion summary", section, course["summary"],
           course=course, project=project, criteria=criteria)
    for index, (level, lesson) in enumerate(planned):
        if lesson["url"]:
            prev_lesson = planned[index - 1][1] if index else None
            next_lesson = planned[index + 1][1] if index + 1 < len(planned) else None
            render(lesson["url"], "course/lesson.html", lesson["title"], section, course["summary"],
                   course=course, course_level=level, lesson=lesson, prev_lesson=prev_lesson, next_lesson=next_lesson)
    for level in course["levels"]:
        if level["quiz_url"]:
            render(level["quiz_url"], "course/level-quiz.html", f"Level {level['number']} test", section,
                   level["goal"], course=course, course_level=level)
