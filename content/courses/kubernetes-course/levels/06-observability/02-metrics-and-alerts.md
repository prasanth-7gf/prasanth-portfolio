---
objectives: ["Read a container resource measurement.", "Test an alert rule against sample order counts."]
story: ["The manager needs a count of late orders across the whole shift. Reading each note takes too long.", "A single late order should not wake the manager every time the kitchen is quiet."]
diagrams: [{"title": "Measure an outcome", "description": "Repeated readings show a trend.", "steps": [{"icon": "container", "label": "Order result", "caption": "The app records a count for each result."}, {"icon": "api", "label": "Five-minute rate", "caption": "Prometheus measures how quickly counts grow."}, {"icon": "api", "label": "Threshold", "caption": "Compare the error rate with the total rate."}]}, {"title": "Give the signal time", "description": "A rule can wait for a problem to continue.", "steps": [{"icon": "api", "label": "Condition true", "caption": "The error share crosses the threshold."}, {"icon": "api", "label": "Pending alert", "caption": "The condition must stay true for five minutes."}, {"icon": "api", "label": "Firing alert", "caption": "The rule can now send a notification through its alerting system."}]}]
mapping: ["metric", "alert", "metrics-server"]
mistakes: [{"title": "Divide failed orders by successful orders.", "notice": "The denominator includes both successful and failed orders."}, {"title": "Treat kubectl top as a request dashboard.", "notice": "It shows resource usage, so measure user outcomes separately."}]
mnemonic: "Count, compare, wait."
rule: "Alert on a meaningful rate over a useful time window."
recap: ["Metrics report measured numbers.", "An error ratio divides failed attempts by all eligible attempts.", "An alert can wait for a sustained failure."]
reference: {"url": "learning-paths/kubernetes-roadmap/observability/index.html", "title": "Observability and troubleshooting"}
docs: "https://prometheus.io/docs/prometheus/latest/configuration/alerting_rules/"
lab_files: ["assets/examples/kubernetes-course/observability/pizza-alerts.yml", "assets/examples/kubernetes-course/observability/pizza-alerts.test.yml"]
lab: |
  Use [promtool](https://prometheus.io/docs/prometheus/latest/command-line/promtool/) from the Prometheus distribution. Save the two files in one folder.

  ```bash
  promtool check rules pizza-alerts.yml
  promtool test rules pizza-alerts.test.yml
  ```

  ```text
  SUCCESS
  ```

  The first command checks rule syntax. The second supplies counts that grow by 12 errors and 108 successes per minute. The alert should fire. Change the error increment to 1 and remove the expected alert entry to test quiet behaviour.

  For a separate resource measurement in your main practice cluster, use the Metrics Server setup from Level 4.

  ```bash
  kubectl --context=pizza-lab top nodes
  kubectl --context=pizza-lab -n default top pods
  ```

  Look for CPU and memory columns. Allow time for metrics to arrive. The alert files do not install Prometheus.

  ### Clean up

  Remove the two practice files if you no longer need them. No cluster resources were created.
---

## Count instead of reading every line

A number measured over time is a **metric**. A count that only rises until it is reset is a **counter**.

A tool that collects and queries metrics is **Prometheus**. An **alert** signals when a condition still needs attention.

<!-- second-diagram -->

## Check both the signal and the volume

The rule compares the rate of failed orders with the rate of all orders. The added traffic requirement helps avoid waking people for tiny samples.

Kubernetes resource metrics answer a different question. With Metrics Server installed, `kubectl top` shows recent CPU and memory use. It does not report pizza order outcomes.
