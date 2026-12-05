---
objectives: ["Check which workloads share a troubled node.", "Decide when to investigate an app, a node, or an access problem."]
story: ["Several ovens at one station stop at once. Orders at the other station still cook.", "Replacing each order tray hides the clue that the failing trays share a station."]
diagrams: [{"title": "Compare boxes and stations", "description": "Group failures by node and time.", "steps": [{"icon": "pod", "label": "One container", "caption": "Look at its app state and log history."}, {"icon": "node", "label": "Many Pods on one node", "caption": "Inspect that node and the events around it."}, {"icon": "api", "label": "Whole cluster", "caption": "Check API access and shared infrastructure."}]}, {"title": "Safe order of investigation", "description": "Observe first, then plan maintenance if needed.", "steps": [{"icon": "api", "label": "Check context", "caption": "Confirm your terminal is pointed at the expected cluster."}, {"icon": "node", "label": "Read conditions", "caption": "Check Ready, MemoryPressure, DiskPressure and PIDPressure."}, {"icon": "pod", "label": "Check affected workloads", "caption": "Map the node to Pods and read their events before acting."}]}]
mapping: ["node", "node-condition", "cordon", "disruption-budget", "event"]
mistakes: [{"title": "Current-context is different from the lab.", "notice": "Keep the explicit --context on all lab commands. Check the default context before other commands."}, {"title": "Several Pods fail together and you restart them all.", "notice": "Compare their node assignments and timestamps first. Check capacity and disruption budgets before any maintenance."}]
mnemonic: "Context, node, neighbours."
rule: "Group failures by shared node and time before planning a change."
recap: ["Wide output maps Pods to nodes.", "Node conditions explain some shared failures.", "Observe before scheduling any maintenance."]
reference: {"url": "learning-paths/kubernetes-delivery/node-maintenance/index.html", "title": "Node maintenance"}
docs: "https://kubernetes.io/docs/tasks/debug/debug-cluster/"
lab: |
  Use read-only commands in the pizza-lab cluster. The default Minikube node is named pizza-lab. If get nodes shows a different name, use it in the last two lines.

  ```bash
  kubectl --context=pizza-lab config current-context
  kubectl --context=pizza-lab get nodes -o wide
  kubectl --context=pizza-lab describe node pizza-lab
  kubectl --context=pizza-lab get pods -A --field-selector spec.nodeName=pizza-lab -o wide
  kubectl --context=pizza-lab get events -A --sort-by=.metadata.creationTimestamp
  ```

  Expected evidence

  ```text
  pizza-lab   Ready
  MemoryPressure   False
  DiskPressure     False
  ```

  Current-context reports your default context. Explicit flags select pizza-lab for the cluster requests. Get lists nodes. Describe shows pressures and allocated resources. The field selector lists the affected Pods. Events helps compare times.

  ### Clean up

  No cluster objects were created.
---

## Find a shared location

A status reported about a node is a **node condition**. Examples include Ready, DiskPressure and MemoryPressure.

Use wide Pod output to match similar symptoms to a shared machine. If API calls time out, check access and the network path before blaming Pods.

<!-- second-diagram -->

## Plan any maintenance before changing the node

Putting up a sign to stop new work from being scheduled is a **cordon**. Moving eligible workloads off a node is a **drain**. A maintenance drain can block on a disruption budget.

For managed clusters, look at the node group and scaling controller as well. A local one-node lab cannot show a successful move to a second node.
