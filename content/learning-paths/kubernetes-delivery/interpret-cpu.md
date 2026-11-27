---
title: "Interpret a CPU scaling signal"
summary: "Calculate utilization using the pod request and explain what the number means."
order: 3
visual:
  title: The same CPU usage can produce two percentages
  layout: fork
  steps:
  - label: 140m average
    icon: gauge
    note: Two pods use 120m and 160m. Their average CPU usage is 140m.
  - label: 200m request
    icon: box
    note: 140 divided by 200 equals 0.70, or 70% utilization.
  - label: 400m request
    icon: box
    note: 140 divided by 400 equals 0.35, or 35% utilization. Only the baseline changed.
---

## Use the request as the baseline

CPU requests are expressed in cores or millicores. For a utilization-based CPU target, average usage is compared with the requested CPU. A limit is a different configuration value.

## Practice

Two identical pods each request 200m. One uses 120m and the other uses 160m. Calculate average utilization. Then repeat the calculation if each pod requested 400m and usage stayed the same.

## Check your reasoning

Average usage is 140m. Relative to 200m it is 70%. Relative to 400m it is 35%. The workload did the same amount of work in both examples. Changing the request changed the interpretation of the metric.
