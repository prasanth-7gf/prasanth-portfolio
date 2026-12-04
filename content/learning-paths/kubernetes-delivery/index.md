---
title: Kubernetes from rollout to request
summary: Follow an image into a Deployment, through a Service, and into the autoscaler.
level: Intermediate
order: 3
visual:
  scene: page
  caption: A pod can be running yet unreachable. Readiness, routing and CPU each answer a different question
    about the workload.
  label: Workload checks
  items:
  - Pod readiness
  - Service endpoints
  - CPU requests
---

Start with a deployment you can inspect in a development namespace. Each module asks a different question about the same application. You can also complete the exercises using the sample values provided.
