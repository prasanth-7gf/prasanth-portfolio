---
title: "Read a rollout"
summary: "Tell the difference between a running container and a ready replica."
order: 1
visual:
  title: Running pods and ready replicas answer different questions
  layout: flow
  steps:
  - label: Deployment
    icon: document
    note: The desired state calls for three replicas using the new pod template.
  - label: Updated pods
    icon: box
    note: Three updated pods show that the controller created workloads from that template.
  - label: Ready pods
    icon: check
    note: Only two are ready in the exercise. Inspect the remaining pod's probe and events before calling
      the rollout complete.
---

## Follow the controller

A Deployment manages ReplicaSets, which manage pods. During a rollout, old and new ReplicaSets can coexist. A pod can be running while its readiness check still prevents it from receiving traffic.

## Practice

Imagine a deployment that desires three replicas. Three updated pods exist, but only two are ready. List the observations you need before declaring the release complete.

## Check your reasoning

Inspect the deployment conditions and the unready pod's events and readiness probe. Confirm which ReplicaSet owns it. Three updated pods show that the new template was used. Two ready replicas show that the application has yet to reach its intended serving capacity.
