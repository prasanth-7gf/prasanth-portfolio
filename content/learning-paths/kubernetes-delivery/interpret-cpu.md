---
title: Interpret a CPU scaling signal
summary: Calculate utilization using the pod request and explain what the number means.
order: 3
visual:
  scene: compare
  caption: Both pods average 140m of CPU usage. Doubling the request changes utilization from 70% to 35%
    even though the work stays the same.
  bars:
  - label: 200m request
    value: 70
  - label: 400m request
    value: 35
  unit: '%'
diagram: {"type":"flow","title":"The HPA feedback loop","intro":"Follow the measurement from current CPU use to replica count.","nodes":[{"label":"Current usage and requests","text":"The Metrics API supplies usage. Requests provide the baseline for utilization.","tone":"blue","tag":"140m usage"},{"label":"Compare with target","text":"At a 200m request, 140m means 70%. The target tells the HPA whether to change replicas.","tone":"violet","edge":"Compute utilization","tag":"70% target"},{"label":"Adjust replica count","text":"The HPA updates the Deployment scale within its min and max bounds.","tone":"orange","edge":"Apply scaling decision"},{"label":"Measure again","text":"Wait for the new Pods and observe how the load is distributed.","tone":"green","edge":"Close the loop"}],"keep_visual":true}
---

## Use the request as the baseline

CPU requests are expressed in cores or millicores. For a utilization-based CPU target, average usage is compared with the requested CPU. A limit is a different configuration value.

## Practice

Two identical pods each request 200m. One uses 120m and the other uses 160m. Calculate average utilization. Then repeat the calculation if each pod requested 400m and usage stayed the same.

## Check your reasoning

Average usage is 140m. Relative to 200m it is 70%. Relative to 400m it is 35%. The workload did the same amount of work in both examples. Changing the request changed the interpretation of the metric.

## Add an HPA and disruption budget to the lab

<a href="../../../assets/examples/kubernetes/nginx-scaling.yaml" download>Download nginx-scaling.yaml</a>. This manifest targets `hello-nginx` from the [beginner lab](../../kubernetes-beginners/deploy-nginx/index.html). Start the lab again if you removed it.

```yaml
apiVersion: autoscaling/v2
kind: HorizontalPodAutoscaler
metadata:
  name: hello-nginx
spec:
  scaleTargetRef:
    apiVersion: apps/v1
    kind: Deployment
    name: hello-nginx
  minReplicas: 2
  maxReplicas: 4
  metrics:
    - type: Resource
      resource:
        name: cpu
        target:
          type: Utilization
          averageUtilization: 70
---
apiVersion: policy/v1
kind: PodDisruptionBudget
metadata:
  name: hello-nginx
spec:
  minAvailable: 1
  selector:
    matchLabels:
      app: hello-nginx
```

The HPA uses a 70% average CPU utilization target and limits the Deployment to two to four replicas. It needs metrics and CPU requests. The PDB asks eviction based operations such as a standard drain to leave one matching Pod available. A sudden node failure can still take Pods offline.

```bash
kubectl --context=minikube -n k8s-beginner set resources deployment/hello-nginx -c nginx --requests=cpu=100m
kubectl --context=minikube -n k8s-beginner rollout status deployment/hello-nginx
kubectl --context=minikube -n k8s-beginner top pods
```
If the Metrics API is missing, run `minikube addons enable metrics-server` and wait for `top pods` to return metrics. Then apply the downloaded manifest.

```bash
kubectl --context=minikube -n k8s-beginner apply -f nginx-scaling.yaml
kubectl --context=minikube -n k8s-beginner get hpa,pdb
kubectl --context=minikube -n k8s-beginner describe hpa hello-nginx
```
Inspect **Metrics** and **Conditions** if utilization shows as unknown. In a shared app, keep the requests in the app manifest and avoid repeatedly applying a fixed replica count when an HPA manages scaling.

```bash
kubectl --context=minikube -n k8s-beginner delete -f nginx-scaling.yaml
```

[Horizontal Pod Autoscaling](https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale/) · [Pod disruptions](https://kubernetes.io/docs/concepts/workloads/pods/disruptions/)
