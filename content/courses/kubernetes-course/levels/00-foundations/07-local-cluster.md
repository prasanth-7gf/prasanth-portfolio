---
objectives: ["Start a separate Kubernetes cluster on your computer.","Use kubectl to choose the right cluster and check that a Pod runs."]
story: ["You want to practice a busy dinner shift without touching the restaurant where customers eat. Open a small practice kitchen instead.","A separate name on its door helps you send your test orders to the right counter."]
diagrams: [{"title":"A restaurant on your own computer","description":"Minikube creates a practice cluster inside your local environment.","steps":[{"icon":"node","label":"Your computer","caption":"Docker provides a way to run a local Linux environment."},{"icon":"api","label":"Minikube","caption":"Starts a named local Kubernetes cluster."},{"icon":"node","label":"pizza-lab","caption":"The cluster has a node. Kubernetes can place a Pod there."}]},{"title":"Check the address before you send the order","description":"Tell kubectl exactly where each lab request goes.","steps":[{"icon":"api","label":"kubectl","caption":"Your terminal command sends a request."},{"icon":"node","label":"pizza-lab context","caption":"The context selects the connection for the local cluster."},{"icon":"pod","label":"Named Pod","caption":"The API records the request. The cluster starts the Pod and reports its status."}]}]
mapping: ["cluster","node","context","kubectl","pod"]
lab_file: "assets/examples/kubernetes-course/foundations/pizza-foundations.yaml"
lab: |
  ### 1. Install and start the local tools
  
  Install [Docker](https://docs.docker.com/get-docker/), [Minikube](https://minikube.sigs.k8s.io/docs/start/), and [kubectl](https://kubernetes.io/docs/tasks/tools/). Start Docker. On Windows, use Linux containers.
  
  Check the tool commands in your terminal:
  
  ```bash
  docker version
  minikube version
  kubectl version --client
  ```
  
  Look for Docker’s **Client** and **Server** sections, plus a Minikube and kubectl client version. If something is missing, install it using the link above and reopen the terminal.
  
  ### 2. Open the named practice restaurant
  
  Run the commands on your own computer. First startup needs internet access to download images.
  
  ```bash
  minikube start -p pizza-lab --driver=docker
  kubectl --context=pizza-lab get nodes
  kubectl --context=pizza-lab -n default get pods
  ```
  
  `-p pizza-lab` names a Minikube profile. The second line checks the node in that cluster. The third checks for Pods in the default namespace.
  
  A **namespace** groups many Kubernetes resources. This lesson uses the area named `default`.
  
  Example output from a fresh profile:
  
  ```text
  NAME        STATUS   ROLES           AGE   VERSION
  pizza-lab   Ready    control-plane   48s   v1.35.0
  No resources found in default namespace.
  ```
  
  You may see a different version or existing lab Pods if you used the sample lesson first.
  
  ### 3. Send the YAML you read in the previous lesson
  
  Download the file above and open the folder that holds it.
  
  ```bash
  kubectl --context=pizza-lab -n default apply -f pizza-foundations.yaml
  kubectl --context=pizza-lab -n default wait --for=condition=Ready pod/pizza-foundations --timeout=180s
  kubectl --context=pizza-lab -n default get pod pizza-foundations
  ```
  
  `apply` sends the manifest. `wait` waits for the app to be ready. `get` reads the result.
  
  ```text
  pod/pizza-foundations created
  pod/pizza-foundations condition met
  NAME                READY   STATUS    RESTARTS   AGE
  pizza-foundations   1/1     Running   0          12s
  ```
  
  Your age can differ. The node name in the earlier step and the Pod name here are two different things.
  
  ### Clean up
  
  ```bash
  kubectl --context=pizza-lab -n default delete -f pizza-foundations.yaml
  ```
  
  Expect `pod "pizza-foundations" deleted`. Keep the local cluster for Level 1, or pause it with `minikube stop -p pizza-lab`. A later `minikube start -p pizza-lab --driver=docker` starts it again.
mistakes: [{"title":"The Docker driver cannot start.","notice":"Check docker version for a Server section and use Linux containers. The official Minikube driver guide lists platform-specific requirements."},{"title":"kubectl reports an unknown context.","notice":"Wait for minikube start to finish. Run kubectl config get-contexts and check that pizza-lab appears."},{"title":"The Pod stays unready.","notice":"Run kubectl --context=pizza-lab -n default describe pod pizza-foundations and read Events. A slow or blocked image pull is one possible cause."}]
mnemonic: "Start, target, check."
rule: "Name your practice context on every command that changes it."
recap: ["Minikube creates a local Kubernetes cluster.","kubectl sends requests using a named context.","A Ready node can host Pods, and a Ready Pod can serve its work."]
reference: {"url":"learning-paths/kubernetes-beginners/deploy-nginx/index.html","title":"Deploy NGINX on a local cluster"}
docs: "https://minikube.sigs.k8s.io/docs/reference/drivers/docker/"
---

## Why use a local practice cluster?

A **cluster** is the machines and management tools that run your apps. A **node** is a machine in that cluster. A local cluster gives you a place to practice on your own computer.

**Minikube** creates and starts that practice cluster. The Docker **driver** is the method Minikube uses to run its local environment.

<!-- second-diagram -->

**kubectl** is a command you use to talk to Kubernetes. A **context** gives that command a named set of connection settings. The **API** is the cluster’s program interface for receiving requests.

### What breaks without an explicit target?

Your terminal can remember a different cluster from an earlier task. Using `--context=pizza-lab` sends the order to your practice kitchen.
