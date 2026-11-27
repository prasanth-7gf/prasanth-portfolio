---
title: "Trace a request through a Service"
summary: "Use labels, ready endpoints and target ports to locate a routing mismatch."
order: 2
visual:
  title: Where the sample request loses its backend
  layout: flow
  steps:
  - label: Selector
    icon: search
    note: 'The Service selects app: api-v2. Kubernetes looks for pods matching that label.'
  - label: Pod label
    icon: box
    note: 'The example pod is labeled app: api. It can be ready and still fail that selector.'
  - label: EndpointSlice
    icon: network
    note: With no matching pods, the Service has no endpoint for this workload. Matching port numbers
      cannot fix the label mismatch.
---

## Trace the route

Start with the Service selector. Compare it with pod labels, then inspect the ready endpoints and the target port. Each step addresses a different reason a request might fail.

## Practice

A pod has the label `app: api` and listens on port 3000. A Service selects `app: api-v2` and forwards to port 3000. The container is ready. Which object would you inspect first, and what would you expect to see?

## Check your reasoning

Inspect the Service and its EndpointSlices. With no other matching pods, the selector produces no backend for this pod. Changing its CPU limit or the external listener would leave the selector mismatch in place.
