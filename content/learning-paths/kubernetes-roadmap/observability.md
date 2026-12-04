---
title: Read metrics, logs and traces together
summary: Use observability signals, service objectives and incident evidence to isolate a failure.
order: 6
visual:
  scene: page
  label: Start from a slow request
  items: ["Latency and error rate","Replica and node health","Correlated application logs","Trace spans and downstream calls"]
  caption: A shared timestamp or request ID helps you connect symptoms across signals.
---

## Choose the signal for the question

| Signal | Question | Example tools |
| --- | --- | --- |
| Metrics | How often and how widespread? | Prometheus, kube-state-metrics, node exporter, Grafana, CloudWatch |
| Logs | What happened at this time? | kubectl logs, Loki, CloudWatch Logs |
| Traces | Which component used the time? | OpenTelemetry Collector, Tempo or Jaeger |
| Events and audit records | What did a controller or an API caller do? | kubectl events, Kubernetes or EKS audit logs |

Metrics Server supplies resource usage to `kubectl top` and can support a resource HPA. Prometheus is a separate monitoring system. kube-state-metrics exposes Kubernetes object state while node and container exporters report runtime resource use. Design dashboards around latency, traffic, errors and saturation. Watch p95/p99 with request rate and error rate so one traffic burst or a tiny sample does not dominate your diagnosis.

## Investigate in order

<figure class="lesson-flow">
<figcaption>Intermittent latency</figcaption>
<ol role="list">
<li><strong>Scope</strong>Check the time window and whether errors affect every request, one route or one zone.</li>
<li><strong>Correlate</strong>Compare request latency with CPU throttling, restarts, readiness and recent releases.</li>
<li><strong>Trace</strong>Find which hop used the latency budget. Check database or upstream dependency spans.</li>
<li><strong>Verify</strong>Repeat the request and confirm that the symptom and supporting metrics recovered.</li>
</ol>
</figure>

Set a service level indicator such as successful request rate or p95 latency. A service level objective sets a target over a window. Use an error budget to prioritize reliability work and use alert thresholds that account for duration and user impact. Alertmanager can route and group Prometheus alerts.

```bash
kubectl get events -n demo-qa --sort-by=.metadata.creationTimestamp
kubectl top pod -n demo-qa --containers
kubectl logs deployment/demo-api -n demo-qa --all-containers --since=15m --timestamps --prefix
```
A Deployment logs command without a request for all its Pods can select a single Pod. For complete cross-replica results, use your central logs or a label selector with appropriate stream limits. Practice correlating a Pod restart with a trace and justify which further observation would prove the cause.

[Prometheus overview](https://prometheus.io/docs/introduction/overview/) · [OpenTelemetry signals](https://opentelemetry.io/docs/concepts/signals/) · [Pod troubleshooting](../../kubernetes-delivery/diagnose-a-pod/index.html)
