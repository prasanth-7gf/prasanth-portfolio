---
title: Read a rollout
summary: Tell the difference between a running container and a ready replica.
order: 1
visual:
  scene: rollout
  caption: All three pods use the new template. The two filled slots are ready to serve traffic. The outlined
    third slot still needs investigation.
  label: Updated pods
  ready: 2
  total: 3
---

## Follow the controller

A Deployment manages ReplicaSets, which manage pods. During a rollout, old and new ReplicaSets can coexist. A pod can be running while its readiness check still prevents it from receiving traffic.

## Practice

Imagine a deployment that desires three replicas. Three updated pods exist, but only two are ready. List the observations you need before declaring the release complete.

## Check your reasoning

Inspect the deployment conditions and the unready pod's events and readiness probe. Confirm which ReplicaSet owns it. Three updated pods show that the new template was used. Two ready replicas show that the application has yet to reach its intended serving capacity.

## Inspect and operate a rollout

Replace `demo-api` and `demo-qa` with your Deployment and namespace.

```bash
kubectl config current-context
kubectl get deploy,rs,pods -n demo-qa -l app=demo-api
kubectl rollout status deploy/demo-api -n demo-qa --timeout=2m
kubectl rollout history deploy/demo-api -n demo-qa
kubectl rollout history deploy/demo-api -n demo-qa --revision=2
kubectl describe deployment demo-api -n demo-qa
```
If revision 2 is the last known good revision, undo to that version after reviewing the change. If Helm or GitOps owns the workload, coordinate the fix in the source of truth.

```bash
kubectl rollout undo deployment/demo-api -n demo-qa --to-revision=2
```

A restart recreates Pods using the current template.

```bash
kubectl rollout restart deployment/demo-api -n demo-qa
```

After either action, watch the rollout and check that ready endpoints serve traffic.
