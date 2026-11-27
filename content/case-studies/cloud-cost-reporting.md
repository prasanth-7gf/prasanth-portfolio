---
title: "Making two cloud bills comparable"
summary: "A shared reporting model for AWS and Google Cloud, built from cost and usage records."
category: "Cost engineering"
tags: ["Python","AWS Cost Explorer","BigQuery","Lambda"]
order: 2
visual:
  title: Two bills feed one reporting model
  layout: join
  steps:
  - label: AWS costs
    icon: cloud
    note: Cost Explorer supplies AWS cost and usage records. Keep the reporting period and account with
      each amount.
  - label: GCP billing
    icon: database
    note: BigQuery supplies the Google Cloud billing data. Keep the project and billing period so each
      number can be traced back.
  - label: Cost report
    icon: chart
    note: Python collection and reporting jobs bring the records together. Compare a common period and
      grouping before investigating a difference.
cover:
  file: cloud-cost-reporting.svg
  alt: AWS and Google Cloud billing records merge into one cost report.
---

## The reporting question

A change in the monthly total says little about which account, service or workload drove it. I worked on bringing AWS and Google Cloud billing data into a reporting pipeline where those questions could be investigated.

## Collect and model

I developed Python services that collected cost and usage data through AWS Cost Explorer and BigQuery. Lambda functions automated parts of the collection and reporting process. I modeled cost metrics in MySQL and InfluxDB. CloudWatch supplied operational context when looking at usage changes.

## Keep provider context

A common reporting view needs a consistent period and grouping. It also needs enough detail to trace a number back to the provider. In a review I start with the billing period, service and account or project, then look at the underlying usage before drawing a conclusion.

## Delivery and access

I configured Workload Identity Federation for GitHub Actions to authenticate to Google Cloud with short-lived credentials. This let the delivery workflow run without keeping a long-lived Google Cloud service account key in the repository.
