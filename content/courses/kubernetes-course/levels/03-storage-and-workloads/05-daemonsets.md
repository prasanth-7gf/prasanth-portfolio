---
objectives: ["Explain how a DaemonSet follows node eligibility.","Match each agent Pod to the node it serves."]
story: ["Every kitchen station needs someone to check the temperature. The restaurant hires for each station, not for a shared total.","When another eligible station opens, it gets its own checker."]
diagrams: [{"title":"One agent per eligible node","description":"A DaemonSet bases its count on the nodes that match its rules.","steps":[{"icon":"api","label":"DaemonSet","caption":"Describes the node agent and where it can run."},{"icon":"node","label":"Eligible Linux node","caption":"Receives a matching agent Pod when scheduling permits."},{"icon":"container","label":"Agent Pod","caption":"Runs beside the workloads on that node."}]},{"title":"Check your coverage","description":"Compare expected placement with what is running.","steps":[{"icon":"node","label":"List nodes","caption":"Read their labels and availability."},{"icon":"api","label":"Read the DaemonSet status","caption":"DESIRED and READY describe coverage."},{"icon":"pod","label":"List agents by node","caption":"NODE shows where each Pod is running."}]}]
mapping: ["daemon-set","node","node-selector","pod"]
lab_file: "assets/examples/kubernetes-course/storage/pizza-daemonset.yaml"
lab: |
  ### Install one agent per eligible node
  
  ```bash
  kubectl --context=pizza-lab get nodes -L kubernetes.io/os
  kubectl --context=pizza-lab -n default apply -f pizza-daemonset.yaml
  kubectl --context=pizza-lab -n default rollout status daemonset/pizza-node-agent --timeout=180s
  kubectl --context=pizza-lab -n default get daemonset pizza-node-agent
  kubectl --context=pizza-lab -n default get pods -l app=pizza-node-agent -o wide
  ```
  
  The manifest asks for Linux nodes. A label on a node can limit placement. `-o wide` includes the node beside each Pod.
  
  On the single-node Foundations profile, expect a row like this:
  
  ```text
  NAME               DESIRED   CURRENT   READY
  pizza-node-agent   1         1         1
  
  NAME                     READY   STATUS    NODE
  pizza-node-agent-x7mp2   1/1     Running   pizza-lab
  ```
  
  With more eligible nodes, expect more agent Pods. The name suffix changes on each run.
  
  ### Read a message from the agent
  
  ```bash
  kubectl --context=pizza-lab -n default logs -l app=pizza-node-agent --prefix=true --tail=5
  ```
  
  Each agent should log `Station agent ready`. The prefix names the Pod that produced the message.
  
  ### Clean up
  
  ```bash
  kubectl --context=pizza-lab -n default delete -f pizza-daemonset.yaml
  ```
mistakes: [{"title":"Expecting an agent on every node regardless of rules.","notice":"Check the node selector, taints, tolerations, and node condition."},{"title":"Trying to set replicas to increase coverage.","notice":"The controller follows eligible nodes. Check DESIRED and NODE instead of setting a fixed replica count."}]
mnemonic: "One station, one agent."
rule: "Use a DaemonSet for an app that should follow eligible nodes."
recap: ["A DaemonSet is useful for node agents such as log collectors.","It follows placement rules rather than a fixed replica count.","Compare DESIRED and READY and read the NODE column to verify coverage."]
reference: {"url":"learning-paths/kubernetes-delivery/read-the-rollout/index.html","title":"Inspect Pods during a rollout"}
docs: "https://kubernetes.io/docs/concepts/workloads/controllers/daemonset/"
---

## Follow the stations

A **DaemonSet** manages a Pod for each eligible node. A **node selector** limits placement to nodes with particular labels.

A logging agent often needs to run where the logs are produced. A DaemonSet is a good fit for that pattern.

<!-- second-diagram -->

A Deployment asks for a number of replicas. A DaemonSet follows the set of eligible nodes. If a node leaves the cluster, the controller no longer needs an agent for it.
