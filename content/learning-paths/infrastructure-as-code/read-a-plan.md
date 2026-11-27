---
title: Read a plan before approving it
summary: Separate additions, in-place updates and replacements in a proposed change.
order: 1
visual:
  scene: search
  caption: A replacement contributes one addition and one destruction to the summary. Read the individual
    resource action to see which happens first.
  label: Terraform plan
  focus: Replace resource
---

## Read the action first

A Terraform plan describes how the desired configuration differs from what Terraform observes. Look at the resource address and action before reading individual attributes. A replacement can interrupt a workload even when the final resource looks almost identical.

## Practice

Imagine a plan summary that says **2 to add, 1 to change, 1 to destroy**. One resource is marked for replacement. Write down how many original resources will disappear, which replacement action counts toward the additions, and which service depends on that resource.

## Check your reasoning

A replacement contributes one addition and one destruction. The summary alone cannot tell you whether the replacement is created first. Read the action order on the individual resource, then check the dependency and the impact of changing its identity.
