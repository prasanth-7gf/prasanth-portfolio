---
title: Trace a request through a Service
summary: Use labels, ready endpoints and target ports to locate a routing mismatch.
order: 2
visual:
  scene: search
  caption: 'The ready pod is labeled app: api. The Service asks for app: api-v2, so this pod never becomes
    one of its endpoints.'
  label: Service selector
  focus: 'app: api-v2'
diagram: {"type":"flow","title":"Trace one request to the application port","intro":"At each step, compare the expected setting with what is running.","nodes":[{"label":"Client or Ingress","text":"Verify the hostname and route to the expected Service.","tone":"blue"},{"label":"Service","text":"Check the selector, Service port, and the Pod targetPort.","tone":"violet","edge":"Route to the Service","tag":"port"},{"label":"EndpointSlice","text":"Verify at least one matching Pod address is marked ready.","tone":"cyan","edge":"Find a ready backend","tag":"endpoints"},{"label":"Pod listener","text":"Confirm the app is listening on that address and port.","tone":"green","edge":"Connect to the app","tag":"targetPort"}],"feedback":"If EndpointSlices have no ready entries, check the selector and readiness before investigating the app port."}
---

## Trace the route

Start with the Service selector. Compare it with pod labels, then inspect the ready endpoints and the target port. Each step addresses a different reason a request might fail.

## Practice

A pod has the label `app: api` and listens on port 3000. A Service selects `app: api-v2` and forwards to port 3000. The container is ready. Which object would you inspect first, and what would you expect to see?

## Check your reasoning

Inspect the Service and its EndpointSlices. With no other matching pods, the selector produces no backend for this pod. Changing its CPU limit or the external listener would leave the selector mismatch in place.

## Follow traffic through the cluster

```bash
kubectl get svc,ingress -n demo-qa
kubectl get endpoints -n demo-qa
kubectl describe svc demo-api -n demo-qa
kubectl get endpointslices -n demo-qa -l kubernetes.io/service-name=demo-api -o wide
kubectl get pods -n demo-qa --show-labels
kubectl get cm,secret -n demo-qa
```
Use EndpointSlices as the primary backend check. The older Endpoints resource can still appear on existing clusters. If the Service exposes port 80, use this command to test a selected backend Pod. Port forwarding bypasses the normal path through the Service.

```bash
kubectl port-forward svc/demo-api 8080:80 -n demo-qa
```

## Diagnose connection refused on port 3003

Run the TCP check from the original caller or an authorized environment with the same network path. For a Pod caller, use `kubectl exec` if its container has the tools. Set `HOST` to the actual hostname the app called. A refusal usually indicates a rejected connection or no listener. For a timeout, check reachability and whether packets are being dropped.

```bash
HOST=demo-api.demo-qa.svc.cluster.local
nc -vz -w 3 "$HOST" 3003
timeout 3 bash -c 'exec 3<>"/dev/tcp/$1/3003"' _ "$HOST"
curl -v --max-time 10 "http://$HOST:3003/healthz"
```
Use the Bash probe if `nc` is unavailable and `curl` for HTTP. For Redis, use `redis-cli -h REDIS_HOST -p 6379 ping` from the appropriate network and add `--tls` if the endpoint requires it.
