---
objectives: ["Tell the node agent, container runtime, and network components apart.","Find which local node runs a Pod and which runtime it reports."]
story: ["A station gets an order tray from the desk. The station supervisor tells a cook to open the packed kit.","The supervisor also tells the desk whether the work started. A set of routes helps requests reach the right counter."]
diagrams: [{"title":"How work starts at a station","description":"The node receives an assignment and starts the Pod's containers.","steps":[{"icon":"pod","label":"Assigned Pod","caption":"The desk records which machine will take the tray."},{"icon":"node","label":"Kubelet","caption":"The node's agent sees the instruction and asks its runtime for containers."},{"icon":"container","label":"Container runtime","caption":"The node's runtime pulls the image if needed and starts the app."},{"icon":"api","label":"Report status","caption":"The kubelet reports Pod and node status through the API."}]},{"title":"Two parts of the traffic route","description":"The node's network tools deliver requests to the app.","steps":[{"icon":"network","label":"Service address","caption":"A client asks for a stable address."},{"icon":"api","label":"Service traffic rules","caption":"kube-proxy or a replacement helps direct Service traffic."},{"icon":"pod","label":"Pod network","caption":"A separate network plugin gives Pods network access. The app listens on a port."}]}]
mapping: ["node","kubelet","container-runtime","kube-proxy","network-plugin"]
lab: |
  ### Find the local runtime
  
  Use your running `pizza-lab` profile from Level 0. Print only the node name and the software that runs containers.
  
  ```bash
  kubectl --context=pizza-lab get nodes -o "custom-columns=NODE:.metadata.name,RUNTIME:.status.nodeInfo.containerRuntimeVersion"
  ```
  
  `-o custom-columns` lets you choose the fields to display.
  
  ```text
  NODE        RUNTIME
  pizza-lab   docker://27.x.y
  ```
  
  The runtime and version are examples. Your node may report another runtime, such as containerd.
  
  ### Put one tray on a station
  
  ```bash
  kubectl --context=pizza-lab -n default run worker-tray --image=nginx:1.28-alpine
  kubectl --context=pizza-lab -n default wait --for=condition=Ready pod/worker-tray --timeout=180s
  kubectl --context=pizza-lab -n default get pod worker-tray -o wide
  ```
  
  `run` creates the Pod. `wait` checks readiness. `-o wide` adds details including the node name.
  
  ```text
  NAME          READY   STATUS    RESTARTS   AGE   IP           NODE
  worker-tray   1/1     Running   0          10s   10.244.0.8   pizza-lab
  ```
  
  The age and address can differ. The `NODE` column tells you where your tray landed. Use `kubectl --context=pizza-lab -n default describe pod worker-tray` to inspect its Events.
  
  ### Clean up
  
  ```bash
  kubectl --context=pizza-lab -n default delete pod worker-tray
  ```
  
  Expect `pod "worker-tray" deleted`. Keep the local cluster.
mistakes: [{"title":"Assuming every node has Docker as its runtime.","notice":"Read the reported runtime. How Minikube hosts a node and how that node runs its Pods are separate choices."},{"title":"Looking for every network task in kube-proxy.","notice":"It helps implement Services. The Pod network is set up by a network plugin, and some platforms replace kube-proxy."}]
mnemonic: "Assign, start, report."
rule: "The kubelet looks after Pods assigned to its own node."
recap: ["A node is a machine where workloads can run.","The kubelet asks the runtime to run the requested containers.","Network tools get traffic to the app, and different parts do different jobs."]
reference: {"url":"learning-paths/kubernetes-roadmap/networking/index.html","title":"Follow Kubernetes networking"}
docs: "https://kubernetes.io/docs/concepts/architecture/nodes/"
---

## Why does each station need a supervisor?

Once a tray has a station, someone there must get it running. The **kubelet** is the program that looks after work assigned to a node.

The software that starts and stops containers is the **container runtime**. The kubelet asks that runtime to run what the Pod needs.

<!-- second-diagram -->

A stable address for an app is a **Service**. On many clusters, **kube-proxy** sets up rules for reaching Service backends. A **network plugin** sets up the network between Pods and nodes. Some plugins also implement Service routing.

### What breaks at a station that cannot work?

The Pod may never start or may stop serving. Check the node column and its state before assuming the app code failed.
