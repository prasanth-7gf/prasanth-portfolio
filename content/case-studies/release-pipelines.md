---
title: "Following a release across its handoffs"
summary: "From a built image to a reachable application, each release stage has a separate result to check."
category: "Platform delivery"
tags: ["GitHub Actions","Docker","Jenkins","Azure DevOps"]
order: 6
visual:
  title: Three results to verify in a release
  layout: flow
  steps:
  - label: Commit
    icon: code
    note: Identify the source revision selected for the release. It is the starting point for tracing
      the change.
  - label: Image
    icon: box
    note: The build produces a container image. Record which artifact belongs to this source revision.
  - label: Service
    icon: network
    note: Check the workload and send a request through its route. A built image alone cannot establish
      that the application is reachable.
cover:
  file: release-pipelines.svg
  alt: A source revision becomes a container image and then a running service.
---

## The handoffs

Across different environments I built deployment pipelines with Jenkins, Azure DevOps and GitHub Actions. The release path connected source changes, build outputs and running services on EC2 or EKS.

## Package and deliver

I containerized workloads with Docker and maintained automated build and deployment workflows. In other environments I deployed .NET Core and Node.js applications behind Nginx and Apache. Those delivery targets need different verification steps even when the build itself is successful.

## Diagnose the right layer

An image build tells me the application packaged successfully. A deployment rollout tells me whether the new workload became ready. A request through the public route checks the listener, routing and application together. Keeping these observations separate narrows the investigation when a release fails.

## What the pipeline gives the team

Automation made build and deployment steps repeatable. A useful release record connects the source revision, the deployed artifact and the environment so the team can reconstruct what changed.
