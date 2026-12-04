---
objectives: ["Explain when adding a node can help a Pending Pod.","Prove that an extra node solves a placement problem in a disposable local cluster."]
story: ["The manager wants two cooks at separate stations, but the kitchen has only one station. The second cook waits.","Once another station opens, the work can start. Asking for more cooks did not build a new station."]
diagrams: [{"title":"Pod count and node count","description":"The app controller and node provisioner solve different problems.","steps":[{"icon":"api","label":"Deployment asks for two","caption":"The application has a desired replica count."},{"icon":"pod","label":"One Pod waits","caption":"The scheduler finds no feasible existing node for the second Pod."},{"icon":"node","label":"A new node may help","caption":"A node autoscaler can provision capacity when an allowed node type could fit the Pod."}]},{"title":"Check the reason for Pending","description":"Adding capacity only helps certain problems.","steps":[{"icon":"api","label":"Read scheduling events","caption":"Find whether a resource or placement rule blocks the Pod."},{"icon":"node","label":"Model a new node","caption":"Check whether any new node would satisfy that rule."},{"icon":"pod","label":"Verify placement","caption":"Watch the pending Pod land on the new eligible node."}]}]
mapping: ["node-autoscaling","unschedulable","pod-anti-affinity","node"]
lab_file: "assets/examples/kubernetes-course/scaling/pizza-node-capacity.yaml"
lab: |
  ### Show a real placement constraint
  
  The second Pod needs a different node hostname. Use a new local profile with enough Docker capacity for a second node.
  
  ```bash
  minikube start -p pizza-capacity --driver=docker --nodes=1
  kubectl --context=pizza-capacity -n default apply -f pizza-node-capacity.yaml
  kubectl --context=pizza-capacity -n default get pods -l app=pizza-capacity -o wide
  ```
  
  Wait until one Pod is Running and the other is Pending. If a row is still starting, repeat the listing. Describe the Pending Pod by its actual name:
  
  ```bash
  kubectl --context=pizza-capacity -n default describe pod PENDING_POD
  ```
  
  Look for a failed scheduling event that mentions Pod anti-affinity. This is an intentional rule in the downloaded YAML.
  
  ### Add capacity that satisfies the rule
  
  ```bash
  minikube -p pizza-capacity node add --worker
  kubectl --context=pizza-capacity get nodes
  kubectl --context=pizza-capacity -n default rollout status deployment/pizza-capacity --timeout=300s
  kubectl --context=pizza-capacity -n default get pods -l app=pizza-capacity -o wide
  ```
  
  Both Pods should be Ready on different nodes. The lab adds a node by hand. In an automated setup, a node autoscaler can act on scheduling signals and provider-specific rules.
  
  ### Clean up
  
  Remove the dedicated practice cluster after you finish with `minikube delete -p pizza-capacity`. This releases both local nodes.
mistakes: [{"title":"Expecting node autoscaling to fix every Pending Pod.","notice":"Fix impossible placement rules, missing dependencies, or provider limits separately. Read scheduling events first."},{"title":"Treating HPA as a node manager.","notice":"HPA changes desired Pod replicas. A different system supplies nodes."}]
mnemonic: "More Pods may need more nodes."
rule: "Add capacity when a feasible new node can fix the scheduling constraint."
recap: ["Node autoscaling provides or removes node capacity.","A Pod has to be unschedulable for a reason a new permitted node can solve.","Compare Pod count and node count after scaling."]
reference: {"url":"learning-paths/kubernetes-delivery/node-maintenance/index.html","title":"Inspect nodes and plan maintenance"}
docs: "https://kubernetes.io/docs/concepts/cluster-administration/node-autoscaling/"
---

## Add a station for a Pod that cannot fit

A Pod is **unschedulable** when no current node can run it under its constraints. One possible response is **node autoscaling**, which changes the available node capacity.

**Pod anti-affinity** can prevent matching Pods from sharing the same location label. This lab requires a different hostname for each copy.

<!-- second-diagram -->

Cluster Autoscaler and Karpenter are examples of implementations. Their provider and pool limits matter. A new node does not help a Pod that asks for a label no permitted node can have.
