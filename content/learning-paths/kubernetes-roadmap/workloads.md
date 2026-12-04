---
title: Choose the right workload
summary: Match an application to a Kubernetes controller and understand how it starts, stays healthy, and receives configuration.
order: 1
visual:
  scene: page
  label: Workload questions
  items: ["Long running or finite?","Identical or stable identities?","One per node?","Scheduled or on demand?"]
  caption: The controller you choose defines what Kubernetes keeps running or tries to finish.
diagram: {"type":"branches","title":"Which controller fits what you need to run?","intro":"Choose the controller by what it should keep running or finish.","nodes":[{"label":"Deployment","text":"Keeps a replica count for interchangeable Pods such as web servers.","tone":"violet","edge":"Replaceable replicas"},{"label":"StatefulSet","text":"Gives replicas stable identities and can create a claim per replica.","tone":"cyan","edge":"Stable name or storage"},{"label":"DaemonSet","text":"Runs a Pod on eligible nodes, commonly for logging or monitoring.","tone":"green","edge":"One agent per eligible node"},{"label":"Job or CronJob","text":"A Job runs to completion. A CronJob creates Jobs on a schedule.","tone":"orange","edge":"Finite or scheduled work"}],"root":{"label":"The app’s lifecycle","text":"Do you need steady copies, stable identity, one agent per node, or work that ends?","tone":"blue"}}
---

## Review the object lifecycle

Start with [the deployment walkthrough](../../kubernetes-beginners/follow-the-deployment/index.html). The API server accepts changes, etcd stores API state, controllers reconcile desired state, the scheduler picks a node, and the kubelet works with a container runtime. Namespaces scope names and policies for most workload objects. Nodes and persistent volumes are cluster scoped.

A Pod can remain Terminating while a finalizer waits for required cleanup. Events give short-lived evidence of actions such as scheduling or a failed image pull. Inspect them before deciding whether an object is safe to remove.

A label is a key-value pair you can select on, such as `app=hello-nginx`. An annotation holds metadata for humans or tools. An owner reference records which object manages a dependent object, such as a ReplicaSet managing a Pod. The selector and the owner reference answer different questions.

## Pick the controller

| Controller | Use it for | Example |
| --- | --- | --- |
| Deployment → ReplicaSet | Replaceable replicas of a long-running application | NGINX web tier |
| StatefulSet | Stable Pod names and per-replica volume claims | Database replicas |
| DaemonSet | A Pod on each eligible node | A log agent |
| Job | Work that should run to completion | A batch import |
| CronJob → Job | Work that repeats on a schedule | A nightly report |

A ConfigMap stores nonsecret inputs. A Secret is for sensitive inputs. Base64 encoding does not encrypt data. Use restricted access and manage real credentials outside source code. Inject either resource as environment variables or mount it as files. Changing environment-based input requires new Pods to pick it up.

## Give each probe one job

| Probe | Failure means | What Kubernetes does |
| --- | --- | --- |
| Startup | The app has not started in time | Restarts the container after the threshold; startup gates the other probes |
| Readiness | The app cannot serve normal traffic yet | Marks it unready so the Service stops selecting it for regular traffic |
| Liveness | The app needs a restart to recover | Restarts the container after the threshold |

In your local NGINX lab, add a failing readiness path in a copy of the manifest and watch endpoints during rollout. Restore the original path and confirm the rollout completes. Try a short Job next, then inspect which Pod it owns.

```bash
kubectl --context=minikube -n k8s-beginner create job print-date --image=busybox:1.37 -- date
kubectl --context=minikube -n k8s-beginner wait --for=condition=complete job/print-date --timeout=90s
kubectl --context=minikube -n k8s-beginner logs job/print-date
kubectl --context=minikube -n k8s-beginner delete job print-date
```
[Kubernetes workloads](https://kubernetes.io/docs/concepts/workloads/) · [Probe behavior](https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/)
