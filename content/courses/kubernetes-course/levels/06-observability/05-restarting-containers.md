---
objectives: ["Find the cause of a repeating restart.", "Distinguish an application exit from an out-of-memory kill."]
story: ["One oven keeps turning off because its recipe is missing. Another stops when its prep table gets too crowded.", "The display says retrying on both. The manager needs to find what caused each stop."]
diagrams: [{"title": "A restart is a symptom", "description": "The last terminated state comes before the waiting display.", "steps": [{"icon": "container", "label": "Program exits", "caption": "The process fails and produces a clue."}, {"icon": "node", "label": "Kubelet retries", "caption": "The node can restart the container."}, {"icon": "pod", "label": "Backoff", "caption": "Repeated failures cause a delay before the next try."}]}, {"title": "Choose proof for each branch", "description": "Check what happened just before the restart.", "steps": [{"icon": "container", "label": "Missing recipe", "caption": "Previous logs show the application’s own error."}, {"icon": "container", "label": "Memory exceeded", "caption": "Last State can show the OOMKilled reason."}, {"icon": "api", "label": "Verify the repair", "caption": "Check Ready and make sure the restart count stops growing."}]}]
mapping: ["crash-loop", "oom-killed", "log", "resource-limit"]
mistakes: [{"title": "A container has exit code 137, so it must be out of memory.", "notice": "Signal 9 can have other causes. Corroborate with the OOMKilled reason and memory evidence."}, {"title": "Deleting a Pod looks like a repair.", "notice": "Fix the app or workload template first. Verify a fresh Pod stays Ready."}]
mnemonic: "Status says what. Last state and logs say why."
rule: "Read the previous instance before guessing at the cause of a restart."
recap: ["CrashLoopBackOff is a retry delay.", "Previous logs can show the application error.", "OOMKilled points to an out-of-memory event."]
reference: {"url": "learning-paths/kubernetes-delivery/diagnose-a-pod/index.html", "title": "Diagnose a Pod"}
docs: "https://kubernetes.io/docs/tasks/debug/debug-application/debug-pods/"
lab_files: ["assets/examples/kubernetes-course/observability/pizza-restarts.yaml"]
lab: |
  Apply the two intentionally failing practice Pods. They use bounded resources in the local cluster.

  ```bash
  kubectl --context=pizza-lab -n default apply -f pizza-restarts.yaml
  kubectl --context=pizza-lab -n default get pods pizza-crash pizza-memory -w
  ```

  Expected evidence

  ```text
  pizza-crash    0/1   CrashLoopBackOff
  pizza-memory   0/1   OOMKilled
  ```

  The watch waits for the image pull and first restarts. Status may alternate. Press Ctrl+C, then confirm each reason directly.

  ```bash
  kubectl --context=pizza-lab -n default logs pizza-crash --previous
  kubectl --context=pizza-lab -n default describe pod pizza-memory
  ```

  Expect `missing recipe` in logs and `Reason: OOMKilled` under Last State or State. Compare the reason with the memory limit. A short metric sample can miss the spike.

  ### Clean up

  ```bash
  kubectl --context=pizza-lab -n default delete -f pizza-restarts.yaml
  ```
---

## Ask what happened before the wait

The container starts, exits, and is restarted. When Kubernetes delays more retries after repeated failures, you may see **CrashLoopBackOff**.

Look for the last terminated reason and exit code. Then read the previous logs. The wait label alone cannot tell you the cause.

<!-- second-diagram -->

## Separate memory pressure from other exits

When a process is stopped because memory runs out, Kubernetes can report **OOMKilled**. A container memory limit can contribute. Node-wide memory pressure can also matter.

Compare recent memory usage, the configured limit, and the last state. Check whether the program needs more memory or has a leak before increasing capacity.
