---
objectives: ["Explain how a ReplicaSet keeps the requested number of matching Pods.","Delete one practice Pod and identify the replacement."]
story: ["The shift sheet calls for two order trays. One gets knocked off the counter.","The shift supervisor counts one tray, sees that two were requested, and sends out a fresh one."]
diagrams: [{"title":"Read the headcount sheet","description":"The ReplicaSet has a count, a matching rule, and a pattern for new Pods.","steps":[{"icon":"api","label":"Requested count","caption":"Ask for two matching Pods."},{"icon":"image","label":"Selector","caption":"Find the group tagged app=pizza-crew."},{"icon":"pod","label":"Pod template","caption":"Create each new tray from the same pattern."}]},{"title":"Replace one missing Pod","description":"The controller closes the gap after a Pod is removed.","steps":[{"icon":"pod","label":"Two Pods","caption":"The running count matches the requested count."},{"icon":"api","label":"One is deleted","caption":"The controller observes a shortfall."},{"icon":"pod","label":"A replacement starts","caption":"The new tray has its own name. The desired count remains two."}]}]
mapping: ["replicaset","replica","selector","pod-template","pod"]
lab: |
  ### Start two copies
  
  Download the file. The name under `spec.selector` must match the tag under `spec.template.metadata.labels`.
  
  ```yaml
  apiVersion: apps/v1
  kind: ReplicaSet
  metadata:
    name: pizza-crew
  spec:
    replicas: 2
    selector:
      matchLabels:
        app: pizza-crew
    template:
      metadata:
        labels:
          app: pizza-crew
      spec:
        containers:
          - name: pizza-web
            image: nginx:1.28-alpine
  ```
  
  `replicas` gives the requested count. `template` describes how to make another matching Pod.
  
  ```bash
  kubectl --context=pizza-lab -n default apply -f pizza-replicas.yaml
  kubectl --context=pizza-lab -n default wait "--for=jsonpath={.status.readyReplicas}=2" replicaset/pizza-crew --timeout=180s
  kubectl --context=pizza-lab -n default get pods -l app=pizza-crew
  ```
  
  ```text
  replicaset.apps/pizza-crew created
  replicaset.apps/pizza-crew condition met
  NAME               READY   STATUS    RESTARTS   AGE
  pizza-crew-b7z9q   1/1     Running   0          8s
  pizza-crew-t6f2n   1/1     Running   0          8s
  ```
  
  Your names will differ. Write both down.
  
  ### Watch a new tray appear
  
  Replace `POD_NAME` with one actual name from the list. Do not remove both Pods.
  
  ```bash
  kubectl --context=pizza-lab -n default delete pod POD_NAME
  kubectl --context=pizza-lab -n default wait "--for=jsonpath={.status.readyReplicas}=2" replicaset/pizza-crew --timeout=180s
  kubectl --context=pizza-lab -n default get pods -l app=pizza-crew
  ```
  
  The final count should return to two. One name should have changed. You may briefly see a Pod that is starting or terminating.
  
  ### Clean up
  
  ```bash
  kubectl --context=pizza-lab -n default delete -f pizza-replicas.yaml
  ```
  
  Expect `replicaset.apps "pizza-crew" deleted`. Removing it also removes the Pods it owns under normal deletion.
lab_file: "assets/examples/kubernetes-course/core-concepts/pizza-replicas.yaml"
mistakes: [{"title":"The API rejects the file.","notice":"Compare the selector with the template labels. The selector must match the template."},{"title":"Two controllers match the same group.","notice":"Choose a unique label set. Overlapping selectors can make ownership and troubleshooting confusing."}]
mnemonic: "Count, match, replace."
rule: "A ReplicaSet restores the count with a new Pod when a matching one goes away."
recap: ["A replica is one matching copy of the app.","A ReplicaSet uses a count, selector, and template.","A replacement Pod has its own identity."]
reference: {"url":"learning-paths/kubernetes-beginners/follow-the-deployment/index.html","title":"Watch Kubernetes replace a Pod"}
docs: "https://kubernetes.io/docs/concepts/workloads/controllers/replicaset/"
---

## Why write down the desired count?

A **replica** is one matching copy of your app. A **ReplicaSet** keeps the requested number of matching Pods present.

The **Pod template** is a pattern for new Pods. A selector identifies the matching group. The template carries the labels that fit that rule.

<!-- second-diagram -->

Even if a Pod disappears, the desired count stays the same. The controller creates a new Pod from the template.

### What breaks without someone counting?

A lone Pod deleted by mistake stays gone unless a controller replaces it. For real app updates, a Deployment usually manages the ReplicaSets for you.
