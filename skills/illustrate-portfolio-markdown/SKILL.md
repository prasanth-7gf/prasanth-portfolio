---
name: illustrate-portfolio-markdown
description: Add or revise diagrams, short animated explanations, and topic-specific thumbnails when creating or editing Markdown case studies, learning tracks, or lessons in Prasanth's portfolio.
---

# Illustrate a portfolio article

Read the article and its existing YAML header in `content/`. Summarize the one thing a reader should understand after seeing the picture. Use the article's components, order, units and evidence. Preserve the author's prose and anonymization. Label hypothetical numbers as examples in the notes.

## Turn the explanation into steps

Add a `visual` mapping to the page's existing front matter. The builder renders an offline diagram and accessible playback controls. This works on case studies, individual lessons and track overviews. Put the nodes in the order a reader should examine them.

- Choose `flow` for successive actions, causal stages or a sequence of checks.
- Choose `fork` when the first node leads to alternative outcomes or separate responsibilities. Each subsequent node connects to the first.
- Choose `join` when several observations contribute to a shared conclusion. The last node receives a connection from each earlier node.
- Use two to four steps. Give each one a short label fitting two lines of about 14 characters and a one- or two-sentence plain-English note. Name the subject, what happens to it, and what the reader can infer. Preserve any distinctions between plans, measurements and outcomes.
- Pick icons from `visuals.py::ICONS`. Omitting `icon` uses a document glyph. Read `content/case-studies/cloud-cost-reporting.md` for a worked join and `content/learning-paths/kubernetes-delivery/interpret-cpu.md` for a numerical fork.

For a lesson comparing two billing windows, the following block illustrates a valid join.

```yaml
visual:
  title: Compare both periods at a daily rate
  layout: join
  steps:
    - label: Prior period
      icon: clock
      note: In this example 300 units over 30 days gives 10 per day.
    - label: Current period
      icon: clock
      note: The next 15 days cost 180 units, or 12 per day.
    - label: Daily change
      icon: chart
      note: The daily rate rose by 20 percent even though the partial-period total is smaller.
```

## Choose the case-study cover

A case study with a visual and no custom cover automatically uses its own diagram as the thumbnail. This is the Markdown-only route. For a richer cover, draw the specific object, decision or measurement featured in the article. For example, illustrate a utilization target with a labeled gauge, or show two billing feeds entering one report. Read one existing file in `assets/covers/` as a design sample.

Save an original SVG, PNG or WebP in `assets/covers/` under a descriptive filename. Use a 600 × 275 composition, generous margins, readable labels and a palette that works in both themes. SVG illustrations should be self-contained, use escaped text and contain no executable code or external resources. Use `cover.file` and `cover.alt` to select it in Markdown.

```yaml
cover:
  file: cloud-cost-reporting.svg
  alt: AWS and Google Cloud billing records merge into one cost report.
```

## Verify the result

Run `python build.py`. Inspect the generated card and article under `dist/`, including the subject of the thumbnail, the direction of every arrow, and agreement between the labels and notes. Follow the walkthrough using Next, Previous, Play and Pause. Check the narrow layout, reduced-motion preference, and the ordered explanation with JavaScript disabled. New content using this schema needs no new template or animation code. The repository's Chrome checks exercise this shared behavior.
