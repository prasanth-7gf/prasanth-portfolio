---
title: Kubernetes from rollout to request
summary: Inspect a rollout, trace traffic through a Service, and troubleshoot Kubernetes and EKS with an everyday command reference.
level: Intermediate
order: 3
visual:
  scene: page
  caption: A pod can be running yet unreachable. Readiness, routing and CPU each answer a different question
    about the workload.
  label: Workload checks
  items:
  - Pod readiness
  - Service endpoints
  - CPU requests
---

Use the [beginner Kubernetes lab](../kubernetes-beginners/index.html) to run NGINX locally before following this operations path. Commands that use EKS or sample namespaces are examples. Replace the context and resource names with your own.

| I want to… | Start here |
| --- | --- |
| Check a release, follow a request, or understand scaling | [Rollouts](read-the-rollout/index.html), [Service networking](trace-a-request/index.html), [CPU scaling lab](interpret-cpu/index.html) |
| Connect to EKS or diagnose a failure | [EKS access](cluster-access/index.html), [Pod troubleshooting](diagnose-a-pod/index.html), [Node maintenance](node-maintenance/index.html) |
| Inspect a Helm release or diagnose CI access | [Helm and OIDC](helm-and-oidc/index.html) |
| Check host or database symptoms | [Linux and PostgreSQL checks](linux-and-database/index.html) |
| Find a command or flag quickly | [Kubernetes command reference](command-reference/index.html) |

See the [Kubernetes concept roadmap](../kubernetes-roadmap/index.html) for the full checklist, advanced labs and 60-day study plan.
