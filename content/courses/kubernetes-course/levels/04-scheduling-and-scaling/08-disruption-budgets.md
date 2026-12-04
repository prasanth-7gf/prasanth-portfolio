---
objectives: ["Explain what a PodDisruptionBudget protects during planned maintenance.","Read a budget with two available Pods, then add a third and observe the allowance."]
story: ["The manager needs two working counters during repairs. With exactly two open counters, neither can close for the repair.","A third opens. There is now room to close one for planned work and keep two serving."]
diagrams: [{"title":"Count what can leave","description":"A budget compares ready Pods with its desired healthy count.","steps":[{"icon":"pod","label":"Two healthy Pods","caption":"The budget needs both to stay available."},{"icon":"api","label":"Allowed disruptions: zero","caption":"A voluntary eviction respecting the budget would wait."},{"icon":"pod","label":"Third healthy Pod","caption":"One disruption can now be allowed."}]},{"title":"Check the kind of disruption","description":"A PDB applies along a specific path.","steps":[{"icon":"node","label":"Planned eviction","caption":"An Eviction API request checks the budget."},{"icon":"api","label":"Inspect the allowance","caption":"Zero can block a drain that uses the eviction path."},{"icon":"node","label":"Sudden node loss","caption":"A PDB cannot prevent involuntary outages."}]}]
mapping: ["disruption-budget","voluntary-disruption","eviction","readiness-probe"]
lab_file: "assets/examples/kubernetes-course/scaling/pizza-pdb.yaml"
lab: |
  ### Inspect a tight budget
  
  ```bash
  kubectl --context=pizza-lab -n default apply -f pizza-pdb.yaml
  kubectl --context=pizza-lab -n default rollout status deployment/pizza-maintenance --timeout=180s
  kubectl --context=pizza-lab -n default get pdb pizza-maintenance
  ```
  
  With two ready Pods and `minAvailable: 2`, expect `ALLOWED DISRUPTIONS` to be zero.
  
  ### Create one extra healthy replica
  
  ```bash
  kubectl --context=pizza-lab -n default scale deployment/pizza-maintenance --replicas=3
  kubectl --context=pizza-lab -n default rollout status deployment/pizza-maintenance --timeout=180s
  kubectl --context=pizza-lab -n default wait "--for=jsonpath={.status.disruptionsAllowed}=1" pdb/pizza-maintenance --timeout=90s
  kubectl --context=pizza-lab -n default get pdb pizza-maintenance
  ```
  
  ```text
  NAME                MIN AVAILABLE   MAX UNAVAILABLE   ALLOWED DISRUPTIONS
  pizza-maintenance   2               N/A               1
  ```
  
  One healthy Pod could be evicted through the budget-aware path while leaving two. This exercise reads the allowance without draining the node.
  
  ### Clean up
  
  ```bash
  kubectl --context=pizza-lab -n default delete -f pizza-pdb.yaml
  ```
mistakes: [{"title":"Assuming a PDB blocks direct Pod deletion.","notice":"It applies to the Eviction API. A direct delete can bypass it."},{"title":"Using zero slack and expecting normal drains.","notice":"Check the allowed count and confirm enough healthy replicas and capacity before maintenance."}]
mnemonic: "Healthy count minus minimum gives headroom."
rule: "Check disruption allowance before planned eviction and use spread and recovery for unexpected loss."
recap: ["A PDB can limit voluntary evictions for matching Pods.","Its healthy count depends on readiness.","It does not prevent sudden node failure or enforce Deployment rollout settings."]
reference: {"url":"learning-paths/kubernetes-delivery/node-maintenance/index.html","title":"Plan node maintenance and drain safely"}
docs: "https://kubernetes.io/docs/tasks/run-application/configure-pdb/"
---

## Keep enough counters open during maintenance

A **voluntary disruption** is planned work that interrupts a Pod, such as a maintenance eviction. An **eviction** asks the API to remove a Pod with disruption checks.

A **PodDisruptionBudget (PDB)** describes how much disruption is acceptable for a group of Pods. Here `minAvailable: 2` asks to keep two healthy matching Pods available.

<!-- second-diagram -->

A failing node can still take Pods with it. Use placement across failure domains, enough capacity, and recovery planning for that case.
