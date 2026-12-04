---
objectives: ["Explain how DNS turns a Service name into an address.","Look up the same Service from two namespaces."]
story: ["A visitor knows the menu counter by name. They use the restaurant directory to find it.","If another building has a counter with the same name, the visitor needs to include the building name."]
diagrams: [{"title":"Look up the counter","description":"DNS gives callers a way to find a Service by name.","steps":[{"icon":"container","label":"Client Pod","caption":"Ask its resolver for pizza-menu."},{"icon":"api","label":"Cluster DNS","caption":"Look up the Service in the Pod's naming context."},{"icon":"network","label":"Service address","caption":"Use the returned address to make the request."}]},{"title":"Add the namespace to disambiguate","description":"Write more of the name when a caller is in another namespace.","steps":[{"icon":"api","label":"pizza-menu","caption":"This short name normally looks first in the caller's namespace."},{"icon":"api","label":"pizza-menu.pizza-net","caption":"The namespace identifies the intended Service."},{"icon":"network","label":"Full cluster name","caption":"pizza-menu.pizza-net.svc.cluster.local also includes the lab's domain."}]}]
mapping: ["dns","coredns","namespace","service"]
lab_file: "assets/examples/kubernetes-course/networking/pizza-network.yaml"
lab: |
  ### Look up the name from the app's namespace
  
  ```bash
  kubectl --context=pizza-lab apply -f pizza-network.yaml
  kubectl --context=pizza-lab -n pizza-net rollout status deployment/pizza-menu --timeout=180s
  kubectl --context=pizza-lab -n pizza-net run dns-here --image=busybox:1.37.0 --restart=Never -- sleep 600
  kubectl --context=pizza-lab -n pizza-net wait --for=condition=Ready pod/dns-here --timeout=180s
  kubectl --context=pizza-lab -n pizza-net exec dns-here -- nslookup pizza-menu
  ```
  
  `nslookup` asks the name directory to find an address. Its output may show DNS server details first.
  
  ```text
  Name:   pizza-menu.pizza-net.svc.cluster.local
  Address: 10.96.120.101
  ```
  
  Expect the ClusterIP of the Service, not the address of one Pod.
  
  ### Ask from outside the namespace
  
  ```bash
  kubectl --context=pizza-lab -n default run dns-away --image=busybox:1.37.0 --restart=Never -- sleep 600
  kubectl --context=pizza-lab -n default wait --for=condition=Ready pod/dns-away --timeout=180s
  kubectl --context=pizza-lab -n default exec dns-away -- nslookup pizza-menu.pizza-net.svc.cluster.local
  kubectl --context=pizza-lab -n default exec dns-away -- wget -qO- http://pizza-menu.pizza-net:8080/menu
  ```
  
  The full lookup should return the same Service IP. The last command asks for the menu using the namespace-qualified name. Expect `Pizza menu from pizza-menu-...`.
  
  `cluster.local` is Minikube's normal domain. For a different setup, check the domain in the Pod's `/etc/resolv.conf`.
  
  ### Clean up
  
  ```bash
  kubectl --context=pizza-lab -n pizza-net delete pod dns-here
  kubectl --context=pizza-lab -n default delete pod dns-away
  ```
  
  The shared file creates the namespace and app for this level. Keep them for the next lab. When finished with the level, remove the practice namespace with `kubectl --context=pizza-lab delete namespace pizza-net`. This removes the dedicated namespace and its contents.
mistakes: [{"title":"The short name cannot be found from another namespace.","notice":"Add the Service namespace or use the full Service DNS name."},{"title":"Confusing a successful lookup with a successful request.","notice":"DNS found an address. If HTTP still fails, check the port, ready backends, and network rules."}]
mnemonic: "Name, shelf, address."
rule: "Use the short name on the same shelf. Add the namespace from another shelf."
recap: ["DNS converts names into network addresses.","A normal Service DNS name points to its ClusterIP.","Cross-namespace calls should identify the target namespace."]
reference: {"url":"learning-paths/kubernetes-roadmap/networking/index.html","title":"Cluster DNS and request routing"}
docs: "https://kubernetes.io/docs/concepts/services-networking/dns-pod-service/"
---

## Why use names instead of numbers?

A name is easier to remember than an address. The system that translates a name into an address is **DNS**. Most clusters run a DNS service such as **CoreDNS**.

Pods get name search rules. The short name `pizza-menu` normally looks in the caller's namespace first. Add `.pizza-net` to identify the target namespace.

<!-- second-diagram -->

A simple lookup shows the Service IP. A later network request still has to reach the address and its port.

### What breaks when callers leave out the namespace?

A caller on another shelf may get no answer or reach a Service with the same name on that shelf. Include the namespace when the caller and Service live apart.
