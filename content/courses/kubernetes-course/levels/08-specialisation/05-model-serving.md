---
objectives: ["Make a request to a simple prediction endpoint.", "Check availability, latency and model quality separately."]
story: ["The order board predicts how long a pizza will take. The food is safe even if the prediction is late.", "A monitor can say that the board responds, while its wait estimates are getting worse."]
diagrams: [{"title": "Turn a request into a prediction", "description": "A running server applies a fixed version of a model to new input.", "steps": [{"icon": "network", "label": "Send queue size", "caption": "The client requests an estimate."}, {"icon": "container", "label": "Check and calculate", "caption": "The server validates input and applies the model weights."}, {"icon": "image", "label": "Estimate and version", "caption": "The reply records the prediction and the model version."}]}, {"title": "Watch three different outcomes", "description": "A Ready Pod can still give bad predictions.", "steps": [{"icon": "api", "label": "Availability", "caption": "The readiness route says the server can take work."}, {"icon": "api", "label": "Latency", "caption": "Measure time and error rate for predictions."}, {"icon": "image", "label": "Quality", "caption": "Compare predictions with real observed outcomes."}]}]
mapping: ["inference", "model-server", "model-serving", "readiness-probe", "metric"]
mistakes: [{"title": "The /health reply means prediction quality is good.", "notice": "Compare estimates with real outcomes separately."}, {"title": "A small sample works on CPU so all future models will.", "notice": "Test latency and resource needs under the expected input sizes and concurrency."}]
mnemonic: "Ready, fast, accurate. Check all three."
rule: "Measure serving health and prediction quality separately for each version."
recap: ["Inference uses a model to predict from new input.", "Readiness checks the ability to accept requests.", "Tracking model version lets you compare latency and quality."]
reference: {"url": "learning-paths/kubernetes-roadmap/edge-and-ai/index.html", "title": "Edge and AI"}
docs: "https://kserve.github.io/website/docs/concepts/architecture"
lab_files: ["assets/examples/kubernetes-course/specialisation/pizza-model.py", "assets/examples/kubernetes-course/specialisation/pizza-model.yaml"]
lab: |
  Download both files. Start one CPU-only model server and make it reachable only through your local port-forward.

  ```bash
  kubectl --context=pizza-lab -n default create configmap pizza-model-code --from-file=pizza-model.py
  kubectl --context=pizza-lab -n default apply -f pizza-model.yaml
  kubectl --context=pizza-lab -n default rollout status deploy/pizza-model --timeout=180s
  kubectl --context=pizza-lab -n default port-forward service/pizza-model 8092:8080
  ```

  Create loads the script. Apply starts the model server and Service. Rollout waits for health. Port-forward opens a local test path. In a second terminal, use curl or curl.exe on Windows. You can also open either URL in a browser.

  ```bash
  curl -i "http://127.0.0.1:8092/health"
  curl -i "http://127.0.0.1:8092/predict?queue=2"
  curl -i "http://127.0.0.1:8092/predict?queue=bad"
  ```

  ```text
  HTTP/1.0 200 OK
  {"status": "ready"}
  HTTP/1.0 200 OK
  {"minutes": 13.0, "model": "demo-v1"}
  HTTP/1.0 400 Bad Request
  ```

  The first request checks readiness. The second uses two waiting orders. The third proves bad input is rejected. Run the next line to see the version and measured prediction time.

  ```bash
  kubectl --context=pizza-lab -n default logs deploy/pizza-model
  ```

  Choose an observed wait of 15 minutes. The prediction missed by 2 minutes even though health passed. Stop port-forward with Ctrl+C.

  ### Clean up

  ```bash
  kubectl --context=pizza-lab -n default delete -f pizza-model.yaml
  kubectl --context=pizza-lab -n default delete configmap pizza-model-code
  ```
---

## Use the learned recipe on a new order

Using a model to make a prediction is called **inference**. A **model server** receives input, runs the model and sends a reply.

This lab uses a tiny linear example with fictional coefficients. It gives repeatable results on a CPU and does not train a model.

<!-- second-diagram -->

## Operate the prediction counter

**Model serving** includes shipping versions and monitoring what users get. Check the model is loaded before setting readiness. Measure response time and errors.

Track prediction quality against measured outcomes. Real platforms such as [KServe](https://kserve.github.io/website/docs/concepts/architecture) can manage model-serving deployments and features beyond this small example.
