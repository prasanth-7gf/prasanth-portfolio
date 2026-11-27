---
title: "Taking a release into production"
summary: "Eight services needed a production home. The database needed its schema and an empty starting point."
category: "Platform delivery"
tags: ["Amazon EKS","Terraform","GitHub Actions","PostgreSQL"]
order: 1
visual:
  title: One release, two separate jobs
  layout: fork
  steps:
  - label: Release scope
    icon: document
    note: The production release included the application services and the database structure. The team
      wanted new users to start with empty tables.
  - label: Eight services
    icon: box
    note: Terraform provisioned infrastructure and GitHub Actions delivered the application workloads
      to EKS. Ready replicas and a request through the route are separate checks.
  - label: Empty schema
    icon: database
    note: PostgreSQL needed the tables and permissions the application expected. Creating that structure
      did not require copying staging records.
cover:
  file: production-on-eks.svg
  alt: A release branches to eight application services on EKS and a separately prepared empty PostgreSQL
    schema.
---

## The release boundary

The application was already running outside production. The first production release had two different jobs. It needed to bring up the services and prepare the database for new users. Copying staging records would have carried test data into that environment.

## What I delivered

I provisioned AWS infrastructure with Terraform and used GitHub Actions for application delivery to EKS. I deployed eight services and created the required PostgreSQL schemas. I kept the application rollout separate from the decision to import data.

## What I check after deployment

A healthy pod answers only part of the release question. I look at whether the deployment has the expected replicas, the Service has ready endpoints and an application request reaches the intended backend. The database check is separate again. A reachable server still needs the right schemas and permissions.

## What carried forward

The team could begin onboarding against a clean database. Explicitly recording the scope of the database change made it easier to tell the difference between an intentional empty table and a missed migration.
