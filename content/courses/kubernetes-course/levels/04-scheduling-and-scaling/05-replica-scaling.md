---
objectives: ["Explain how HPA uses a signal to change replica count.","Compare CPU-based scaling with a scheduled signal from KEDA."]
story: ["The counter gets busy at lunch. A manager checks how hard the cooks are working and opens more stations.","A delivery queue or a known lunch window can also tell the manager to staff up."]
diagrams: [{"title":"HPA adds replicas","description":"Use a measured signal and a target within minimum and maximum limits.","steps":[{"icon":"api","label":"Metrics Server","caption":"Reports resource usage for the Pods."},{"icon":"api","label":"HPA","caption":"Compares observed CPU utilization to its target."},{"icon":"pod","label":"Deployment","caption":"Receives a new desired replica count if the controller needs a change."}]},{"title":"KEDA adds another kind of signal","description":"A scaler can observe events or a scheduled window.","steps":[{"icon":"api","label":"Event source","caption":"A backlog or active time window supplies the signal."},{"icon":"api","label":"ScaledObject","caption":"Names the workload and configures its trigger."},{"icon":"pod","label":"More or fewer Pods","caption":"KEDA coordinates activation and its managed HPA scales the active workload."}]}]
mapping: ["horizontal-autoscaling","metrics-server","cpu-utilization","keda","scaled-object"]
lab_files: ["assets/examples/kubernetes-course/scaling/pizza-hpa.yaml","assets/examples/kubernetes-course/scaling/pizza-keda.yaml"]
lab: |
  ### Scale the CPU example in Minikube
  
  ```bash
  minikube -p pizza-lab addons enable metrics-server
  kubectl --context=pizza-lab -n kube-system rollout status deployment/metrics-server --timeout=180s
  kubectl --context=pizza-lab -n default apply -f pizza-hpa.yaml
  kubectl --context=pizza-lab -n default rollout status deployment/pizza-demand --timeout=180s
  kubectl --context=pizza-lab -n default get hpa pizza-demand
  ```
  
  It can take a minute for CPU metrics to arrive. Wait until `kubectl --context=pizza-lab -n default top pods` returns measurements.
  
  Create a request loop **inside** the local practice cluster. It only calls the sample Service.
  
  ```bash
  kubectl --context=pizza-lab -n default run pizza-demand-load --restart=Never --image=busybox:1.37.0 -- /bin/sh -c "while sleep 0.01; do wget -q -O- http://pizza-demand; done"
  kubectl --context=pizza-lab -n default get hpa pizza-demand -w
  ```
  
  Look for CPU utilization above the 50% target and a replica count above one if the load and metrics are sufficient. The HPA can go up to three. Stop the watch with Ctrl+C.
  
  ```bash
  kubectl --context=pizza-lab -n default delete pod pizza-demand-load
  kubectl --context=pizza-lab -n default delete -f pizza-hpa.yaml
  ```
  
  The load Pod is separate, so remove it before deleting the app.
  
  ### Optional: scale a different app with KEDA
  
  The second YAML defines a separate app and a time-based trigger. Use [Helm](https://helm.sh/docs/intro/install/) and the local `pizza-keda` profile. KEDA v2.20 lists Kubernetes v1.35 in its tested range.
  
  ```bash
  minikube start -p pizza-keda --driver=docker --kubernetes-version=v1.35.0
  helm repo add kedacore https://kedacore.github.io/charts
  helm repo update kedacore
  helm --kube-context=pizza-keda upgrade --install keda kedacore/keda --version 2.20.0 -n keda --create-namespace
  kubectl --context=pizza-keda -n keda rollout status deployment/keda-operator --timeout=300s
  ```
  
  Before applying, edit the two cron times to bracket the current UTC time if you want to see the active state now. The example window is 11:00 through 13:59 UTC.
  
  ```bash
  kubectl --context=pizza-keda -n default apply -f pizza-keda.yaml
  kubectl --context=pizza-keda -n default get scaledobject,hpa,deployment
  ```
  
  Watch the Deployment. Allow time for scaling. With only this trigger, expect two replicas inside the window and zero outside it once the cooldown finishes.
  
  ### Clean up
  
  If you created the dedicated optional profile, delete it when done: `minikube delete -p pizza-keda`. Keep the main `pizza-lab` profile for later work.
mistakes: [{"title":"CPU utilization stays unknown.","notice":"Check Metrics Server, app readiness, and CPU requests on the target containers."},{"title":"Configuring both autoscalers on the same app.","notice":"A ScaledObject normally manages an HPA for its target. Keep this lab's two targets separate."}]
mnemonic: "Read a signal, change the count."
rule: "Use HPA for a measured scaling target and KEDA when a trigger such as an event source drives demand."
recap: ["Horizontal scaling changes the number of replicas.","The CPU utilization target compares CPU usage with requested CPU.","KEDA can use triggers such as a queue or a time window."]
reference: {"url":"learning-paths/kubernetes-delivery/interpret-cpu/index.html","title":"Interpret an HPA CPU signal"}
docs: "https://kubernetes.io/docs/tasks/run-application/horizontal-pod-autoscale-walkthrough/"
---

## Add workers when demand grows

The **HorizontalPodAutoscaler (HPA)** changes replica count. For CPU utilization, it compares measured usage with CPU requests. **Metrics Server** supplies resource metrics in this lab.

If a Pod uses 50m CPU with a 100m request, the utilization is 50%. The target describes a desired average across the applicable Pods.

<!-- second-diagram -->

**KEDA** supports other triggers. A **ScaledObject** names the workload and signal. The example uses a time window; production workloads can also scale on things like queue length.
