---
title: "Read a plan before approving it"
summary: "Separate additions, in-place updates and replacements in a proposed change."
order: 1
visual:
  title: Reading a replacement in a plan
  layout: flow
  steps:
  - label: Find address
    icon: search
    note: Locate the resource address marked for replacement in the plan.
  - label: Count actions
    icon: chart
    note: One replacement accounts for both one new resource and one destroyed resource in the totals.
  - label: Check order
    icon: clock
    note: Read the individual action order and identify dependants before approving the change.
---

## Read the action first

A Terraform plan describes how the desired configuration differs from what Terraform observes. Look at the resource address and action before reading individual attributes. A replacement can interrupt a workload even when the final resource looks almost identical.

## Practice

Imagine a plan summary that says **2 to add, 1 to change, 1 to destroy**. One resource is marked for replacement. Write down how many original resources will disappear, which replacement action counts toward the additions, and which service depends on that resource.

## Check your reasoning

A replacement contributes one addition and one destruction. The summary alone cannot tell you whether the replacement is created first. Read the action order on the individual resource, then check the dependency and the impact of changing its identity.
