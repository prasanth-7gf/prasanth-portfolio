---
title: Diagnose a failing Pod
summary: Find a failing Pod, read its events and previous container logs, and check CPU or memory pressure.
order: 5
visual:
  scene: page
  label: First incident checks
  items: [Confirm context, List Pods, Read events, Read previous logs]
  caption: A Pod status tells you where to look. Events and logs tell you what happened.
diagram: {"type":"branches","title":"A Pod status is a clue","intro":"Select the status shown by kubectl get pods and follow the matching evidence.","nodes":[{"label":"Pending","text":"Check unsatisfied placement rules, resource requests and pending claims.","tone":"orange","edge":"Pod is not scheduled"},{"label":"ImagePullBackOff","text":"Check the image name, registry access and pull credentials in Events.","tone":"violet","edge":"Image could not be pulled"},{"label":"CrashLoopBackOff","text":"Read previous logs and the last termination reason. For OOMKilled, compare memory limits with historical usage.","tone":"rose","edge":"Container keeps restarting"},{"label":"Running, 0/1 ready","text":"Check the readiness probe and its port or path before tracing traffic.","tone":"cyan","edge":"App started but cannot serve"}],"root":{"label":"Inspect the Pod","text":"Start with describe and the Events section, then read container details.","tone":"blue","tag":"describe pod"}}
---

## The sequence to remember

**Context → get → describe → logs → top.** Start with a question such as “Why did this container restart?” In the snippets, replace `demo-api-abc123` with a real Pod name and `api` with the container name.

```bash
kubectl config current-context
kubectl get pods -n demo-qa -o wide
kubectl get pods -A
kubectl get pods -A --field-selector=status.phase=Pending
kubectl get nodes -o wide
kubectl get events -n demo-qa --sort-by=.lastTimestamp
```
The phase filter finds Pending Pods. A Pod with a Running phase can still have a container in `CrashLoopBackOff` or a failed readiness probe. Review `READY`, `STATUS`, and `RESTARTS` in the full listing. For a live view, run `kubectl get pods -n demo-qa -w` and stop it with Ctrl+C.

## Read the right evidence

```bash
kubectl describe pod demo-api-abc123 -n demo-qa
kubectl get pod demo-api-abc123 -n demo-qa -o yaml
kubectl top pod demo-api-abc123 -n demo-qa --containers
kubectl top pods -n demo-qa
```
In `describe`, read **Events**, **Last State**, restart counts, and probe failures. `kubectl top` requires the Metrics API and reports recent usage. An OOM failure may need historical metrics to confirm what happened before a restart.

## Get the logs you need

```bash
kubectl logs demo-api-abc123 -n demo-qa
kubectl logs demo-api-abc123 -n demo-qa --all-containers --since=1h --timestamps --prefix
kubectl logs demo-api-abc123 -n demo-qa -c api --previous
kubectl logs demo-api-abc123 -n demo-qa -c api -f --tail=100
```
Use `--since=1h` for recent history, `--previous` for the last terminated instance of a container in this Pod, and `-f --tail=100` to follow new entries after showing the last 100 lines. If needed and the image includes a shell, open one with:

```bash
kubectl exec -it demo-api-abc123 -n demo-qa -c api -- sh
```
A Pod can disappear after replacement. Use your central log store for old Pods and longer history.

[Official kubectl quick reference](https://kubernetes.io/docs/reference/kubectl/quick-reference/)
