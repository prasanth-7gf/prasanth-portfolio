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
diagram: {"type":"branches","title":"Where should I look first?","intro":"Start with the symptom and follow the most relevant part of the operations path.","nodes":[{"label":"Startup and releases","text":"Inspect events, container logs, readiness and rollout status.","tone":"orange","edge":"Pods restarting or stuck"},{"label":"Networking","text":"Trace Service selectors, EndpointSlices and the application port.","tone":"cyan","edge":"Requests failing"},{"label":"Capacity and access","text":"Review node conditions, scaling limits, IAM identity and Kubernetes authorization.","tone":"violet","edge":"Pending Pods or denied commands"}],"root":{"label":"A Kubernetes workload is failing","text":"Confirm the cluster and namespace before checking app, traffic or infrastructure health.","tone":"blue"}}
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
