---
title: "Write the review note"
summary: "Make the target, expected impact and verification steps explicit."
order: 3
---

## Make the change reviewable

A reviewer needs to know what the plan affects and how to recognize a successful result. Resource counts are useful, but the operational effect belongs in the change description.

## Practice

A staging load balancer will receive a new listener rule for a second service. Draft a short note covering the matching path, the target backend, one existing route to test and the action to take if routing fails.

## Worked example

Record the old listener behavior first. After the change, send one request to the new path and another to the existing route. Check both the responding service and its status. If the new rule intercepts unrelated traffic, restore the previous rule configuration and verify the existing route again.
