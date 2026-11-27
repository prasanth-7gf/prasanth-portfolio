---
name: illustrate-portfolio-markdown
description: Create or update short automatic illustrations and case-study thumbnails from Markdown in Prasanth's portfolio.
---

# Illustrate a portfolio article

Read the article. Identify one thing the reader should see happen, then write a single caption explaining why it matters. Keep company projects anonymous. Use measurements from the article or clearly label a worked example.

Choose one visual scene in the existing Markdown front matter. The static builder renders the final frame immediately. The shared stylesheet animates one brief change when the reader scrolls to it. Avoid playback buttons, looping decorations and sequences that require the reader to click.

| Scene | Fields in addition to `scene` and `caption` | Use for |
| --- | --- | --- |
| meter | `value` from 0 to 100 | One actual percentage |
| compare | Two to four `bars`, each with `label` and numeric `value`. Optional `unit` suffix. | Comparable nonnegative quantities with the same units |
| rollout | `label`, `total` from 1 to 12, `ready` from zero to total | A count of services or ready replicas |
| search | `label` and `focus` | A highlighted selector, passage, plan action or log clue |
| page | `label` and one to four short `items` | A release record, review or checklist |

For example, select `compare` for a lesson where the same workload has two utilization values.

```yaml
visual:
  scene: compare
  unit: "%"
  bars:
    - {label: 200m request, value: 70}
    - {label: 400m request, value: 35}
  caption: The pod uses 140m in both examples. Doubling its request halves its reported utilization.
```

For a case-study cover, reuse an appropriate existing topic-specific cover or add an original 600 × 275 SVG, PNG or WebP under `assets/covers/`. Set `cover.file` to its filename and `cover.alt` to a concise description. A case study with only `visual` automatically gets a static preview of its scene. No cover selection depends on article order.

Run `python build.py`. Verify the numbers, caption and thumbnail against the article. Confirm the scene animates once on scroll, fits a narrow screen and shows the complete final state with reduced motion or JavaScript disabled. Existing scenes require only Markdown changes.
