---
objectives: ["Explain what requests do during scheduling and what limits do at runtime.","Use events to see why a Pod with an oversized CPU request cannot fit."]
story: ["A cook asks for a small workbench and agrees not to use more than a set amount of oven time. The manager checks whether a station can fit the request.","Another cook asks for a thousand ovens. The ticket waits because no station can fit it."]
diagrams: [{"title":"Reserve room before work starts","description":"The scheduler compares requests with the node's available scheduling budget.","steps":[{"icon":"pod","label":"Pod request","caption":"The ticket asks for 100m CPU and 64Mi memory."},{"icon":"node","label":"Node budget","caption":"The scheduler checks allocatable resources and existing requests."},{"icon":"api","label":"Placement","caption":"A Pod that fits can be assigned. A Pod that cannot fit stays Pending."}]},{"title":"Limits take effect while running","description":"CPU and memory use have different consequences.","steps":[{"icon":"container","label":"CPU limit","caption":"The process may be throttled when it tries to use too much CPU."},{"icon":"container","label":"Memory limit","caption":"Memory pressure at the limit can lead to the container being killed."},{"icon":"api","label":"Check runtime evidence","caption":"Read metrics, events, and the container's last state."}]}]
mapping: ["resource-request","resource-limit","allocatable","cpu-throttling"]
lab_file: "assets/examples/kubernetes-course/scaling/pizza-resource-budget.yaml"
lab: |
  ### Compare two requests
  
  Use the one-node `pizza-lab` profile from Foundations. The oversized Pod asks for 1,000 CPU cores. It is designed to stay Pending on a local laptop cluster.
  
  ```bash
  kubectl --context=pizza-lab -n default apply -f pizza-resource-budget.yaml
  kubectl --context=pizza-lab -n default wait --for=condition=Ready pod/pizza-budget-fit --timeout=180s
  kubectl --context=pizza-lab -n default get pods pizza-budget-fit pizza-budget-too-big
  kubectl --context=pizza-lab -n default describe pod pizza-budget-too-big
  ```
  
  ```text
  pizza-budget-fit       1/1   Running   0   ...
  pizza-budget-too-big   0/1   Pending   0   ...
  ...
  Warning   FailedScheduling   ...   Insufficient cpu
  ```
  
  Age and event wording vary. The fit Pod asks for `100m` CPU, or one tenth of a core. Compare its request with the oversized Pod in the YAML.
  
  To see the budget the scheduler works with, run `kubectl --context=pizza-lab describe node`. Look for **Allocatable** and **Allocated resources**.
  
  ### Clean up
  
  ```bash
  kubectl --context=pizza-lab -n default delete -f pizza-resource-budget.yaml
  ```
mistakes: [{"title":"Scheduling from a CPU usage snapshot.","notice":"A quiet node can still have its capacity committed through other Pods' requests."},{"title":"Treating CPU and memory limits as the same.","notice":"An enforced CPU limit can throttle. Memory overuse can lead to an OOM kill."}]
mnemonic: "Request to fit. Limit to run."
rule: "Use realistic requests so the scheduler can place the Pod and set runtime limits with care."
recap: ["Requests are used for placement.","Limits constrain runtime usage.","A FailedScheduling event explains why a Pod did not fit."]
reference: {"url":"learning-paths/kubernetes-beginners/follow-the-deployment/index.html","title":"Follow a Pod from the API to a node"}
docs: "https://kubernetes.io/docs/concepts/configuration/manage-resources-containers/"
---

## A workbench budget for each container

A **resource request** is the CPU or memory a container asks Kubernetes to account for at placement. The scheduler uses those requests, not the app's current CPU reading.

**Allocatable** is the share of node resources Kubernetes makes available to Pods. Already assigned requests reduce the budget for new Pods.

<!-- second-diagram -->

A **resource limit** sets a runtime boundary. CPU limits can slow a busy process through **throttling**. If a container is killed for exhausting its allowed memory, you may see **OOMKilled**.

Setting a request does not mean the process uses that amount all the time.
