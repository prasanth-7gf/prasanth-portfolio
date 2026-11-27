---
title: "Write the review note"
summary: "Make the target, expected impact and verification steps explicit."
order: 3
visual:
  title: Review a listener rule with two requests
  layout: fork
  steps:
  - label: Listener rule
    icon: network
    note: Record the original routing behavior and the matching path for the new rule.
  - label: New path
    icon: target
    note: Send a request that should match the new rule. Check its status and which backend answered.
  - label: Existing path
    icon: check
    note: Send a request to a previously working route. It should still reach the original backend.
---

## Make the change reviewable

A reviewer needs to know what the plan affects and how to recognize a successful result. Resource counts are useful, but the operational effect belongs in the change description.

## Practice

A staging load balancer will receive a new listener rule for a second service. Draft a short note covering the matching path, the target backend, one existing route to test and the action to take if routing fails.

## Worked example

Record the old listener behavior first. After the change, send one request to the new path and another to the existing route. Check both the responding service and its status. If the new rule intercepts unrelated traffic, restore the previous rule configuration and verify the existing route again.
