---
title: Place workloads and scale capacity
summary: Use requests, limits, affinity and autoscaling to reason about what runs where and what happens under load.
order: 3
visual:
  scene: page
  label: Capacity by layer
  items: ["Requests reserve scheduling capacity","HPA changes replicas","VPA sizes requests","Node autoscaling adds capacity"]
  caption: A Pod can remain Pending after the HPA adds replicas if no node can fit their requested resources.
diagram: {"type":"branches","title":"Three decisions that affect capacity","intro":"Separate replica count, resource sizing, and where a Pod can land.","nodes":[{"label":"HPA and KEDA","text":"Add or remove replicas using metrics or events.","tone":"violet","edge":"Change the number of Pods"},{"label":"VPA","text":"Recommend or update Pod resource requests, depending on its policy.","tone":"cyan","edge":"Change the size of each Pod"},{"label":"Scheduler and node autoscaling","text":"Place Pods on eligible nodes. Add node capacity if supported and needed.","tone":"orange","edge":"Make room for Pending Pods"}],"feedback":"Large requests or strict affinity can prevent placement even when scaling requests more replicas.","root":{"label":"A workload needs capacity","text":"Start with requests, measured usage, and actual traffic.","tone":"blue"}}
---

## Read placement constraints

The scheduler filters nodes that cannot fit a Pod and scores the eligible nodes. CPU and memory requests are used for placement. A CPU limit can cause throttling under load. A container exceeding its memory limit can be OOM killed. ResourceQuota limits namespace totals and LimitRange can define defaults or constraints.

| Setting | Use it to answer |
| --- | --- |
| nodeSelector or node affinity | Which node labels should, or must, this workload use? |
| Pod affinity or anti-affinity | Should this workload run near, or away from, selected Pods? |
| Taint and toleration | Can this Pod be placed on a node that repels most workloads? |
| Topology spread | How should replicas be distributed across zones or hosts? |
| PriorityClass | Which work should be scheduled first, and may it preempt lower priority work? |

A toleration grants eligibility. To target a specific group of nodes, pair it with a placement rule. A hard constraint may leave Pods Pending if no candidate satisfies it. QoS class and priority help explain eviction behavior under resource pressure, alongside actual usage relative to requests.

```bash
kubectl --context=minikube -n k8s-beginner get pods -o wide
kubectl --context=minikube get nodes --show-labels
kubectl --context=minikube -n k8s-beginner get events --sort-by=.metadata.creationTimestamp
```
## Choose the right scaling loop

| Mechanism | What changes | What to inspect |
| --- | --- | --- |
| HPA | Replica count using metrics | HPA conditions, metrics source, CPU requests |
| VPA | Recommended or managed Pod resource requests | Recommendations, update mode, disruption impact |
| KEDA | Workload replica demand driven by event sources | ScaledObject, trigger credentials, consumer lag |
| Cluster Autoscaler | Node count in existing configured groups | Pending Pods and group bounds |
| Karpenter | NodeClaims that meet workload needs | NodePool requirements, NodeClaims and limits |

HPA CPU utilization depends on CPU requests. If a VPA changes the same requests that utilization-based HPA uses as its denominator, design the two control loops deliberately. Pods need capacity after scaling, and a PodDisruptionBudget primarily limits voluntary evictions. Try the [HPA and PDB lab](../../kubernetes-delivery/interpret-cpu/index.html) and read [node maintenance](../../kubernetes-delivery/node-maintenance/index.html).

[Kubernetes scheduling](https://kubernetes.io/docs/concepts/scheduling-eviction/) · [HPA](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/) · [VPA](https://github.com/kubernetes/autoscaler/tree/master/vertical-pod-autoscaler)
