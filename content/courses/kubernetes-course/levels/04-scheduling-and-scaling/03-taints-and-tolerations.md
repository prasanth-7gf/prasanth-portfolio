---
objectives: ["Explain how a taint repels a Pod and a toleration removes that obstacle.","Show a tolerated Pod running beside a Pending Pod in a one-node practice cluster."]
story: ["The restaurant puts a sign on one station: reserved for trained cooks. Walk-ins can work elsewhere.","A badge lets a trained cook work at that station. The badge does not tell the manager to put them there."]
diagrams: [{"title":"A sign on the node","description":"An unmatched NoSchedule taint filters out a new Pod.","steps":[{"icon":"node","label":"Reserved station","caption":"A taint marks the node with a NoSchedule effect."},{"icon":"pod","label":"No toleration","caption":"The walk-in Pod cannot use that node."},{"icon":"pod","label":"Matching toleration","caption":"The reserved cook can be considered."}]},{"title":"Permission is not placement","description":"Pair eligibility with a placement rule if needed.","steps":[{"icon":"api","label":"Toleration","caption":"Allows the Pod to pass the matching taint filter."},{"icon":"api","label":"Selector or affinity","caption":"Can require the Pod to use the intended station."},{"icon":"node","label":"Other constraints","caption":"Capacity and other rules still apply."}]}]
mapping: ["taint","toleration","node-affinity","node"]
lab_file: "assets/examples/kubernetes-course/scaling/pizza-taints.yaml"
lab: |
  ### Set the sign in a separate cluster
  
  Do not taint a shared cluster for this lab. Start a separate local profile and use its actual node name in place of `NODE_NAME`.
  
  ```bash
  minikube start -p pizza-taints --driver=docker
  kubectl --context=pizza-taints get nodes
  kubectl --context=pizza-taints taint node NODE_NAME course.pizza/oven=reserved:NoSchedule
  kubectl --context=pizza-taints -n default apply -f pizza-taints.yaml
  kubectl --context=pizza-taints -n default wait --for=condition=Ready pod/pizza-reserved-cook --timeout=180s
  kubectl --context=pizza-taints -n default get pods pizza-walk-in pizza-reserved-cook -o wide
  ```
  
  The reserved cook should run. On this one-node profile the walk-in stays Pending. Use `kubectl --context=pizza-taints -n default describe pod pizza-walk-in` and look for an untolerated taint.
  
  ### Take down the sign
  
  ```bash
  kubectl --context=pizza-taints taint node NODE_NAME course.pizza/oven:NoSchedule-
  kubectl --context=pizza-taints -n default wait --for=condition=Ready pod/pizza-walk-in --timeout=180s
  ```
  
  The walk-in now has a feasible node.
  
  ### Clean up
  
  ```bash
  kubectl --context=pizza-taints -n default delete -f pizza-taints.yaml
  ```
  
  If this profile exists only for the exercise, you can delete it with `minikube delete -p pizza-taints`.
mistakes: [{"title":"Thinking a toleration attracts the Pod.","notice":"Add a selector or affinity when you also need to require a particular node group."},{"title":"Assuming NoSchedule removes running workloads.","notice":"It blocks new unmatched placement. NoExecute has different eviction behavior."}]
mnemonic: "Taint repels. Toleration permits."
rule: "Reserve a node with a taint, and add only the matching toleration to the intended workloads."
recap: ["The taint is on the node.","The toleration is on the Pod.","Feasibility still depends on the other scheduling rules."]
reference: {"url":"learning-paths/kubernetes-beginners/follow-the-deployment/index.html","title":"Follow a Pod from the API to a node"}
docs: "https://kubernetes.io/docs/concepts/scheduling-eviction/taint-and-toleration/"
---

## Mark a station as reserved

A **taint** marks a node with a rule that repels Pods. A **toleration** allows a Pod to pass a matching taint check.

This lab uses **NoSchedule**, which blocks new Pods that do not tolerate the taint. It does not evict existing Pods.

<!-- second-diagram -->

A toleration is permission, not a destination. To guide that Pod to a reserved group, add a separate placement rule.
