---
objectives: ["Find why a Service has no working backends.", "Verify the fix from a client inside the cluster."]
story: ["The delivery number is correct. The front counter has a note pointing to the wrong kitchen.", "Changing the phone number will not help if the counter still sends orders to the wrong station."]
diagrams: [{"title": "Four places a request can stop", "description": "Start at the client and test each hop.", "steps": [{"icon": "network", "label": "Client and name", "caption": "Confirm the client resolves the expected Service."}, {"icon": "network", "label": "Front counter", "caption": "Check the Service port and backend port."}, {"icon": "api", "label": "Backend list", "caption": "Check addresses and ready values in EndpointSlices."}, {"icon": "pod", "label": "App listener", "caption": "Confirm a selected Pod serves the expected port and path."}]}, {"title": "The front counter has no destination", "description": "A typo in one label empties the backend list.", "steps": [{"icon": "network", "label": "Service selector", "caption": "Looks for pizza-route-typo."}, {"icon": "pod", "label": "Ready Pod label", "caption": "The real label is pizza-route."}, {"icon": "network", "label": "Matching rule", "caption": "After repair, a ready EndpointSlice address appears."}]}]
mapping: ["service", "selector", "endpoint-slice", "readiness-probe"]
mistakes: [{"title": "Changing DNS after a lookup succeeds.", "notice": "Check the backend list and ports first."}, {"title": "A working port-forward proves the in-cluster route.", "notice": "Repeat a request from a Pod inside the same network conditions."}]
mnemonic: "Name, counter, list, listener."
rule: "Find the last working hop before making a change."
recap: ["DNS can work while backends are missing.", "A Service selector must match Pod labels.", "Confirm the repair from the original client path."]
reference: {"url": "learning-paths/kubernetes-delivery/trace-a-request/index.html", "title": "Trace a request"}
docs: "https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/"
lab_files: ["assets/examples/kubernetes-course/observability/pizza-route.yaml"]
lab: |
  Download the manifest. One Service selector is intentionally wrong.

  ```bash
  kubectl --context=pizza-lab -n default apply -f pizza-route.yaml
  kubectl --context=pizza-lab -n default rollout status deployment/pizza-route --timeout=120s
  kubectl --context=pizza-lab -n default run pizza-check --restart=Never --image=busybox:1.37.0 -- sleep 600
  kubectl --context=pizza-lab -n default wait --for=condition=Ready pod/pizza-check --timeout=120s
  kubectl --context=pizza-lab -n default exec pizza-check -- nslookup pizza-route
  kubectl --context=pizza-lab -n default get endpointslice -l kubernetes.io/service-name=pizza-route
  kubectl --context=pizza-lab -n default exec pizza-check -- wget -T 3 -O /dev/null http://pizza-route
  ```

  Expected evidence

  ```text
  Name: pizza-route.default.svc.cluster.local
  ENDPOINTS: <none>
  wget: connection failed (wording varies)
  ```

  The Deployment becomes Ready. The client can find the Service’s name. The backend list is empty or missing. The request cannot reach the app.

  Edit the Service selector in the downloaded file to `app: pizza-route`, keeping the Deployment selector unchanged. Then run:

  ```bash
  kubectl --context=pizza-lab -n default apply -f pizza-route.yaml
  kubectl --context=pizza-lab -n default get endpointslice -l kubernetes.io/service-name=pizza-route
  kubectl --context=pizza-lab -n default exec pizza-check -- wget -T 3 -O /dev/null http://pizza-route
  ```

  Look for a Pod address in the list. Retry if the controller needs a moment. wget should exit successfully.

  ### Clean up

  ```bash
  kubectl --context=pizza-lab -n default delete -f pizza-route.yaml
  kubectl --context=pizza-lab -n default delete pod pizza-check
  ```
---

## State the failing path before testing

Ask which client, name, port and path fail. A name lookup can succeed even when a counter has no destinations.

A backend list is an **EndpointSlice**. It records addresses, ports and readiness for a Service.

<!-- second-diagram -->

## Test the last successful hop

Compare the selectors with Pod labels. Compare `targetPort` with the listening port. Verify Pod readiness and network policy before assuming the cause.

Run a test from a client with the same network rules as the failing program when possible. A local port-forward can bypass some parts of the real route.
