---
objectives: ["Explain the difference between what you asked for and what is running.","See what manual recovery requires, then compare it with a Kubernetes controller."]
story: ["A busy restaurant wants two cooks on duty. The manager counts only one after a cook leaves.","A note that says “two cooks” helps only if someone reads it, checks the stations, and acts."]
diagrams: [{"title":"What you want and what you have","description":"A controller checks the gap and tries to close it.","steps":[{"icon":"image","label":"Desired state","caption":"The note asks for two matching Pods."},{"icon":"node","label":"Observed state","caption":"Only one matching Pod is still present."},{"icon":"api","label":"Controller action","caption":"A controller asks for the missing Pod."}]},{"title":"A working copy can disappear","description":"The replacement has its own identity.","steps":[{"icon":"pod","label":"Original Pod","caption":"One tray stops serving or is removed."},{"icon":"api","label":"Check the count","caption":"A controller notices the missing tray."},{"icon":"pod","label":"Replacement Pod","caption":"A new tray starts from the same app instructions."}]}]
mapping: ["cluster","desired-state","controller","deployment","pod"]
lab: |
  ### Try the manual version in Docker
  
  We will run a container whose only job is to wait. This gives us time to remove it and watch what happens.
  
  ```bash
  docker run -d --name pizza-manual busybox:1.37.0 sleep 600
  docker ps --filter name=pizza-manual
  docker stop pizza-manual
  docker rm pizza-manual
  docker ps -a --filter name=pizza-manual
  ```
  
  The first line starts a job that waits for 600 seconds. The second confirms it is running. The next two stop and remove this practice container. The final line checks for it again.
  
  Expected after the removal: the list has a header and no matching rows.
  
  ```text
  CONTAINER ID   IMAGE   COMMAND   CREATED   STATUS   PORTS   NAMES
  ```
  
  Docker has restart policies for stopping processes. A container you explicitly remove in this lab is a different case. To run this manual setup again, you must give Docker another run command.
  
  ### See what Kubernetes asks for
  
  After the next lesson gives you a working local cluster, try this follow-up. A **Deployment** is an object that asks Kubernetes to manage several matching Pods.
  
  ```bash
  kubectl --context=pizza-lab -n default create deployment pizza-managed --image=nginx:1.28-alpine --replicas=2
  kubectl --context=pizza-lab -n default rollout status deployment/pizza-managed --timeout=180s
  kubectl --context=pizza-lab -n default get pods -l app=pizza-managed
  ```
  
  The first line asks for two copies. `rollout status` waits for them. The final line selects Pods tagged for this app.
  
  ```text
  NAME                      READY   STATUS    RESTARTS   AGE
  pizza-managed-...-aaaaa   1/1     Running   0          10s
  pizza-managed-...-bbbbb   1/1     Running   0          10s
  ```
  
  To watch replacement, delete one actual name from the list. Use the command below with `POD_NAME` replaced. Then run the list command again until two Pods are ready.
  
  ```bash
  kubectl --context=pizza-lab -n default delete pod POD_NAME
  kubectl --context=pizza-lab -n default get pods -l app=pizza-managed
  ```
  
  A new Pod name should appear. Kubernetes creates a new matching Pod; the old Pod does not return.
  
  ### Clean up
  
  The Docker container was removed in the first part. If you created the optional Deployment, remove it now:
  
  ```bash
  kubectl --context=pizza-lab -n default delete deployment pizza-managed
  ```
mistakes: [{"title":"Thinking Kubernetes restores the same deleted Pod.","notice":"Compare names. The new Pod is a replacement with its own identity."},{"title":"Expecting a bare Pod to come back.","notice":"Use a Deployment for this behavior. A bare Pod has no Deployment managing its replica count."},{"title":"Assuming replacement is instant.","notice":"Watch events and readiness. A suitable node and a usable image are still required."}]
mnemonic: "Ask, compare, adjust."
rule: "Kubernetes keeps checking what you asked for and acts when the running state differs."
recap: ["Desired state describes what should exist.","Controllers compare that request with what is present.","A Deployment helps replace missing Pods."]
reference: {"url":"learning-paths/kubernetes-beginners/follow-the-deployment/index.html","title":"What happens after kubectl apply"}
docs: "https://kubernetes.io/docs/concepts/architecture/controller/"
---

## Why manage a group of containers?

One active cook can serve many pizzas. A busy restaurant needs more cooks on duty and a plan for absences. You can manage those changes by hand, but they get harder as the kitchen grows.

**Kubernetes** is a system that manages groups of container-based apps. A **cluster** is the machines and management tools that run them.

The **desired state** is what you asked for. The **observed state** is what the system sees now. A **controller** compares those states and acts when they differ.

<!-- second-diagram -->

A matching copy is called a **replica**. A **Deployment** manages an app’s copies and updates. A separate object called a **ReplicaSet** keeps the matching Pod count for a version.

### What breaks without someone checking?

The busy counter keeps one cook after the other leaves. Requests may pile up until someone notices. A controller checks the count again and takes action.
