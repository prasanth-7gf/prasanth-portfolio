---
objectives: ["Choose which Pods and ports a NetworkPolicy affects.","Prove a labeled client is allowed while another client is blocked."]
story: ["The kitchen adds a rule for its staff door. A worker with a counter badge can pass.","The visitor and the worker can still find the restaurant. Only the worker gets through to the chosen station."]
diagrams: [{"title":"Read the rule from the protected Pod outward","description":"Select the menu Pods first, then describe an allowed source.","steps":[{"icon":"pod","label":"Protected Pods","caption":"Find Pods named by the selector app=pizza-menu."},{"icon":"api","label":"Allowed source","caption":"Match a client labeled role=counter-client in the same namespace."},{"icon":"network","label":"Allowed port","caption":"Allow incoming TCP traffic to the Pod on port 80."}]},{"title":"Run the same request from two places","description":"Compare the clients before and after applying the rule.","steps":[{"icon":"container","label":"Both reach the app","caption":"Check the baseline while the Pods are open."},{"icon":"api","label":"Apply the rule","caption":"The network plugin updates the connections it permits."},{"icon":"container","label":"Compare results","caption":"The counter client still succeeds. The visitor's new request fails."}]}]
mapping: ["network-policy","network-plugin","ingress-traffic","egress-traffic","selector"]
lab_files: ["assets/examples/kubernetes-course/networking/pizza-network.yaml","assets/examples/kubernetes-course/networking/pizza-policy.yaml"]
lab: |
  ### Start a cluster that can enforce the rule
  
  Use a separate profile with Calico. A **network plugin** sets up connections between Pods. It also needs to support policy enforcement for this lab.
  
  ```bash
  minikube start -p pizza-policy --driver=docker --cni=calico
  kubectl --context=pizza-policy apply -f pizza-network.yaml
  kubectl --context=pizza-policy -n pizza-net rollout status deployment/pizza-menu --timeout=180s
  ```
  
  ### Prove both requests work before policy
  
  ```bash
  kubectl --context=pizza-policy -n pizza-net run counter-client --labels=role=counter-client --image=busybox:1.37.0 --restart=Never -- sleep 600
  kubectl --context=pizza-policy -n pizza-net run visitor-client --labels=role=visitor --image=busybox:1.37.0 --restart=Never -- sleep 600
  kubectl --context=pizza-policy -n pizza-net wait --for=condition=Ready pod/counter-client pod/visitor-client --timeout=180s
  kubectl --context=pizza-policy -n pizza-net exec counter-client -- wget -T 4 -qO- http://pizza-menu:8080/menu
  kubectl --context=pizza-policy -n pizza-net exec visitor-client -- wget -T 4 -qO- http://pizza-menu:8080/menu
  ```
  
  Each command should print `Pizza menu from pizza-menu-...`. The Pod names can vary.
  
  ### Apply the rule and compare
  
  ```bash
  kubectl --context=pizza-policy apply -f pizza-policy.yaml
  kubectl --context=pizza-policy -n pizza-net exec counter-client -- wget -T 4 -qO- http://pizza-menu:8080/menu
  kubectl --context=pizza-policy -n pizza-net exec visitor-client -- wget -T 4 -qO- http://pizza-menu:8080/menu
  ```
  
  The counter client still gets the menu. The new visitor request should fail or time out after the policy has taken effect.
  
  ```text
  Pizza menu from pizza-menu-6fff897d69-4cstj
  wget: download timed out
  ```
  
  The error wording depends on the client and plugin. If both still work, wait a little and check you selected `pizza-policy`.
  
  ### Clean up
  
  If you created `pizza-policy` just for this lesson, remove its dedicated cluster with `minikube delete -p pizza-policy`. This also removes the app, clients, and policy.
  
  If you want to keep the practice cluster, delete the rule and the downloaded app, in that order:
  
  ```bash
  kubectl --context=pizza-policy delete -f pizza-policy.yaml
  kubectl --context=pizza-policy delete namespace pizza-net
  ```
  
  Deleting the dedicated namespace removes both client Pods.
mistakes: [{"title":"Assuming policy works as soon as the API accepts it.","notice":"Check the cluster networking plugin. It must enforce NetworkPolicy."},{"title":"Allowing Service port 8080 in this Pod rule.","notice":"The example protects the app's Pod port, which is TCP 80."},{"title":"Trying to match a browser URL in NetworkPolicy.","notice":"Kubernetes NetworkPolicy works with network peers and ports. An HTTP route matches web paths."}]
mnemonic: "Protect, permit, prove."
rule: "Select the Pods to protect, then allow only the needed connections."
recap: ["The policy selects menu Pods by label.","The rule allows only the tested client group on TCP 80.","Check enforcement by testing both an allowed and disallowed connection."]
reference: {"url":"learning-paths/kubernetes-roadmap/security/index.html","title":"Network boundaries and workload security"}
docs: "https://kubernetes.io/docs/concepts/services-networking/network-policies/"
---

## Why block a path when the address is public inside the cluster?

A client might find an app's address without needing access to it. A **NetworkPolicy** describes allowed connections for selected Pods.

**Ingress traffic** is traffic entering a Pod. **Egress traffic** leaves it. This rule affects only incoming connections to menu Pods.

<!-- second-diagram -->

Policies add allowed connections together. If another policy allows the visitor, this example does not override that allowance. Use the fresh cluster so the comparison stays clear.

A source `podSelector` without a namespace selector matches Pods in the policy's own namespace. This lesson uses `pizza-net` for both sides.

### What breaks without an allowed path?

A working name lookup can be followed by a timeout. Test a new connection from the real source instead of assuming the name or app is broken.
