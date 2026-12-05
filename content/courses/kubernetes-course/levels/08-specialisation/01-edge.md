---
objectives: ["Choose what must still work when a branch loses its uplink.", "See a local outbox retain a reading until a simulated link returns."]
story: ["A branch oven keeps cooking when its link to head office goes down. Its street still has orders.", "If every temperature check must go to head office first, the shop loses local visibility during a link outage."]
diagrams: [{"title": "Keep local decisions near devices", "description": "The branch can do its own checks while a central link is down.", "steps": [{"icon": "container", "label": "Oven sensor", "caption": "Reports a local reading."}, {"icon": "node", "label": "Branch process", "caption": "Checks the reading without needing the central site."}, {"icon": "image", "label": "Waiting records", "caption": "Saves events until they can be sent."}]}, {"title": "Reconnect without forgetting", "description": "Keep the queue until the receiver confirms the handoff.", "steps": [{"icon": "network", "label": "Link returns", "caption": "The branch can try forwarding saved events."}, {"icon": "api", "label": "Central confirmation", "caption": "The receiver confirms the batch in the simple model."}, {"icon": "image", "label": "Clear delivered records", "caption": "Local storage can be reused after confirmation."}]}]
mapping: ["edge-computing", "buffer", "node", "volume"]
mistakes: [{"title": "The branch will keep all data after a Pod replacement.", "notice": "The demo uses emptyDir. Choose suitable durable storage if losing the Pod must not lose the queue."}, {"title": "Wait for cloud approval before a local safety check.", "notice": "Design essential checks to run locally and define safe action during loss of connectivity."}]
mnemonic: "Check here, send when clear."
rule: "Keep local work independent and hold outbound records until confirmed."
recap: ["Edge work happens near devices.", "An outbox buffers unsent records.", "Choose storage for the failures you must survive."]
reference: {"url": "learning-paths/kubernetes-roadmap/edge-and-ai/index.html", "title": "Edge and AI"}
docs: "https://kubernetes.io/docs/concepts/storage/volumes/#emptydir"
lab_files: ["assets/examples/kubernetes-course/specialisation/pizza-edge.py", "assets/examples/kubernetes-course/specialisation/pizza-edge.yaml"]
lab: |
  Save the Python and YAML files together. Offline and online are simulation modes. Your network settings stay untouched.

  ```bash
  kubectl --context=pizza-lab -n default create configmap pizza-edge-code --from-file=pizza-edge.py
  kubectl --context=pizza-lab -n default apply -f pizza-edge.yaml
  kubectl --context=pizza-lab -n default wait --for=condition=Ready pod/pizza-edge --timeout=120s
  kubectl --context=pizza-lab -n default exec pizza-edge -- python /app/pizza-edge.py offline
  kubectl --context=pizza-lab -n default exec pizza-edge -- python /app/pizza-edge.py online
  kubectl --context=pizza-lab -n default exec pizza-edge -- python /app/pizza-edge.py online
  ```

  Expected evidence

  ```text
  Local oven check: OK
  Uplink offline: reading saved in outbox
  Simulated central acknowledgement: {"event_id": "branch-1", "oven_c": 210}
  No readings waiting
  ```

  Create and apply mount code and temporary storage. The first exec stores a reading. The second reads it and models confirmation. The third shows the outbox was cleared. Record delivery here is a simulation.

  ### Clean up

  ```bash
  kubectl --context=pizza-lab -n default delete -f pizza-edge.yaml
  kubectl --context=pizza-lab -n default delete configmap pizza-edge-code
  ```
---

## Keep essential work close to where it happens

Running a service near users or machines is **edge computing**. A branch can collect data and do local checks even if a wider network fails.

Some decisions must stay safe without a central service. For a physical device, keep emergency control independent of a network or cloud workload.

<!-- second-diagram -->

## Plan what survives a restart

A list of waiting outbound messages is an **outbox**. The demo stores it in an emptyDir. That survives a container restart while the Pod stays, but goes away when the Pod is removed.

Plan durable local storage, a size limit and reconnection behaviour. [KubeEdge](https://kubeedge.io/) is one Kubernetes approach for managing edge nodes, but an app still needs its own offline behaviour.
