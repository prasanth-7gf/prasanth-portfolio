---
objectives: ["Explain why many Kubernetes names have a namespace.","Create the same Pod name in two practice groups and query each group."]
story: ["Two teams want an order named lunch-tray. Each team puts that order on a different labeled shelf.","The desk needs the shelf name as well as the tray name to fetch the right order."]
diagrams: [{"title":"The same tray name in two shelves","description":"Namespaces give many objects their own naming area.","steps":[{"icon":"api","label":"pizza-team-a","caption":"This namespace has a Pod named lunch-tray."},{"icon":"pod","label":"lunch-tray","caption":"A lookup goes to the namespace on the order slip."},{"icon":"api","label":"pizza-team-b","caption":"A separate namespace can hold its own lunch-tray."}]},{"title":"Choose the right scope","description":"Some objects belong to a namespace, while others belong to the whole cluster.","steps":[{"icon":"api","label":"Check the kind","caption":"Find whether the resource is namespaced."},{"icon":"pod","label":"Pod","caption":"Use -n for a Pod in a specific namespace."},{"icon":"node","label":"Node","caption":"Look for nodes at cluster scope."}]}]
mapping: ["namespace","pod","node","context"]
lab: |
  ### Create two practice shelves
  
  Use the `pizza-lab` cluster. Only use these names in your local course cluster.
  
  ```bash
  kubectl --context=pizza-lab create namespace pizza-team-a
  kubectl --context=pizza-lab create namespace pizza-team-b
  kubectl --context=pizza-lab -n pizza-team-a run lunch-tray --image=nginx:1.28-alpine
  kubectl --context=pizza-lab -n pizza-team-b run lunch-tray --image=nginx:1.28-alpine
  ```
  
  Both runs can succeed because they name different namespaces.
  
  ```text
  namespace/pizza-team-a created
  namespace/pizza-team-b created
  pod/lunch-tray created
  pod/lunch-tray created
  ```
  
  ### Compare the two objects
  
  ```bash
  kubectl --context=pizza-lab -n pizza-team-a get pod lunch-tray
  kubectl --context=pizza-lab -n pizza-team-b get pod lunch-tray
  kubectl --context=pizza-lab get pods -A --field-selector=metadata.name=lunch-tray
  ```
  
  `-n` chooses a single namespace. `-A` asks for all namespaces. The field selector narrows the last result by name.
  
  ```text
  NAMESPACE      NAME         READY   STATUS    RESTARTS   AGE
  pizza-team-a   lunch-tray   1/1     Running   0          10s
  pizza-team-b   lunch-tray   1/1     Running   0          10s
  ```
  
  You may first see the Pods starting. The namespace column tells you which is which.
  
  ### Clean up
  
  Delete only the two practice namespaces created above. Deleting a namespace also deletes namespaced resources inside it.
  
  ```bash
  kubectl --context=pizza-lab delete namespace pizza-team-a pizza-team-b
  ```
  
  Expect one deleted message per namespace.
mistakes: [{"title":"Looking in default for a different team's Pod.","notice":"Use -n with the intended namespace, or list with -A."},{"title":"Treating every namespace as a sealed network.","notice":"Namespaces give names an area. Access and traffic need separate rules such as RBAC and NetworkPolicy."}]
mnemonic: "Cluster, shelf, tray."
rule: "For a namespaced object, name the cluster, namespace, and resource."
recap: ["A namespace groups many Kubernetes objects and scopes their names.","Pods are namespaced. Nodes are cluster scoped.","Permissions and network rules are separate from the name scope."]
reference: {"url":"learning-paths/kubernetes-beginners/meet-the-cluster/index.html","title":"Read the cluster and namespace diagram"}
docs: "https://kubernetes.io/docs/concepts/overview/working-with-objects/namespaces/"
---

## Why name the shelf?

A **namespace** gives many kinds of Kubernetes objects a naming area. You can use the same Pod name on two shelves because the shelf names differ.

Namespaces are useful for a team's resources. They do not automatically block network traffic or give a team private access.

<!-- second-diagram -->

A thing that belongs to the whole cluster is **cluster scoped**. Nodes are cluster scoped. Pods are **namespaced** and belong on a named shelf.

### What breaks if you leave the shelf name out?

The desk looks on its default shelf. You may miss the right tray or change an object from another task.
