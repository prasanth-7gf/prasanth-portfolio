---
title: "Write a cost investigation note"
summary: "Connect a billing change to an owner, a time window and a checkable hypothesis."
order: 3
visual:
  title: Check a cost hypothesis against usage
  layout: flow
  steps:
  - label: Billing line
    icon: document
    note: Identify the period, account and request charge that increased.
  - label: Job schedule
    icon: clock
    note: A more frequent reporting job could generate additional requests. Treat this as a hypothesis.
  - label: Request count
    icon: chart
    note: Compare request counts across equal windows. Record how much of the increase the observed usage
      explains.
---

## Document what changed

A useful investigation records the service, account or project, period, usage unit and pricing basis. A deployment or traffic change in the same window is a hypothesis until it explains the usage record.

## Practice

Storage cost is flat, but request charges rose after a reporting job moved to a more frequent schedule. Write one question for the application owner and identify one operational signal to compare with the billing record.

## Worked example

Ask how often the job lists and retrieves objects per run. Compare request counts before and after the schedule change while holding the observation window constant. If the counts explain only part of the increase, keep the unexplained amount visible in the note.
