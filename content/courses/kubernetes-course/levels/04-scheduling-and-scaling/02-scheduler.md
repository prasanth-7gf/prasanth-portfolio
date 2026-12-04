---
objectives: ["Compare a hard placement rule with a preference.","Diagnose a missing node label and then place the waiting Pod."]
story: ["One order must use the brick oven. Another would be nicer there, but can use any oven.","The manager first removes stations that cannot meet the hard rule. Then the manager ranks the stations left."]
diagrams: [{"title":"Filter, then rank","description":"The scheduler narrows down nodes before it chooses one.","steps":[{"icon":"pod","label":"Pod rules","caption":"Read the required and preferred placement rules."},{"icon":"node","label":"Filter","caption":"Remove nodes that fail hard constraints."},{"icon":"api","label":"Score and bind","caption":"Rank feasible nodes and record the selected node."}]},{"title":"Required and preferred are different","description":"See what happens before a brick oven label appears.","steps":[{"icon":"pod","label":"Hard rule","caption":"The required Pod waits until a node matches."},{"icon":"pod","label":"Preference","caption":"The preferred Pod can still use a feasible node."},{"icon":"node","label":"Add the node label","caption":"The hard rule can now match."}]}]
mapping: ["scheduler","node-selector","node-affinity","label"]
lab_file: "assets/examples/kubernetes-course/scaling/pizza-node-affinity.yaml"
lab: |
  ### Compare the placement rules
  
  Use the local `pizza-lab` profile. First check that the lab label is empty on all nodes.
  
  ```bash
  kubectl --context=pizza-lab get nodes -L course.pizza/oven
  kubectl --context=pizza-lab -n default apply -f pizza-node-affinity.yaml
  kubectl --context=pizza-lab -n default wait --for=condition=Ready pod/pizza-oven-preferred --timeout=180s
  kubectl --context=pizza-lab -n default get pods pizza-oven-required pizza-oven-preferred -o wide
  kubectl --context=pizza-lab -n default describe pod pizza-oven-required
  ```
  
  Expect `pizza-oven-required` to stay Pending until a node matches. Look for a node affinity or selector mismatch event.
  
  ### Add the missing label
  
  Use the actual local node name in place of `NODE_NAME`. If the label was already set before the lab, use a fresh profile for this exercise.
  
  ```bash
  kubectl --context=pizza-lab label node NODE_NAME course.pizza/oven=brick
  kubectl --context=pizza-lab -n default wait --for=condition=Ready pod/pizza-oven-required --timeout=180s
  kubectl --context=pizza-lab -n default get pod pizza-oven-required -o wide
  ```
  
  The required Pod should become Ready. The NODE column names its matching node.
  
  ### Clean up
  
  ```bash
  kubectl --context=pizza-lab -n default delete -f pizza-node-affinity.yaml
  kubectl --context=pizza-lab label node NODE_NAME course.pizza/oven-
  ```
  
  Remove only the label you added for this lab.
mistakes: [{"title":"Using a preference as a hard requirement.","notice":"A preferred rule can still select a feasible node without the preferred label."},{"title":"Assuming a label change moves every running Pod.","notice":"The IgnoredDuringExecution rule means this change alone does not force an eviction of a running Pod."}]
mnemonic: "Required filters. Preferred scores."
rule: "Use a hard rule only when the app truly cannot run elsewhere."
recap: ["A nodeSelector or required affinity can restrict eligible nodes.","Preferred affinity influences ranking.","Check node labels and scheduling events before changing the rules."]
reference: {"url":"learning-paths/kubernetes-beginners/follow-the-deployment/index.html","title":"Follow a Pod from the API to a node"}
docs: "https://kubernetes.io/docs/concepts/scheduling-eviction/assign-pod-node/"
---

## Pick a station by its features

A **node selector** uses labels to require a specific kind of node. **Node affinity** expresses placement rules with choices such as `In` and with separate required and preferred forms.

The **scheduler** checks hard constraints first. If no node fits, the Pod waits. If several fit, preferences help influence the score.

<!-- second-diagram -->

A required rule applies at scheduling time. `IgnoredDuringExecution` means the scheduler does not evict the Pod just because the node's label later changes.
