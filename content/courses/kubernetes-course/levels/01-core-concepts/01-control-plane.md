---
objectives: ["Explain which part accepts, stores, checks, and assigns orders.","Check the Kubernetes API from your practice cluster."]
story: ["The dinner rush starts. Someone has to take orders, record them, and pick a station for each tray.","If no one counts the trays, a missing order can stay missing. The management desk keeps that count."]
diagrams: [{"title":"Meet the management desk","description":"Four parts share the job of managing the cluster.","steps":[{"icon":"api","label":"API server","caption":"Accepts requests to read or change cluster resources."},{"icon":"api","label":"etcd","caption":"Keeps the saved records behind the API."},{"icon":"api","label":"Controllers","caption":"Compare the requested state with what is present."},{"icon":"node","label":"Scheduler","caption":"Chooses a suitable node for each Pod that needs one."}]},{"title":"Follow a new order","description":"Watch a request become a Pod assigned to a station.","steps":[{"icon":"api","label":"Submit","caption":"A command sends the requested resource to the API."},{"icon":"api","label":"Record","caption":"The API checks and saves the request."},{"icon":"api","label":"Reconcile","caption":"A controller creates a missing Pod when a managed app asks for one."},{"icon":"node","label":"Assign","caption":"The scheduler records where that Pod should run."}]}]
mapping: ["control-plane","api-server","etcd","controller-manager","scheduler"]
lab: |
  ### Inspect your practice cluster
  
  Start the named Minikube profile from Level 0. Docker must be running.
  
  ```bash
  minikube start -p pizza-lab --driver=docker
  ```
  
  Read the API server's readiness check. Then list the machines and system Pods.
  
  ```bash
  kubectl --context=pizza-lab get --raw=/readyz
  kubectl --context=pizza-lab get nodes
  kubectl --context=pizza-lab -n kube-system get pods
  ```
  
  `--raw` reads a specific API path. `get nodes` lists records for the machines. `-n kube-system` selects the named group for system components.
  
  ```text
  ok
  
  NAME        STATUS   ROLES           AGE   VERSION
  pizza-lab   Ready    control-plane   8m    v1.35.0
  
  NAME                                 READY   STATUS
  etcd-pizza-lab                       1/1     Running
  kube-apiserver-pizza-lab             1/1     Running
  kube-controller-manager-pizza-lab    1/1     Running
  kube-scheduler-pizza-lab             1/1     Running
  ```
  
  This output is shortened. Names and versions can differ. On a normal Minikube setup, look for the four management parts that you just learned.
  
  ### Clean up
  
  These commands only read information. Leave the practice cluster running for the next lesson.
mistakes: [{"title":"The API cannot be reached.","notice":"Start the pizza-lab profile and verify that --context=pizza-lab is present."},{"title":"An application is still unavailable even though /readyz says ok.","notice":"That check covers the API server. Inspect the app's Pods or test the app's own endpoint."}]
mnemonic: "Ask, record, count, place."
rule: "The desk manages orders. A node runs the work."
recap: ["The API server handles cluster requests and etcd stores the records.","Controllers try to match the requested state.","The scheduler picks a node for a Pod that needs one."]
reference: {"url":"learning-paths/kubernetes-beginners/follow-the-deployment/index.html","title":"Follow a Kubernetes request"}
docs: "https://kubernetes.io/docs/concepts/overview/components/"
---

## Why have a management desk?

A **control plane** is the group of programs that keep track of the cluster and make decisions. Think of it as the restaurant's management desk.

The **API server** is the order window. It accepts requests and saves cluster records in **etcd**, the record book.

The **controller manager** runs several controllers. A controller checks the state it sees against the state you asked for. It then asks the API to make needed changes.

<!-- second-diagram -->

The **scheduler** chooses a suitable machine for a Pod that has no assignment. It records that choice. The assigned machine's agent then starts the containers.

### What breaks if the desk stops taking orders?

Work already running can keep going for a time. New orders and recovery actions that need the API may stop until the desk works again.
