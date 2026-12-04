---
title: Ship and operate changes safely
summary: Compare Helm, Kustomize and GitOps, design rollouts, and learn where CRDs and operators fit.
order: 7
visual:
  scene: page
  label: Release path
  items: ["Commit configuration","Render or preview","Reconcile change","Verify serving health"]
  caption: A successful apply confirms acceptance. Readiness and a real request show whether the release can serve traffic.
diagram: {"type":"flow","title":"From a Git change to a healthy release","intro":"Each stage answers a different question about what will run.","nodes":[{"label":"Commit and review","text":"Version the image and the desired configuration.","tone":"blue","tag":"Git"},{"label":"Render and preview","text":"Use Helm or Kustomize and inspect the proposed differences.","tone":"violet","edge":"Check proposed state"},{"label":"Reconcile","text":"Argo CD or Flux applies the approved revision and reports drift or sync status.","tone":"orange","edge":"Deliver to the cluster","tag":"GitOps"},{"label":"Verify traffic","text":"Check readiness, metrics and a real request. Revert desired state if recovery calls for it.","tone":"green","edge":"Confirm the release","tag":"Health"}]}
---

## Choose how to describe and deliver a release

| Tool or pattern | Where it fits |
| --- | --- |
| Helm chart | Package and template Kubernetes objects with values and release history |
| Kustomize | Compose a base and environment overlays from plain manifests |
| CI | Build, scan, test and publish a versioned image |
| Argo CD or Flux | Reconcile a reviewed Git revision into the cluster |
| Argo Rollouts or a comparable controller | Progressively deliver canary or blue-green releases with health checks |

A CRD (CustomResourceDefinition) adds a resource type to the API. A controller can watch that resource and reconcile it. An operator uses this pattern to encode application operating knowledge, such as backups or restore, rather than merely installing manifests. Admission webhooks can enforce or default fields before changes persist. A GitOps controller is one reconciler that compares live state with an approved desired state.

## Plan for zero customer-visible downtime

Set readiness probes, capacity, and suitable `maxSurge` and `maxUnavailable` values for the rolling Deployment. Allow time for connection draining and graceful shutdown. Keep APIs and data migrations compatible while old and new versions overlap. Use a canary for a small percentage of traffic or blue-green for a cutover between two environments. Confirm metrics and app behavior, since a healthy Deployment can still serve bad responses.

```bash
kubectl kustomize ./overlays/staging
kubectl diff -k ./overlays/staging
helm template demo-api ./chart -f values-staging.yaml
kubectl get crd
kubectl api-resources
```
These preview commands assume you have an overlay and chart at the example paths. Build one local overlay that changes replica count, compare the output with the base, and design a rollback for a bad release. For a GitOps-managed app, revert desired state so reconciliation can restore it. Practice the [rollout commands](../../kubernetes-delivery/read-the-rollout/index.html) and [Helm release checks](../../kubernetes-delivery/helm-and-oidc/index.html).

[Kustomize](https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/) · [Kubernetes operator pattern](https://kubernetes.io/docs/concepts/extend-kubernetes/operator/) · [Argo CD](https://argo-cd.readthedocs.io/en/stable/)
