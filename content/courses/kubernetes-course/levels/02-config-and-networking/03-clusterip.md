---
objectives: ["Explain why a Service keeps a stable address.","Match a Service selector and port to its ready Pods."]
story: ["Cooks change stations between lunch and dinner. Guests still ask for a menu at the same counter.","The counter finds a cook who is ready. Guests do not need to learn a new station number each time."]
diagrams: [{"title":"One stable counter","description":"A ClusterIP Service gives clients inside the cluster a stable address.","steps":[{"icon":"container","label":"Client Pod","caption":"Ask for pizza-menu on Service port 8080."},{"icon":"network","label":"ClusterIP Service","caption":"The stable name selects Pods tagged app=pizza-menu."},{"icon":"pod","label":"Ready backend","caption":"The request reaches an app listening on port 80."}]},{"title":"The team can change under the counter","description":"A ready replacement joins the Service without changing its address.","steps":[{"icon":"pod","label":"Old Pod leaves","caption":"One Pod address goes away."},{"icon":"api","label":"EndpointSlice changes","caption":"The cluster updates the Service's list of ready destinations."},{"icon":"network","label":"Same counter","caption":"Clients keep using the same Service name and port."}]}]
mapping: ["service","cluster-ip","selector","target-port","endpoint-slice"]
lab_file: "assets/examples/kubernetes-course/networking/pizza-network.yaml"
lab: |
  ### Create the practice app and its Service
  
  This file sets up the `pizza-net` namespace, two NGINX Pods, and their shared Service. Each response includes the serving Pod's name.
  
  ```bash
  kubectl --context=pizza-lab apply -f pizza-network.yaml
  kubectl --context=pizza-lab -n pizza-net rollout status deployment/pizza-menu --timeout=180s
  ```
  
  ```bash
  kubectl --context=pizza-lab -n pizza-net get service pizza-menu
  kubectl --context=pizza-lab -n pizza-net get endpointslice -l kubernetes.io/service-name=pizza-menu
  ```
  
  Example output, shortened:
  
  ```text
  NAME         TYPE        CLUSTER-IP      PORT(S)
  pizza-menu   ClusterIP   10.96.120.101   8080/TCP
  
  NAME               PORTS   ENDPOINTS
  pizza-menu-j7qld   80      10.244.0.8,10.244.0.9
  ```
  
  ### Ask for a menu from inside the cluster
  
  ```bash
  kubectl --context=pizza-lab -n pizza-net run clusterip-client --image=busybox:1.37.0 --restart=Never -- sleep 600
  kubectl --context=pizza-lab -n pizza-net wait --for=condition=Ready pod/clusterip-client --timeout=180s
  kubectl --context=pizza-lab -n pizza-net exec clusterip-client -- wget -qO- http://pizza-menu:8080/menu
  ```
  
  `wget -qO-` writes the response body to the terminal. Use `8080`, the counter's port.
  
  ```text
  Pizza menu from pizza-menu-6fff897d69-4cstj
  ```
  
  The actual Pod name, IPs, and EndpointSlice name will differ.
  
  ### Clean up
  
  ```bash
  kubectl --context=pizza-lab -n pizza-net delete pod clusterip-client
  ```
  
  The shared file creates the namespace and app for this level. Keep them for the next lab. When finished with the level, remove the practice namespace with `kubectl --context=pizza-lab delete namespace pizza-net`. This removes the dedicated namespace and its contents.
mistakes: [{"title":"Requesting port 80 on the Service.","notice":"The client uses 8080. Port 80 is the destination inside the Pod."},{"title":"The Service has no ready endpoints.","notice":"Check the selector, Pod labels, and readiness. Incoming traffic needs a matching ready destination."}]
mnemonic: "Same counter, changing cooks."
rule: "Use the Service address so a Pod replacement does not change the client's destination."
recap: ["A ClusterIP Service is normally reached from inside the cluster.","The Service port is for clients, and the target port is for backends.","The EndpointSlice shows the destinations behind the Service."]
reference: {"url":"learning-paths/kubernetes-delivery/trace-a-request/index.html","title":"Trace a request through a Service"}
docs: "https://kubernetes.io/docs/concepts/services-networking/service/"
---

## Why do Pods need a counter?

A replacement Pod can have a new network address. A **Service** is a stable way to reach the right group of Pods.

A **ClusterIP** is the Service's virtual address inside the cluster. The client asks for the Service **port**. The **target port** is the port where the selected app listens.

<!-- second-diagram -->

The selector matches the Pod labels. A list of network destinations called an **EndpointSlice** records matching backends and their readiness.

### What breaks if a client uses one Pod address?

A new Pod can replace that one. The old address may no longer answer. The Service lets the client keep the same address.
