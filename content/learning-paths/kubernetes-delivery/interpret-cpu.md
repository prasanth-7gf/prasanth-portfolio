---
title: "Interpret a CPU scaling signal"
summary: "Calculate utilization using the pod request and explain what the number means."
order: 3
---

## Use the request as the baseline

CPU requests are expressed in cores or millicores. For a utilization-based CPU target, average usage is compared with the requested CPU. A limit is a different configuration value.

## Practice

Two identical pods each request 200m. One uses 120m and the other uses 160m. Calculate average utilization. Then repeat the calculation if each pod requested 400m and usage stayed the same.

## Check your reasoning

Average usage is 140m. Relative to 200m it is 70%. Relative to 400m it is 35%. The workload did the same amount of work in both examples. Changing the request changed the interpretation of the metric.
