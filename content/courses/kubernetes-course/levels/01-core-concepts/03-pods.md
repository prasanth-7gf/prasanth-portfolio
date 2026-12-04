---
objectives:
  - Explain the difference between a packed image, a running container, and a Pod.
  - Run one web server in a Pod and open it in your browser.
  - Explain why a Pod can disappear and what normally replaces it.
story:
  - "Imagine two cooks need the same tools to finish one pizza. If their tools are sent to different stations, preparing that order gets harder."
  - "The restaurant puts the tools for one order on a single tray. Kubernetes uses a similar idea when it needs to keep parts of one app together."
diagrams:
  - title: "From packed kit to order tray"
    description: "An image is the package. A container is that package running. Kubernetes places the Pod on one node."
    steps:
      - {icon: image, label: Image, caption: "The packed cooking kit holds the app’s files and instructions."}
      - {icon: container, label: Container, caption: "When you open and use the kit, the app is running."}
      - {icon: pod, label: Pod, caption: "The Pod groups one or more running containers, like tools on one tray."}
      - {icon: node, label: Node, caption: "Kubernetes sends the whole tray to one machine, like one kitchen station."}
  - title: "From your browser to the Pod"
    description: "The browser connects to port 8080 on your machine. kubectl forwards that connection to port 80 on the Pod."
    steps:
      - {icon: network, label: "Browser :8080", caption: "Your browser sends a request to your own computer."}
      - {icon: api, label: "kubectl forwards", caption: "The command carries your request to the selected Pod."}
      - {icon: pod, label: "Pod :80", caption: "The web server in the Pod receives the request and sends back its page."}
mapping: [image, container, pod, node, port-forward]
lab_file: assets/examples/kubernetes-course/pizza-pod.yaml
lab: |
  ### Before you start

  Use a local cluster, which is a Kubernetes setup on your own computer. The Foundations level will teach this setup.

  For this preview, [install Docker](https://docs.docker.com/get-docker/), [Minikube](https://minikube.sigs.k8s.io/docs/start/), and [kubectl](https://kubernetes.io/docs/tasks/tools/). Start Docker and use Linux containers if your Docker setup offers a choice.

  Run the steps in PowerShell, Bash, or zsh. Open your terminal in the folder where you saved `pizza-pod.yaml`. The lab starts a separate local cluster named `pizza-lab`.

  ### 1. Start the restaurant

  ```bash
  minikube start -p pizza-lab --driver=docker
  kubectl --context=pizza-lab get nodes
  ```

  The first line starts the local cluster. The second lists its machines. `--context=pizza-lab` tells kubectl which cluster to use.

  Example output. Your version and age may differ.

  ```text
  NAME        STATUS   ROLES           AGE   VERSION
  pizza-lab   Ready    control-plane   52s   v1.35.0
  ```

  ### 2. Send in the tray

  A text file that describes what you want Kubernetes to run is called a **manifest**. This one is written as YAML, a text format that uses indentation to show what belongs together.

  ```yaml
  apiVersion: v1
  kind: Pod
  metadata:
    name: pizza-tray
  spec:
    containers:
      - name: pizza-web
        image: nginx:1.28-alpine
        ports:
          - containerPort: 80
  ```

  | Line | What it means |
  | --- | --- |
  | `apiVersion` and `kind` | Use the core Kubernetes API and ask for a Pod. |
  | `metadata.name` | Name this order tray `pizza-tray`. |
  | `spec.containers` and `name` | Ask for one container named `pizza-web`. |
  | `image` | Use a packaged web server called NGINX. |
  | `containerPort` | Describe the port the app uses inside the Pod. |

  `containerPort` describes the app’s port. It does not publish that port to your laptop.

  ```bash
  kubectl --context=pizza-lab -n default apply -f pizza-pod.yaml
  kubectl --context=pizza-lab -n default wait --for=condition=Ready pod/pizza-tray --timeout=180s
  kubectl --context=pizza-lab -n default get pod pizza-tray
  ```

  `-n default` selects the cluster’s default named area. Kubernetes calls this area a **namespace**. The same name might exist in a different namespace.

  `apply` sends the file. `wait` pauses until the Pod reports that it is ready. `get` shows its current state.

  ```text
  pod/pizza-tray created
  pod/pizza-tray condition met
  NAME         READY   STATUS    RESTARTS   AGE
  pizza-tray   1/1     Running   0          12s
  ```

  `1/1` means its one container is ready. The age may differ.

  ### 3. Look in through the test window

  ```bash
  kubectl --context=pizza-lab -n default port-forward pod/pizza-tray 8080:80
  ```

  Keep that command running. Open [http://127.0.0.1:8080](http://127.0.0.1:8080) in your browser.

  ```text
  Forwarding from 127.0.0.1:8080 -> 80
  ```

  The left port is on your computer. The right port is in the Pod. Your browser should show **Welcome to nginx!**.

  If 8080 is busy, use `8081:80` and open port 8081 instead.

  ### Clean up

  Press Ctrl+C in the forwarding terminal, then run:

  ```bash
  kubectl --context=pizza-lab -n default delete -f pizza-pod.yaml
  ```

  ```text
  pod "pizza-tray" deleted
  ```

  This removes the lab Pod. You can keep the local cluster for another lesson or pause it with `minikube stop -p pizza-lab`.
mistakes:
  - {title: "The image name is wrong.", notice: "The Pod may show ImagePullBackOff. Run kubectl --context=pizza-lab -n default describe pod pizza-tray and read the Events at the bottom."}
  - {title: "The browser cannot connect.", notice: "Check that port-forward is still running. Open the local port on the left side of 8080:80."}
  - {title: "A deleted tray never comes back.", notice: "This lab creates a Pod without a Deployment. A controller, such as a Deployment through a ReplicaSet, usually creates replacement Pods."}
mnemonic: "Pack, open, place. Image, container, Pod."
rule: "A Pod is the tray Kubernetes places. Its containers do the work."
recap:
  - "An image is the packed kit. A container is the kit in use."
  - "A Pod puts one or more containers on the same node."
  - "Port forwarding lets your computer visit a Pod during a lab."
reference: {url: learning-paths/kubernetes-beginners/meet-the-cluster/index.html, title: "How Kubernetes fits together"}
docs: "https://kubernetes.io/docs/concepts/workloads/pods/"
---

## What happens inside the tray?

### 1. Pack the kit, then use it

A **container image** is a package of files and instructions. A **container** is the program running from that package. Think of it as the packed kit compared with the kit in use.

### 2. Place the whole tray

A **Pod** is the smallest box Kubernetes places. Like a pizza tray, it holds one or more containers. A **node** is the machine that gets the tray, like a kitchen station.

Containers in the same Pod share a network address. They can talk to each other through `localhost`, which means “right here.” An app often needs only one container per Pod.

### 3. Give the tray a temporary test window

A **port** is a numbered door for network traffic. In this lab the web server listens on port 80.

**Port forwarding** joins a door on your computer to a door on the Pod. Think of it as a temporary test window. Close the command and the window closes.

<!-- second-diagram -->

### What breaks without the tray?

Imagine one container prepares a file that another reads. Placing them side by side lets them share storage you set up for the Pod. With separate Pods, they need a different way to exchange the file.

A tray can also be thrown out. Kubernetes may restart a container inside a Pod. When a Pod itself is gone, a controller such as a Deployment normally handles replacement. This lab uses a bare Pod, so you can see that distinction.
