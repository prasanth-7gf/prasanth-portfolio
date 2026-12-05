# Prasanth Subramanian's portfolio

A Markdown-driven static site for engineering case studies and ordered learning paths. The Python generator uses Jinja templates, Python-Markdown and YAML front matter. It generates a complete HTML page for every entry. Reading and navigation work without a backend.

## Preview locally

With Python 3.12 installed, run these commands from the repository root.

```sh
python -m pip install -r requirements.txt
python build.py
python -m http.server 8000 --directory dist
```

Visit http://localhost:8000. Rebuild after editing. To preview offline, open `dist/index.html`. The root `index.html` is the dashboard template.

## Add a case study

Copy a file in `content/case-studies/` to a new lowercase, hyphenated filename. Keep its YAML header and update the values.

```yaml
---
title: Reviewing a database change
summary: How schema checks fit into a release.
category: Platform delivery
tags: [PostgreSQL, Kubernetes]
order: 7
---
```

Write the article underneath using Markdown headings, paragraphs, lists, links or fenced code. The filename determines its URL. Lower order values appear first. The first three studies appear on the dashboard. For a content-specific thumbnail and short animation, add the visual fields described below.

## Add a learning path or module

Copy a folder in `content/learning-paths/` for a new track. Its `index.md` contains the track title, summary, level, order and introduction. Each additional Markdown file becomes a module. Module headers use `title`, `summary` and a positive `order`. Use distinct order values within each path.

Navigation menus, filter options, counts, reading times, article sidebars and previous/next links are rebuilt from these files. Update `content/profile.md` for the dashboard introduction and experience summary.

## Illustrate the content

Follow [the Markdown illustration skill](skills/illustrate-portfolio-markdown/SKILL.md) to select a meter, comparison, rollout, checklist or highlighted passage. Each scene plays once as it comes into view. Its caption and final illustration work with reduced motion and JavaScript disabled. A custom image is optional for a case-study cover.

## Add a Kubernetes course lesson

The course starts at `cource/kubernetes-course/index.html`. Its lesson outline lives in `content/courses/kubernetes-course/syllabus.json`. Use the Pods lesson as a model for a new lesson. Add its Markdown and matching `.quiz.json` to the right `levels/` folder. The two-digit lesson number and the slug from the syllabus form the filename, such as `03-pods.md`.

Keep lesson explanations in Markdown. The optional `<!-- second-diagram -->` marker places the explanation after the first small diagram. Use the shared keys from `glossary.yml` in the mapping and keep at least two diagram records in the lesson header. Add a `level-quiz.json` with 12 to 15 questions when the level is ready. Planned lessons and tests appear as plain text until their content exists.

Quiz options use a zero-based `answer` index. An ordering question lists its `steps` in the correct order. The quiz UI presents those steps in a different order. The same data model powers lessons and level tests.

The final project steps are in `final-project.md`. Its download list, diagram and checklist are in `final-project.json`. The completion summary reads the same checklist and syllabus when checking requirements.

## GitHub Pages

Every push to `dev` builds a Pages artifact. To publish it, select **GitHub Actions** under **Settings → Pages → Build and deployment**. Then run the Build portfolio workflow or push a Markdown edit. All generated links are relative and work under the repository's project-site path.
