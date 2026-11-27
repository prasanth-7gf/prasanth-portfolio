---
title: Read a rollout
summary: Tell the difference between a running container and a ready replica.
order: 1
visual:
  scene: rollout
  caption: All three pods use the new template. The two filled slots are ready to serve traffic. The outlined
    third slot still needs investigation.
  label: Updated pods
  ready: 2
  total: 3
---

## Follow the controller

A Deployment manages ReplicaSets, which manage pods. During a rollout, old and new ReplicaSets can coexist. A pod can be running while its readiness check still prevents it from receiving traffic.

## Practice

Imagine a deployment that desires three replicas. Three updated pods exist, but only two are ready. List the observations you need before declaring the release complete.

## Check your reasoning

Inspect the deployment conditions and the unready pod's events and readiness probe. Confirm which ReplicaSet owns it. Three updated pods show that the new template was used. Two ready replicas show that the application has yet to reach its intended serving capacity.
