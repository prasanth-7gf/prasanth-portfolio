---
objectives: ["Write a reliability target with a time window.", "Calculate how many bad outcomes that target allows."]
story: ["The restaurant promises that nearly all orders get through. The manager must say what nearly means.", "Without a shared measure, a cook may report a healthy oven while customers cannot place orders."]
diagrams: [{"title": "Define what counts", "description": "Use a measurement customers can feel.", "steps": [{"icon": "network", "label": "Eligible order", "caption": "Count each real attempt in the time window."}, {"icon": "api", "label": "Good result", "caption": "Count attempts that meet your success definition."}, {"icon": "api", "label": "Good divided by total", "caption": "Calculate the rate and compare it with the goal."}]}, {"title": "A worked error budget", "description": "Compare actual bad outcomes with the amount the target allows.", "steps": [{"icon": "api", "label": "1,000 attempts", "caption": "Measure all eligible orders."}, {"icon": "image", "label": "5 allowed failures", "caption": "A 99.5% goal allows a 0.5% failure share."}, {"icon": "api", "label": "8 actual failures", "caption": "The target is missed in this example."}]}]
mapping: ["sli", "slo", "error-budget", "metric"]
mistakes: [{"title": "Use Pod uptime as the order success fraction.", "notice": "A Pod can look healthy while its users see errors."}, {"title": "Use a target with no window.", "notice": "Write the length and how the window is advanced."}]
mnemonic: "Count what customers feel."
rule: "Define a good event, a total, a window, and a target."
recap: ["An SLI is the measurement.", "An SLO is its target.", "An error budget measures the allowed bad outcomes."]
reference: {"url": "learning-paths/kubernetes-roadmap/observability/index.html", "title": "Observability and troubleshooting"}
docs: "https://sre.google/sre-book/service-level-objectives/"
lab_files: ["assets/examples/kubernetes-course/observability/pizza-slo.py"]
lab: |
  Download the small calculator. Use the Python command for your system, such as py on Windows or python3 on macOS or Linux. The example models one full measurement window.

  ```bash
  python3 pizza-slo.py
  ```

  Expected evidence

  ```text
  Success: 99.20%
  Target: 99.50%
  Allowed bad orders: 5
  Bad orders observed: 8
  Target missed
  ```

  The script divides good by total. It multiplies the remaining fraction by total for the failure allowance. Change good to 996 and run it again. Expect Target met.

  ### Clean up

  No cluster objects were created.
---

## Measure the result people care about

A measurement of service behaviour is a **service level indicator**, or **SLI**. Ours is the share of accepted order requests over the last 30 days.

A goal for that measurement is a **service level objective**, or **SLO**. For example, accept 99.5% of eligible requests over a rolling 30 days.

<!-- second-diagram -->

## Use the allowed misses to guide work

The number or share of bad results the target allows is an **error budget**. It can help a team decide when to slow ship speed and fix reliability.

Choose how to count retries, invalid inputs, and periods with no traffic. Write it down so the calculation stays consistent.
