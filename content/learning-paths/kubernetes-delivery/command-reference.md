---
title: Find the right Kubernetes command
summary: Look up everyday kubectl commands for resources, manifests, change previews and help.
order: 9
visual:
  scene: page
  label: Command families
  items: [Find resources, Read evidence, Preview changes, Learn flags]
  caption: Pick a command that answers your question. Use describe for events and logs for container output.
---

## Quick lookup

| Question | Command |
| --- | --- |
| Which cluster am I on? | `kubectl config current-context` |
| Which node is the Pod on? | `kubectl get pods -o wide` |
| Why is the Pod failing? | `kubectl describe pod` and `kubectl get events` |
| What happened before the restart? | `kubectl logs --previous` |
| How much CPU or memory is in use? | `kubectl top pod` and `kubectl top node` |
| Where are the Service backends? | `kubectl get endpointslices` |
| What changed in the release? | `kubectl rollout history` or `helm history` |
| Which fields are supported in YAML? | `kubectl explain` |

## Discover and inspect resources

`-n` selects one namespace, `-A` lists across namespaces, and `-l` filters by label. The name `kubectl get all` refers to a limited set. Query configuration, security and storage objects directly.

```bash
kubectl get namespaces
kubectl api-resources
kubectl api-versions
kubectl get deploy,rs,sts,ds,job,cronjob -n demo-qa
kubectl get configmap,secret,serviceaccount,role,rolebinding -n demo-qa
kubectl get pvc -n demo-qa
kubectl get pv,storageclass
kubectl get pods -n demo-qa -l app=demo-api --show-labels
kubectl get deployment demo-api -n demo-qa -o yaml
```
Secret names and types are sufficient for an existence check. Treat Secret data as sensitive.

## Preview a change before applying

Use the Minikube namespace and YAML from the [beginner lab](../../kubernetes-beginners/deploy-nginx/index.html). For `kubectl diff`, exit status 1 signals differences and a status greater than 1 signals an error.

```bash
kubectl --context=minikube -n k8s-beginner apply --dry-run=server -f hello-nginx.yaml
kubectl --context=minikube -n k8s-beginner diff -f hello-nginx.yaml
```
```bash
kubectl --context=minikube -n k8s-beginner apply -f hello-nginx.yaml
```

## Look up a flag or field

```bash
kubectl --help
kubectl logs --help
kubectl rollout --help
kubectl explain deployment.spec.template.spec
kubectl explain service.spec.ports
kubectl explain horizontalpodautoscaler.spec.metrics --api-version=autoscaling/v2
helm upgrade --help
man ss
```

[Full kubectl command reference](https://kubernetes.io/docs/reference/kubectl/)
