---
title: Inspect nodes and plan maintenance
summary: Check node pressure, Karpenter replacements, DaemonSet rollouts and stuck Pod termination.
order: 6
visual:
  scene: page
  label: Before moving workloads
  items: [Node conditions, Pod owners, Disruption budgets, Replacement capacity]
  caption: Gather these four pieces of evidence before deliberately moving workloads off a node.
diagram: {"type":"flow","title":"Move workloads off a node safely","intro":"Compare this sequence with an unplanned node loss.","nodes":[{"label":"Inspect the node","text":"Check conditions, active Pods, disruption budgets and replacement capacity.","tone":"blue","tag":"describe node"},{"label":"Cordon","text":"Keep normal new workloads from being placed on the node.","tone":"violet","edge":"Stop new placement","tag":"cordon"},{"label":"Drain","text":"Use evictions for movable Pods and investigate a blocking disruption budget.","tone":"orange","edge":"Move workloads","tag":"drain"},{"label":"Return it to service","text":"Confirm the node is healthy and replacement workloads have recovered, then restore scheduling if needed.","tone":"green","edge":"Complete maintenance","tag":"uncordon"}]}
---

## Read node health and lifecycle

Replace `example-node` with the node name. Review node conditions, taints, resource requests and events before deciding whether a replacement or maintenance is needed.

```bash
kubectl get nodes -o wide --sort-by=.metadata.creationTimestamp
kubectl top nodes
kubectl describe node example-node
kubectl get pods -A --field-selector=spec.nodeName=example-node -o wide
kubectl get pdb -n demo-qa
```
If Karpenter is installed, check why it is replacing nodes. Recently created nodes suggest change, but the NodeClaim events and controller logs are better evidence of the reason. Replace `general` with your NodePool name. Adjust the namespace and Deployment name if your install differs.

```bash
kubectl get nodeclaims
kubectl get nodepools
kubectl get nodepool general -o yaml
kubectl logs -n karpenter deployment/karpenter --since=1h | grep -Ei 'disrupt|consolidat|terminat'
```
The Pod annotation `karpenter.sh/do-not-disrupt: "true"` can block voluntary disruption in supported cases. It can also delay consolidation and does not protect against every disruption, such as a node becoming unavailable. Check the active NodePool and Karpenter version before relying on it.

## Cordon, drain and restore scheduling

Cordon stops normal new scheduling. Drain evicts movable Pods and can wait on a PodDisruptionBudget. Review replica counts, replacement capacity and local data before starting. Run these as separate steps during an approved maintenance window.

```bash
kubectl cordon example-node
```

```bash
kubectl drain example-node --ignore-daemonsets
```

If drain reports `emptyDir` data, only add `--delete-emptydir-data` when that data can be lost. Review the workloads being affected. If the same node returns to service, restore scheduling after it is healthy.

```bash
kubectl uncordon example-node
```

## DaemonSets and Pods stuck terminating

```bash
kubectl get daemonsets -n monitoring
kubectl rollout status daemonset/log-agent -n monitoring
kubectl describe pod log-agent-abc123 -n monitoring
kubectl get pod log-agent-abc123 -n monitoring -o yaml
```
Check the Pod owner, node status, deletion timestamp, finalizers, volume attachment and the controller responsible for cleanup. A Pod on an unreachable node can still be running there even after Kubernetes removes its API record.

### Last-resort recovery commands

Force deletion removes the Pod record without waiting for the kubelet to confirm termination. Finalizer removal can skip required cleanup. Coordinate with the controller owner and verify that cleanup was completed or can safely be skipped before either command. Treat these as separate recovery options and replace the sample Pod name.

```bash
kubectl delete pod log-agent-abc123 -n monitoring --grace-period=0 --force
```

```bash
kubectl patch pod log-agent-abc123 -n monitoring --type=merge -p '{"metadata":{"finalizers":null}}'
```

[Drain reference](https://kubernetes.io/docs/reference/kubectl/generated/kubectl_drain/) · [Kubernetes finalizers](https://kubernetes.io/docs/concepts/overview/working-with-objects/finalizers/) · [Karpenter disruption](https://karpenter.sh/docs/concepts/disruption/)
