---
objectives: ["Match two app steps using a shared request identifier.", "Use durations to locate time spent on a request."]
story: ["A customer asks why one pizza took so long. The counter and oven both wrote notes.", "If the notes have no shared order number, the manager may compare two different pizzas."]
diagrams: [{"title": "Follow one ticket", "description": "Each app carries the same request number to the next stop.", "steps": [{"icon": "network", "label": "Customer request", "caption": "The counter receives the order."}, {"icon": "api", "label": "Counter", "caption": "It sends the same trace ID to the oven."}, {"icon": "container", "label": "Oven", "caption": "It records its own timed work under that ID."}]}, {"title": "Compare durations", "description": "The parent step includes the time its child takes.", "steps": [{"icon": "api", "label": "Counter span", "caption": "Its duration includes waiting for the oven response."}, {"icon": "container", "label": "Oven span", "caption": "Its duration covers the simulated cook time."}, {"icon": "image", "label": "Same trace ID", "caption": "Join the two steps by ID before you compare them."}]}]
mapping: ["trace", "span", "log", "service"]
mistakes: [{"title": "Two messages look close in time.", "notice": "Match their trace ID before treating them as one request."}, {"title": "Add the child time to its parent time.", "notice": "The counter was waiting on the oven, so the parent already includes that wait."}]
mnemonic: "One ticket, many stops."
rule: "Carry the same trace ID and measure each operation separately."
recap: ["A trace describes one request.", "Spans describe timed work.", "Shared context connects work across apps."]
reference: {"url": "learning-paths/kubernetes-roadmap/observability/index.html", "title": "Observability and troubleshooting"}
docs: "https://opentelemetry.io/docs/concepts/signals/traces/"
lab_files: ["assets/examples/kubernetes-course/observability/pizza-trace.py", "assets/examples/kubernetes-course/observability/pizza-trace.yaml"]
lab: |
  Save both files together. If you have no local curl, use your browser for the request and compare the generated ID in both log outputs.

  ```bash
  kubectl --context=pizza-lab -n default create configmap pizza-trace-code --from-file=pizza-trace.py
  kubectl --context=pizza-lab -n default apply -f pizza-trace.yaml
  kubectl --context=pizza-lab -n default wait --for=condition=Ready pod/pizza-counter pod/pizza-oven --timeout=180s
  kubectl --context=pizza-lab -n default port-forward service/pizza-counter 8091:8080
  ```

  Expected evidence

  ```text
  Forwarding from 127.0.0.1:8091 -> 8080
  ```

  The first line puts code in a ConfigMap. Apply starts two apps and Services. Wait checks health. Port-forward opens a local connection. While it runs, send one request from a second terminal.

  ```bash
  curl -H "X-Trace-Id: order-42" http://127.0.0.1:8091/
  kubectl --context=pizza-lab -n default logs pizza-counter
  kubectl --context=pizza-lab -n default logs pizza-oven
  ```

  On Windows use `curl.exe` if PowerShell maps curl to a different command. Expect `order accepted`, then matching entries like these. Times vary.

  ```text
  trace=order-42 span=counter duration_ms=87
  trace=order-42 span=oven duration_ms=80
  ```

  The header sets the ID. Each logs command finds one app’s timed step. Stop port-forward with Ctrl+C.

  ### Clean up

  ```bash
  kubectl --context=pizza-lab -n default delete -f pizza-trace.yaml
  kubectl --context=pizza-lab -n default delete configmap pizza-trace-code
  ```
---

## Follow the same order across apps

A record of one request across programs is a **trace**. The request shares one **trace ID**. A timed operation within that trace is a **span**.

Passing the shared ID and other information between programs is **context propagation**. A web header can carry that information.

<!-- second-diagram -->

## Connect the steps before comparing them

The practice app writes trace-like timing data to logs. A full tracing system records parent and child spans and exports them for visual inspection.

**OpenTelemetry** supplies common ways to record and send this data. Avoid putting private order details into identifiers or span attributes.
