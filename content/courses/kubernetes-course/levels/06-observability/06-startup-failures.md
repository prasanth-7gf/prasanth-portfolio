---
objectives: ["Tell unscheduled work from a failed image pull.", "Read events before changing placement or image settings."]
story: ["One pizza has no open station matching its needs. Another has a station but no ingredient kit.", "Both customers say the pizza has not started. The manager takes a different action in each case."]
diagrams: [{"title": "Nothing starts until placement and kit delivery", "description": "These steps happen in sequence.", "steps": [{"icon": "api", "label": "Order accepted", "caption": "A Pod exists in the API."}, {"icon": "node", "label": "Station picked", "caption": "The scheduler assigns a suitable node."}, {"icon": "image", "label": "Kit fetched", "caption": "The node pulls the container image if needed."}, {"icon": "container", "label": "App starts", "caption": "Only then can application logs appear."}]}, {"title": "Pick the right clue", "description": "A Pod can be Pending while it waits for placement or for setup.", "steps": [{"icon": "node", "label": "No node assigned", "caption": "Read FailedScheduling events."}, {"icon": "image", "label": "Node assigned", "caption": "Read image pull events if the container waits."}, {"icon": "api", "label": "Repair one cause", "caption": "Correct the placement input or image source, then check readiness."}]}]
mapping: ["pending", "scheduler", "image", "image-pull-backoff", "event"]
mistakes: [{"title": "The Pod has no logs.", "notice": "If the process never started, look in events instead."}, {"title": "Pending always means the cluster needs more nodes.", "notice": "Check the specific scheduler event. More nodes without the required label will not help."}]
mnemonic: "Station first, kit second."
rule: "Check node assignment, then read the event from the step that failed."
recap: ["Pending has more than one possible cause.", "FailedScheduling explains placement issues.", "A failed pull needs an image or registry check."]
reference: {"url": "learning-paths/kubernetes-delivery/diagnose-a-pod/index.html", "title": "Diagnose a Pod"}
docs: "https://kubernetes.io/docs/tasks/debug/debug-application/debug-pods/"
lab_files: ["assets/examples/kubernetes-course/observability/pizza-startup.yaml"]
lab: |
  Download the two broken examples. Neither will serve traffic.

  ```bash
  kubectl --context=pizza-lab -n default apply -f pizza-startup.yaml
  kubectl --context=pizza-lab -n default get pods pizza-no-station pizza-no-image -o wide
  kubectl --context=pizza-lab -n default describe pod pizza-no-station
  kubectl --context=pizza-lab -n default describe pod pizza-no-image
  ```

  Expected evidence

  ```text
  pizza-no-station   Pending            <none>
  pizza-no-image     ImagePullBackOff   pizza-lab
  ```

  Get shows the node column. The first describe should show FailedScheduling. The second shows a failed pull or backoff. Wait briefly and run get again if pulls are still in progress.

  ```bash
  kubectl --context=pizza-lab -n default delete pod pizza-no-image
  kubectl --context=pizza-lab -n default run pizza-no-image --image=busybox:1.37.0 --restart=Never -- sleep 600
  kubectl --context=pizza-lab -n default wait --for=condition=Ready pod/pizza-no-image --timeout=120s
  ```

  Delete the broken example and recreate it with a valid image and a long-running command. Wait verifies the replacement becomes Ready.

  ### Clean up

  ```bash
  kubectl --context=pizza-lab -n default delete pod pizza-no-station pizza-no-image
  ```
---

## Find the step that never completed

A Pod that is accepted but not fully set up can be in the **Pending** phase. Check if the node field is empty.

If no node is assigned, look for an unavailable node label, resource request, taint, or storage requirement.

<!-- second-diagram -->

## Find out why the kit could not arrive

**ImagePullBackOff** means a pull failed and new attempts are delayed. Check the event for the real reason.

Common causes include a wrong tag, a private registry without valid credentials, or a node that cannot reach the registry.
