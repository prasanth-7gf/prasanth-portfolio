---
objectives: ["Choose the probe that matches a health question.","See a readiness failure leave a container running and a liveness failure restart it."]
story: ["A cook needs time to heat the oven. Once the oven starts, the counter needs to know whether to send more orders. The manager also checks whether the cook is stuck.","Those are three different questions. One answer should not decide all three actions."]
diagrams: [{"title":"Ask in the right order","description":"A startup probe is a gate for the other two probes.","steps":[{"icon":"container","label":"Startup","caption":"Has this app finished starting?"},{"icon":"api","label":"Readiness","caption":"Can the app accept requests now?"},{"icon":"api","label":"Liveness","caption":"Should this app keep running as it is?"}]},{"title":"Watch the different outcomes","description":"A temporary traffic problem and a stuck app need different actions.","steps":[{"icon":"pod","label":"Readiness fails","caption":"A running Pod can become unready without a restart."},{"icon":"network","label":"Service routing","caption":"Ready endpoints are normally used for new traffic."},{"icon":"container","label":"Liveness fails","caption":"Repeated failures can lead the kubelet to restart the container."}]}]
mapping: ["startup-probe","readiness-probe","liveness-probe","endpoint-slice"]
lab_file: "assets/examples/kubernetes-course/scaling/pizza-probes.yaml"
lab: |
  ### Wait for startup
  
  ```bash
  kubectl --context=pizza-lab -n default apply -f pizza-probes.yaml
  kubectl --context=pizza-lab -n default wait --for=condition=Ready pod/pizza-probe-cook --timeout=180s
  kubectl --context=pizza-lab -n default get pod pizza-probe-cook
  ```
  
  The lab uses files as health signals. At startup the app waits eight seconds, then makes its three marker files. The ready row should start at `1/1` and `0` restarts.
  
  ### Make only the readiness check fail
  
  ```bash
  kubectl --context=pizza-lab -n default exec pizza-probe-cook -- rm /tmp/ready
  kubectl --context=pizza-lab -n default wait --for=condition=Ready=false pod/pizza-probe-cook --timeout=45s
  kubectl --context=pizza-lab -n default get pod pizza-probe-cook
  ```
  
  ```text
  NAME               READY   STATUS    RESTARTS
  pizza-probe-cook   0/1     Running   0
  ```
  
  Restore the readiness file with `kubectl --context=pizza-lab -n default exec pizza-probe-cook -- touch /tmp/ready`. A Service would normally avoid sending new connections to the unready endpoint during that time.
  
  ### Make the app look stuck
  
  ```bash
  kubectl --context=pizza-lab -n default exec pizza-probe-cook -- rm /tmp/alive
  kubectl --context=pizza-lab -n default get pod pizza-probe-cook -w
  ```
  
  Watch the `RESTARTS` count increase. The startup script makes the marker files again. Press Ctrl+C when the Pod is Ready again.
  
  ### Clean up
  
  ```bash
  kubectl --context=pizza-lab -n default delete -f pizza-probes.yaml
  ```
mistakes: [{"title":"Treating Running as Ready.","notice":"Check the READY column. It can be 0/1 while the phase is Running."},{"title":"Using liveness to test an unreliable remote service.","notice":"That could restart a healthy local app repeatedly. Design the check around a restart that can actually help."}]
mnemonic: "Start, serve, survive."
rule: "Startup protects boot, readiness controls serving, and liveness catches work that needs a restart."
recap: ["Startup must pass before the other configured probes run.","Failed readiness can stop new traffic without restarting the container.","Repeated liveness failures can restart a container."]
reference: {"url":"learning-paths/kubernetes-delivery/diagnose-a-pod/index.html","title":"Read readiness and restart evidence"}
docs: "https://kubernetes.io/docs/concepts/configuration/liveness-readiness-startup-probes/"
---

## Measure the right kind of health

A **startup probe** checks that the app has booted. A **readiness probe** checks whether the Pod should take new requests. A **liveness probe** checks whether the running app needs a restart.

These checks can use an HTTP request, a connection, or a small command. This lab uses commands so you can change one condition at a time.

<!-- second-diagram -->

Probe timing matters. A slow boot needs a startup window. A temporary loss of readiness can be a useful signal during recovery.
