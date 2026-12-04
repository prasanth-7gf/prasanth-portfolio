---
objectives: ["Follow a Pod from setup to completion.","Explain why kubectl can show Completed when the Pod phase is Succeeded."]
story: ["One cook clears the tray before another starts baking. The pizza order is done when the bake finishes.","If the setup cook fails, the restaurant needs to know whether the order is waiting, still cooking, or finished."]
diagrams: [{"title":"The tray changes over time","description":"Read the phase as a broad summary of the Pod.","steps":[{"icon":"pod","label":"Pending","caption":"The cluster accepted the tray. It may still be waiting for placement, an image, or setup."},{"icon":"container","label":"Running","caption":"The assigned Pod has containers set up and at least one is running, starting, or restarting."},{"icon":"pod","label":"Finished","caption":"A short task can end in Succeeded or Failed."}]},{"title":"Setup first, bake second","description":"A regular init container must finish successfully before app containers start.","steps":[{"icon":"container","label":"prep","caption":"Prints a setup message and waits briefly."},{"icon":"container","label":"bake","caption":"Starts after prep, prints the app message, and exits."},{"icon":"pod","label":"Succeeded","caption":"Both containers finished successfully in this lab."}]}]
mapping: ["pod","pod-phase","init-container","container","restart-policy"]
lab: |
  ### Watch a tray finish
  
  Download the file. It uses one short setup container and one short app container.
  
  ```yaml
  apiVersion: v1
  kind: Pod
  metadata:
    name: lifecycle-tray
  spec:
    restartPolicy: Never
    initContainers:
      - name: prep
        image: busybox:1.37.0
        command: ["sh", "-c", "echo 'Prep complete'; sleep 5"]
    containers:
      - name: bake
        image: busybox:1.37.0
        command: ["sh", "-c", "echo 'Pizza baked'"]
  ```
  
  `initContainers` lists the setup step. `containers` lists the app. `restartPolicy: Never` suits this one-time example.
  
  ```bash
  kubectl --context=pizza-lab -n default apply -f pizza-lifecycle.yaml
  kubectl --context=pizza-lab -n default wait "--for=jsonpath={.status.phase}=Succeeded" pod/lifecycle-tray --timeout=180s
  kubectl --context=pizza-lab -n default get pod lifecycle-tray
  kubectl --context=pizza-lab -n default logs lifecycle-tray -c prep
  kubectl --context=pizza-lab -n default logs lifecycle-tray -c bake
  ```
  
  The wait checks the Pod's phase field. The `-c` flag names the container whose logs you want.
  
  ```text
  pod/lifecycle-tray created
  pod/lifecycle-tray condition met
  NAME             READY   STATUS      RESTARTS   AGE
  lifecycle-tray   0/1     Completed   0          8s
  Prep complete
  Pizza baked
  ```
  
  The table's `Completed` describes the finished work. The phase field is `Succeeded`. It is normal that a finished container is no longer ready to serve.
  
  ### Clean up
  
  ```bash
  kubectl --context=pizza-lab -n default delete -f pizza-lifecycle.yaml
  ```
  
  Expect `pod "lifecycle-tray" deleted`.
lab_file: "assets/examples/kubernetes-course/core-concepts/pizza-lifecycle.yaml"
mistakes: [{"title":"Using Ready as the finish line for a short task.","notice":"Use the Succeeded phase here. This container exits as soon as it prints the result."},{"title":"Confusing a quick status label with the phase.","notice":"Inspect .status.phase. STATUS can show extra reasons such as Completed or CrashLoopBackOff."}]
mnemonic: "Prep, run, finish."
rule: "A completed tray is done; a running tray may still need a health check."
recap: ["The phase is a broad summary of the Pod's lifecycle.","Regular init containers finish before the app starts.","Inspect the logs of each container by name."]
reference: {"url":"learning-paths/kubernetes-delivery/diagnose-a-pod/index.html","title":"Diagnose a failing Pod"}
docs: "https://kubernetes.io/docs/concepts/workloads/pods/pod-lifecycle/"
---

## Why pay attention to a tray's state?

The broad stage of a Pod is its **phase**. It may be waiting, running, successful, failed, or unknown. A single word does not show every detail.

A setup container that finishes before the app starts is a regular **init container**. The bake container in this lesson runs only after prep succeeds.

<!-- second-diagram -->

The **restart policy** helps decide whether the kubelet starts a finished or failed container again. This lab exits on purpose, so it uses `Never`.

### What breaks if you wait for the wrong thing?

A completed order leaves the station. Waiting for it to be ready to serve again misses the real success. Look for the phase and the logs that match the task.
