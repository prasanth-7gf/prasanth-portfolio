---
title: Trace a request through a Service
summary: Use labels, ready endpoints and target ports to locate a routing mismatch.
order: 2
visual:
  scene: search
  caption: 'The ready pod is labeled app: api. The Service asks for app: api-v2, so this pod never becomes
    one of its endpoints.'
  label: Service selector
  focus: 'app: api-v2'
---

## Trace the route

Start with the Service selector. Compare it with pod labels, then inspect the ready endpoints and the target port. Each step addresses a different reason a request might fail.

## Practice

A pod has the label `app: api` and listens on port 3000. A Service selects `app: api-v2` and forwards to port 3000. The container is ready. Which object would you inspect first, and what would you expect to see?

## Check your reasoning

Inspect the Service and its EndpointSlices. With no other matching pods, the selector produces no backend for this pod. Changing its CPU limit or the external listener would leave the selector mismatch in place.
