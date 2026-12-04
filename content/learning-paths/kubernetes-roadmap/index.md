---
title: Kubernetes concept roadmap
summary: Follow the full concept checklist from your first Pod to production EKS and edge and AI workloads.
level: All levels
order: 5
visual:
  scene: page
  label: Learning progression
  items: [Run a workload, Operate the cluster, Design production EKS, Practice at the edge]
  caption: The beginner and operations labs connect directly to the roadmap topics below.
diagram: {"type":"flow","title":"How the Kubernetes concepts build on each other","intro":"Use this as a map of the course, then follow the checklist below to pick a lesson.","nodes":[{"label":"Run one app","text":"Learn workload objects, probes, YAML, and how a request reaches a Pod.","tone":"blue"},{"label":"Keep it healthy","text":"Place and scale replicas, attach storage, and restrict access.","tone":"violet","edge":"Add operating constraints"},{"label":"Operate a shared cluster","text":"Read incident signals, ship safe releases, and design production EKS.","tone":"orange","edge":"Build production habits"},{"label":"Apply it to edge and AI","text":"Move simulated telemetry from the edge through a cloud pipeline.","tone":"green","edge":"Use the same skills in a larger system"}]}
---

Start with the [beginner Kubernetes lab](../kubernetes-beginners/index.html) if you have not deployed an app. Use the [operations path](../kubernetes-delivery/index.html) when you need commands for a day-to-day incident.

## Concepts by level

| Level | Where to learn and practice |
| --- | --- |
| 1. Fundamentals | [First cluster and YAML](../kubernetes-beginners/index.html), [workload types, configuration and probes](workloads/index.html) |
| 2. Networking | [CNI, DNS, Services, Ingress, Gateway API and NetworkPolicy](networking/index.html) |
| 3. Scheduling and resources | [Requests, limits, affinity, taints, topology and priority](scheduling-and-scaling/index.html#read-placement-constraints) |
| 4. Autoscaling | [HPA, VPA, KEDA and node capacity](scheduling-and-scaling/index.html#choose-the-right-scaling-loop), [HPA and PDB lab](../kubernetes-delivery/interpret-cpu/index.html) |
| 5. Storage | [PV, PVC, StorageClass, CSI and Pod replacement lab](storage/index.html) |
| 6. Security and DevSecOps | [RBAC lab, AWS workload identity, secrets, policy and image checks](security/index.html) |
| 7. Observability and SRE | [Metrics, logs, traces, alerts and service objectives](observability/index.html) |
| 8. Deployment and platform engineering | [Helm, GitOps, progressive rollout, CRDs and operators](platform-delivery/index.html) |
| 9. Troubleshooting | [Pods and previous logs](../kubernetes-delivery/diagnose-a-pod/index.html), [routing](../kubernetes-delivery/trace-a-request/index.html), [nodes](../kubernetes-delivery/node-maintenance/index.html), [command reference](../kubernetes-delivery/command-reference/index.html) |
| 10. Production AWS EKS | [Multi-AZ network, compute, security, recovery and cost](production-eks/index.html) |
| 11. EV, robotics and AI | [Edge telemetry, streaming, event driven scaling, GPUs and serving](edge-and-ai/index.html) |

Use the [60-day study plan and interview practice](study-plan/index.html) to work through the checklist and capture lab evidence.
