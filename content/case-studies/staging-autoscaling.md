---
title: "When a service needs another replica"
summary: "Making CPU requests and a staging autoscaling target describe the same workload."
category: "Platform delivery"
tags: ["Kubernetes","HPA","CPU requests"]
order: 4
visual:
  title: How the autoscaler reads CPU
  layout: flow
  steps:
  - label: CPU sample
    icon: gauge
    note: Average observed usage is 140 millicores per pod in this example.
  - label: CPU request
    icon: box
    note: Each pod requests 200 millicores. Dividing 140 by 200 gives 70% utilization.
  - label: HPA target
    icon: target
    note: The example is at the 70% target. HPA compares the observed value with the target before deciding
      whether to change replicas.
cover:
  file: staging-autoscaling.svg
  alt: A CPU utilization gauge shows 140 millicores used against 200 requested, or 70 percent.
---

## The staging change

I configured a Horizontal Pod Autoscaler for a staging service with a target of 70% CPU utilization. The aim was to let the deployment add replicas within its configured range as demand changed.

## Read the denominator

For a utilization-based target, Kubernetes expresses CPU usage relative to the CPU request. An average of 140 millicores against a 200 millicore request is 70%. The same workload with a 400 millicore request reports 35%. Changing the request changes how the controller sees demand.

## Verify both sides

I review the autoscaler and the deployment together. The autoscaler shows the current metric and desired replicas. The deployment shows whether those replicas became ready. If the metrics are unavailable, the first question is whether the controller can obtain utilization for the target pods.

## The trade-off

More replicas can help a CPU-bound service. A slow database or a saturated connection pool needs a different investigation. I look at request latency alongside utilization before changing a scaling target.
