---
objectives: ["Compare changing Pod size with changing replica count.","Read a VPA recommendation without applying automatic changes to the workload."]
story: ["One busy cook needs a roomier station. The manager can make the station bigger or hire more cooks.","Those are different choices. A sizing helper suggests a workbench size before the manager makes the switch."]
diagrams: [{"title":"Choose size or count","description":"The two controls adjust different parts of the workload.","steps":[{"icon":"pod","label":"Horizontal scaling","caption":"Increase or decrease the number of copies."},{"icon":"node","label":"Vertical scaling","caption":"Change how much CPU or memory each copy requests."},{"icon":"api","label":"Review the signal","caption":"Check whether the bottleneck is replica count or individual size."}]},{"title":"Read a recommendation first","description":"Off mode observes the workloads without resizing them.","steps":[{"icon":"container","label":"Usage history","caption":"The recommender reads workload measurements."},{"icon":"api","label":"VPA target","caption":"A suggested CPU and memory request appears as status."},{"icon":"pod","label":"Your decision","caption":"Compare the recommendation with workload behavior and cluster capacity."}]}]
mapping: ["vertical-autoscaling","resource-request","recommendation","update-mode"]
lab_file: "assets/examples/kubernetes-course/scaling/pizza-vpa.yaml"
lab: |
  ### Prepare an isolated VPA cluster
  
  You need Docker, Minikube, Git, kubectl, Bash, and OpenSSL. On Windows use Git Bash with those tools available, or a Linux environment that can run its own local Minikube cluster.
  
  ```bash
  minikube start -p pizza-vpa --driver=docker --kubernetes-version=v1.35.0
  minikube -p pizza-vpa addons enable metrics-server
  kubectl --context=pizza-vpa -n kube-system rollout status deployment/metrics-server --timeout=180s
  kubectl config current-context
  ```
  
  The current context must print `pizza-vpa`. The upstream installer uses the current context. If the output is different, stop and select the isolated context before continuing.
  
  ### Install VPA with its upstream script
  
  From the folder with the lab download:
  
  ```bash
  git clone --depth 1 --branch vertical-pod-autoscaler-1.6.0 https://github.com/kubernetes/autoscaler.git pizza-vpa-source
  cd pizza-vpa-source/vertical-pod-autoscaler
  ./hack/vpa-up.sh
  cd ../..
  ```
  
  ```bash
  kubectl --context=pizza-vpa -n kube-system get deployments
  kubectl --context=pizza-vpa -n default apply -f pizza-vpa.yaml
  kubectl --context=pizza-vpa -n default rollout status deployment/pizza-sizing --timeout=180s
  kubectl --context=pizza-vpa -n default describe vpa pizza-sizing
  ```
  
  Look for `Recommendation` and `Target` CPU and memory. Initial recommendations can take several minutes and values vary. If nothing appears, first check that `kubectl --context=pizza-vpa -n default top pods` works and the VPA recommender is running.
  
  The YAML quotes `"Off"` so it is a string. The Deployment keeps its declared requests. Review a sample recommendation without treating it as a production setting.
  
  ### Clean up
  
  If this profile exists only for the exercise, delete it with `minikube delete -p pizza-vpa`. This removes the lab and VPA installation together.
mistakes: [{"title":"Applying an automatic update mode just to see advice.","notice":"Start with Off. Read recommendations before allowing any changes."},{"title":"Assuming VPA learns a peak that never occurred.","notice":"Initial results reflect available samples and settings. Review longer workload history before acting."}]
mnemonic: "Same count, different size."
rule: "Use VPA recommendations to size requests and review the effects before changing a workload."
recap: ["VPA looks at resource usage to recommend per-container sizing.","Off mode does not automatically change the Pods.","Changing requests can affect scheduling and a CPU-utilization HPA target."]
reference: {"url":"learning-paths/kubernetes-delivery/interpret-cpu/index.html","title":"Understand how CPU requests affect utilization"}
docs: "https://github.com/kubernetes/autoscaler/blob/vertical-pod-autoscaler-1.6.0/vertical-pod-autoscaler/docs/quickstart.md"
---

## Make the station a better size

The **VerticalPodAutoscaler (VPA)** recommends CPU and memory requests for containers. Its **update mode** controls whether it also changes Pods.

A **recommendation** is sizing advice based on observed workload usage and settings. In `Off` mode VPA still writes its advice to status.

<!-- second-diagram -->

If the app also has HPA on CPU utilization, changing CPU requests changes its denominator. Coordinate the tools so they do not react to each other's changes unexpectedly.
