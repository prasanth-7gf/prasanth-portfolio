---
objectives: ["Compare a port on a node with an address supplied by a load balancer.","Expose the local app without changing any Pod ports."]
story: ["A friend outside the restaurant needs a way to order. One option is a numbered door on the building.","Another option is a front desk that sends visitors to a working building. Both can lead to the same kitchen."]
diagrams: [{"title":"NodePort: go through a node","description":"The same assigned port can receive traffic on reachable nodes.","steps":[{"icon":"network","label":"Outside client","caption":"Connect to a reachable node address and the assigned NodePort."},{"icon":"node","label":"Node port","caption":"Kubernetes accepts the request on the node's port."},{"icon":"pod","label":"Ready app Pod","caption":"The Service sends traffic to the app's target port."}]},{"title":"LoadBalancer: ask a platform for an entry address","description":"The hosted or local platform must provide the front desk.","steps":[{"icon":"network","label":"Client","caption":"Use the address or hostname assigned by the platform."},{"icon":"api","label":"Load balancer","caption":"The implementation sends inbound traffic toward the Service's backends."},{"icon":"pod","label":"Ready app Pod","caption":"The same menu app answers. The app's port stays 80."}]}]
mapping: ["node-port","load-balancer","service","target-port"]
lab_files: ["assets/examples/kubernetes-course/networking/pizza-network.yaml","assets/examples/kubernetes-course/networking/pizza-exposure.yaml"]
lab: |
  ### Compare the two Services
  
  ```bash
  kubectl --context=pizza-lab apply -f pizza-network.yaml
  kubectl --context=pizza-lab -n pizza-net rollout status deployment/pizza-menu --timeout=180s
  kubectl --context=pizza-lab apply -f pizza-exposure.yaml
  kubectl --context=pizza-lab -n pizza-net get service pizza-node pizza-loadbalancer
  ```
  
  ```text
  NAME                 TYPE           EXTERNAL-IP   PORT(S)
  pizza-node           NodePort       <none>        8080:31xxx/TCP
  pizza-loadbalancer   LoadBalancer   <pending>     8080:32xxx/TCP
  ```
  
  The allocated ports differ. `8080:31xxx` shows the Service port first and the NodePort second. A LoadBalancer can be pending until an implementation provides an address.
  
  ### Open the node door
  
  ```bash
  minikube -p pizza-lab service pizza-node -n pizza-net --url
  ```
  
  Open the printed URL with `/menu` added at the end. If Minikube opens a local tunnel, keep that terminal open while you use the URL.
  
  ```text
  Pizza menu from pizza-menu-6fff897d69-4cstj
  ```
  
  ### Optional: try the load balancer on Minikube
  
  Run `minikube -p pizza-lab tunnel` in another terminal. Get the LoadBalancer Service again after it has an address. On platforms where the assigned address is reachable, open it on port 8080 with `/menu`.
  
  The tunnel may ask for local privileges. Some platforms show a loopback address. If it cannot provide a reachable address, keep the NodePort route for this lesson.
  
  ### Clean up
  
  Stop any tunnels with Ctrl+C. Remove the two exposure Services:
  
  ```bash
  kubectl --context=pizza-lab delete -f pizza-exposure.yaml
  ```
  
  The shared file creates the namespace and app for this level. Keep them for the next lab. When finished with the level, remove the practice namespace with `kubectl --context=pizza-lab delete namespace pizza-net`. This removes the dedicated namespace and its contents.
mistakes: [{"title":"Using the wrong port on the node.","notice":"Read the assigned NodePort or use minikube service --url. The Service port and app port are separate numbers."},{"title":"Expecting a LoadBalancer address on every cluster.","notice":"Check EXTERNAL-IP and whether a load balancer provider or local tunnel is present."}]
mnemonic: "Node door or front desk."
rule: "Use NodePort through a reachable node. Use LoadBalancer when the platform can provide an entry address."
recap: ["NodePort opens a Service port on the nodes at an allocated port number.","LoadBalancer requests an address from an implementation.","Both Services can send requests to the same unchanged Pods."]
reference: {"url":"learning-paths/kubernetes-roadmap/networking/index.html","title":"Kubernetes networking and Service types"}
docs: "https://kubernetes.io/docs/concepts/services-networking/service/#publishing-services-service-types"
---

## Why have two entrances?

A **NodePort** is a Service type that makes a port available on cluster nodes. A caller needs a reachable node address and the allocated port.

A **LoadBalancer** Service asks the platform for an entry address. The way it routes traffic depends on the implementation. Some use node ports. Others can send directly to backends.

<!-- second-diagram -->

On a laptop, Minikube can help create or tunnel to a local route. That does not publish your app to the internet.

### What breaks without a reachable entrance?

The Pods can be healthy inside the cluster while the outside caller has no route. First find out which entrance the caller can reach.
