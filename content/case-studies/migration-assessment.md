---
title: "Choosing a migration path"
summary: "How dependency maps and cost assumptions informed a workload-by-workload AWS assessment."
category: "Migration planning"
tags: ["AWS MAP","TCO","Amazon RDS","Amazon EKS"]
order: 3
visual:
  title: A dependency map informs three options
  layout: fork
  steps:
  - label: Discovery
    icon: network
    note: Start with the application, its dependencies and recovery needs. These determine which moves
      are feasible.
  - label: Rehost
    icon: box
    note: Move the existing workload with relatively few changes when preserving its current operation
      is the priority.
  - label: Replatform
    icon: database
    note: Consider a managed service when it can take over an operational responsibility the team currently
      owns.
  - label: Refactor
    icon: code
    note: Consider changing the application design when its current architecture conflicts with the target
      requirements. These are alternatives for assessment.
cover:
  file: migration-assessment.svg
  alt: A dependency map branches into rehost, replatform and refactor options.
---

## Start with the workload

I ran discovery workshops with infrastructure, networking, security and application teams. A server list was a starting point. The migration decision also depended on which applications talked to each other, where state lived and what the business needed to recover first.

## Compare the options

I mapped application flows and assessed rehosting, replatforming and refactoring against performance requirements, dependencies and complexity. For workloads where a managed database or container platform made sense, I documented the operational responsibilities that would move with that decision.

## Put assumptions next to the estimate

I compared on-demand and reserved pricing scenarios and considered capacity, storage access and recovery requirements. A forecast can change when utilization or a commitment term changes. The assumptions belong beside the estimate so stakeholders can revisit the decision.

## The deliverable

I produced readiness reports, architecture options and modernization recommendations for stakeholder review. The assessment gave the team a basis for sequencing the work and identifying dependencies before committing to a migration wave.
