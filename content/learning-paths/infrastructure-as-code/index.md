---
title: "Terraform across environments"
summary: "Read a plan, trace the state boundary and review a production change."
level: "Foundational"
order: 1
visual:
  title: Review a change before it reaches production
  layout: flow
  steps:
  - label: Read plan
    icon: document
    note: Identify which resources will be added, changed or replaced.
  - label: Check target
    icon: target
    note: Confirm the state and account point to the intended environment.
  - label: Review impact
    icon: check
    note: Write down what changes for the service and how to verify the result.
---

Use this path to practice reviewing infrastructure changes before an apply. The exercises use small examples that you can work through on paper or in a disposable local project.
