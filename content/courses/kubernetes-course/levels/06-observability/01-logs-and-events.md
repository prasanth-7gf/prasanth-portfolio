---
objectives: ["Find the last message from a container.", "Tell a program log from a Kubernetes event."]
story: ["The oven stops. A cook’s notebook says the timer failed. The manager’s board says the oven was restarted.", "Both notes help, but they answer different questions."]
diagrams: [{"title": "Two sources of clues", "description": "Ask who wrote each message.", "steps": [{"icon": "container", "label": "Cook notebook", "caption": "The program writes a message to its output."}, {"icon": "api", "label": "Order window notice", "caption": "Kubernetes components report changes and problems."}, {"icon": "pod", "label": "One tray", "caption": "Match the evidence to the Pod, container and time."}]}, {"title": "Read the clues in order", "description": "Start with the object, then follow the closest clue.", "steps": [{"icon": "pod", "label": "Get the Pod", "caption": "Read the current status and restart count."}, {"icon": "api", "label": "Describe the Pod", "caption": "Find relevant events and the last known state."}, {"icon": "container", "label": "Read logs", "caption": "See what the program printed."}]}]
mapping: ["pod", "container", "log", "event"]
mistakes: [{"title": "Completed looks like a failure.", "notice": "Check the expected exit for a short task. Completed can mean the job succeeded."}, {"title": "Logs were read from the wrong container.", "notice": "Name it with -c when a Pod runs multiple containers."}]
mnemonic: "Get the tray, describe the day, read what the cook had to say."
rule: "Check the object summary, then compare API events with application logs."
recap: ["Logs come from the program.", "Events report changes around an object.", "The previous instance may hold the startup error."]
reference: {"url": "learning-paths/kubernetes-roadmap/observability/index.html", "title": "Observability and troubleshooting"}
docs: "https://kubernetes.io/docs/concepts/cluster-administration/logging/"
lab: |
  Create a short-lived practice tray. It writes one line and stops.

  ```bash
  kubectl --context=pizza-lab -n default run pizza-note-log --image=busybox:1.37.0 --restart=Never -- sh -c "echo order=42 accepted"
  kubectl --context=pizza-lab -n default wait --for=jsonpath="{.status.phase}"=Succeeded pod/pizza-note-log --timeout=120s
  kubectl --context=pizza-lab -n default get pod pizza-note-log
  kubectl --context=pizza-lab -n default describe pod pizza-note-log
  kubectl --context=pizza-lab -n default logs pizza-note-log --timestamps
  kubectl --context=pizza-lab -n default get events --field-selector involvedObject.name=pizza-note-log --sort-by=.metadata.creationTimestamp
  ```

  Expected evidence

  ```text
  pizza-note-log   0/1   Completed
  <timestamp> order=42 accepted
  ```

  Wait looks for completion. Get shows the summary. Describe shows details and events. Logs shows the app message. Events filters the namespace to this object.

  ### Clean up

  ```bash
  kubectl --context=pizza-lab -n default delete pod pizza-note-log
  ```
---

## Find out who saw the problem

A program’s recorded message is a **log**. Kubernetes can show what a container printed to its normal and error output.

A notice about a Kubernetes object is an **event**. Scheduler and node components can report why something happened.

<!-- second-diagram -->

## Read the closest evidence

Use `get` for a summary and `describe` for details. Use `logs --previous` to read the most recent terminated instance when it is still available.

Logs and events can expire. A separate collector and storage system can preserve records for later investigation.
