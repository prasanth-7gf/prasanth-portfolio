---
objectives: ["Explain how both APIs send a web path to a Service.","Compare a built-in Ingress rule with a Gateway and HTTPRoute."]
story: ["The restaurant adds a front door. People asking for the menu should go to the menu counter.","The door needs a worker who reads the routing instructions. A sign alone cannot send a visitor anywhere."]
diagrams: [{"title":"Ingress: one door rule","description":"An Ingress controller reads web routes and configures a proxy.","steps":[{"icon":"network","label":"Browser /menu","caption":"Ask for a known path."},{"icon":"api","label":"Ingress rule","caption":"Match /menu and name the menu Service."},{"icon":"network","label":"Controller's proxy","caption":"The configured proxy directs traffic toward the menu backend."}]},{"title":"Gateway API: door and route separated","description":"A GatewayClass names a compatible implementation.","steps":[{"icon":"api","label":"GatewayClass","caption":"Choose the controller that understands the resource."},{"icon":"network","label":"Gateway","caption":"Define a listener, the door that accepts connections."},{"icon":"api","label":"HTTPRoute","caption":"Attach /menu to that listener and point it at the Service."},{"icon":"pod","label":"Backend","caption":"The app receives requests that match the route."}]}]
mapping: ["ingress","ingress-controller","gateway","httproute","listener","service"]
lab_files: ["assets/examples/kubernetes-course/networking/pizza-network.yaml","assets/examples/kubernetes-course/networking/pizza-ingress.yaml","assets/examples/kubernetes-course/networking/pizza-gateway.yaml"]
lab: |
  ### Read and validate the Ingress rule
  
  ```bash
  kubectl --context=pizza-lab apply -f pizza-network.yaml
  kubectl --context=pizza-lab -n pizza-net rollout status deployment/pizza-menu --timeout=180s
  kubectl --context=pizza-lab apply --dry-run=server -f pizza-ingress.yaml
  ```
  
  A server dry run asks the API to validate your request without saving it. This comparison file uses `example-ingress`, a placeholder class. It does not start a controller.
  
  ```text
  ingress.networking.k8s.io/pizza-ingress created (server dry run)
  ```
  
  Open both routing files. Each sends `/menu` to Service `pizza-menu` on port 8080. In the Gateway file, `parentRefs` attaches the route to the named listener's Gateway.
  
  ### Try the Gateway route on a disposable cluster
  
  Install [Helm](https://helm.sh/docs/intro/install/), the tool used here to install controller software. Use this separate profile so the main lab stays untouched. The version choices match the [Envoy Gateway v1.7 quickstart](https://gateway.envoyproxy.io/v1.7/tasks/quickstart/).
  
  ```bash
  minikube start -p pizza-gateway --driver=docker --kubernetes-version=v1.35.0
  helm --kube-context=pizza-gateway upgrade --install eg oci://docker.io/envoyproxy/gateway-helm --version v1.7.5 -n envoy-gateway-system --create-namespace
  kubectl --context=pizza-gateway -n envoy-gateway-system wait --for=condition=Available deployment/envoy-gateway --timeout=300s
  ```
  
  ```bash
  kubectl --context=pizza-gateway apply -f pizza-network.yaml
  kubectl --context=pizza-gateway -n pizza-net rollout status deployment/pizza-menu --timeout=180s
  kubectl --context=pizza-gateway apply -f pizza-gateway.yaml
  kubectl --context=pizza-gateway -n pizza-net describe httproute pizza-menu
  ```
  
  Look for `Accepted: True` and `ResolvedRefs: True` in the route conditions. The controller can take time to update them.
  
  ```bash
  kubectl --context=pizza-gateway -n envoy-gateway-system get svc -l "gateway.envoyproxy.io/owning-gateway-namespace=pizza-net,gateway.envoyproxy.io/owning-gateway-name=pizza-gateway"
  ```
  
  Find the generated proxy Service name. Replace `ENVOY_SERVICE` below with that name. Wait for its proxy to start before forwarding.
  
  ```bash
  kubectl --context=pizza-gateway -n envoy-gateway-system port-forward service/ENVOY_SERVICE 9080:80
  ```
  
  Open [http://127.0.0.1:9080/menu](http://127.0.0.1:9080/menu). This temporary connection goes to the **gateway proxy**, which still routes the HTTP request. The proxy Service's external IP can stay pending in this local test.
  
  ```text
  Pizza menu from pizza-menu-6fff897d69-4cstj
  ```
  
  ### Clean up
  
  Stop the port forward with Ctrl+C. If you created the dedicated `pizza-gateway` profile for this lab, remove it with `minikube delete -p pizza-gateway`. Do not use that command on the main `pizza-lab` profile.
  
  The shared file creates the namespace and app for this level. Keep them for the next lab. When finished with the level, remove the practice namespace with `kubectl --context=pizza-lab delete namespace pizza-net`. This removes the dedicated namespace and its contents.
mistakes: [{"title":"Creating routing YAML without a controller.","notice":"Check that the class belongs to an installed controller. The server dry run only validates the Ingress."},{"title":"Pointing the route to app port 80.","notice":"The route's backend refers to the Service port, which is 8080. The Service then targets the app port."}]
mnemonic: "Door, route, counter."
rule: "A controller makes the door work. A route connects a host or path to a Service."
recap: ["Ingress describes HTTP routes and needs a compatible controller.","Gateway API gives separate resources to the listener and route.","The backend reference uses the Service port."]
reference: {"url":"learning-paths/kubernetes-roadmap/networking/index.html","title":"Ingress, Gateway API, and networking"}
docs: "https://gateway-api.sigs.k8s.io/reference/api-types/httproute/"
---

## Why put a front door in front of the app?

A browser can use one entry address for several pages. The door sends each page request toward the right Service.

An **Ingress** describes those HTTP routes. An **Ingress controller** is software that reads those rules and configures the traffic handler. That handler is often a **proxy**, a program that receives a request and forwards it.

<!-- second-diagram -->

**Gateway API** puts the door and route into separate resources. A **GatewayClass** names the implementation. A **Gateway** describes a listener. A **listener** accepts traffic at a protocol and port. An **HTTPRoute** matches web requests and names a backend.

### What breaks when the door rules are missing?

The app can be ready behind its Service. Requests at the front door still fail when there is no matching route or no controller.
