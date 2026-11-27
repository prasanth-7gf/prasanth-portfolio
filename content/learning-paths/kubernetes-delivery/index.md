---
title: "Kubernetes from rollout to request"
summary: "Follow an image into a Deployment, through a Service, and into the autoscaler."
level: "Intermediate"
order: 2
visual:
  title: Follow the workload through three checks
  layout: flow
  steps:
  - label: Rollout
    icon: box
    note: Check which version is running and how many updated pods are ready.
  - label: Routing
    icon: network
    note: Follow a Service selector through its endpoints to the target port.
  - label: CPU signal
    icon: gauge
    note: Compare observed usage with the CPU request before interpreting an autoscaling signal.
---

Start with a deployment you can inspect in a development namespace. Each module asks a different question about the same application. You can also complete the exercises using the sample values provided.
