---
objectives: ["Trace one browser request to the Pod that answered.","Find and repair a Service with no matching backends."]
story: ["A guest asks for a menu and writes a ticket number on the order. The kitchen writes that number down when it answers.","If the guest gets no reply, the manager can check the door, the counter, and the station in order."]
diagrams: [{"title":"Track the browser's request","description":"Follow the local route, the Service, and the Pod.","steps":[{"icon":"network","label":"Browser","caption":"Request /menu using the local Minikube URL."},{"icon":"node","label":"Minikube entrance","caption":"The URL reaches the NodePort Service, sometimes through a local tunnel."},{"icon":"network","label":"Service and EndpointSlices","caption":"The selector points to available backend Pods."},{"icon":"pod","label":"NGINX Pod","caption":"The app returns its Pod name and logs the request."}]},{"title":"Narrow a broken path","description":"Use evidence to stop at the first stage that fails.","steps":[{"icon":"network","label":"Can the client reach the entrance?","caption":"Check the URL, port, and local tunnel."},{"icon":"api","label":"Does the Service have backends?","caption":"Check its selector and the EndpointSlices."},{"icon":"pod","label":"Did a Pod receive the request?","caption":"Look for the ticket in the app logs."}]}]
mapping: ["service","node-port","endpoint-slice","target-port","request-log"]
lab_files: ["assets/examples/kubernetes-course/networking/pizza-network.yaml","assets/examples/kubernetes-course/networking/pizza-exposure.yaml"]
lab: |
  ### Follow one unique ticket
  
  ```bash
  kubectl --context=pizza-lab apply -f pizza-network.yaml
  kubectl --context=pizza-lab -n pizza-net rollout status deployment/pizza-menu --timeout=180s
  kubectl --context=pizza-lab apply -f pizza-exposure.yaml
  minikube -p pizza-lab service pizza-node -n pizza-net --url
  ```
  
  Copy the printed URL and add `/menu?ticket=level2-check`. Keep the terminal open if Minikube uses a tunnel. Open that address in your browser.
  
  ```text
  Pizza menu from pizza-menu-6fff897d69-4cstj
  ```
  
  Use the response to identify the Pod. In another terminal, read the last lines from both backend Pods.
  
  ```bash
  kubectl --context=pizza-lab -n pizza-net get pods -l app=pizza-menu -o wide
  kubectl --context=pizza-lab -n pizza-net get endpointslice -l kubernetes.io/service-name=pizza-node
  kubectl --context=pizza-lab -n pizza-net logs -l app=pizza-menu --prefix=true --tail=20
  ```
  
  Find the log line containing `GET /menu?ticket=level2-check` and status `200`. The log prefix adds the Pod name, which should match the response you saw.
  
  ### Repair an empty counter
  
  Create a temporary ClusterIP Service with an app selector that matches no Pod.
  
  ```bash
  kubectl --context=pizza-lab -n pizza-net create service clusterip pizza-check --tcp=8080:80
  kubectl --context=pizza-lab -n pizza-net describe service pizza-check
  kubectl --context=pizza-lab -n pizza-net get pods --show-labels
  ```
  
  Look for `Selector: app=pizza-check` and `Endpoints: <none>`. The ready app Pods are labeled `app=pizza-menu`.
  
  ```bash
  kubectl --context=pizza-lab -n pizza-net set selector service/pizza-check app=pizza-menu
  kubectl --context=pizza-lab -n pizza-net get endpointslice -l kubernetes.io/service-name=pizza-check
  ```
  
  The selector now matches. After the controller updates the slice, expect addresses for the menu Pods at app port 80.
  
  ### Clean up
  
  Stop the local tunnel with Ctrl+C. Delete the temporary counter and the two public-entry practice Services.
  
  ```bash
  kubectl --context=pizza-lab -n pizza-net delete service pizza-check
  kubectl --context=pizza-lab delete -f pizza-exposure.yaml
  ```
  
  If you are done with the level, run `kubectl --context=pizza-lab delete namespace pizza-net` to remove this level's dedicated namespace and app.
mistakes: [{"title":"Checking only one Pod's logs.","notice":"The Service has two backends. Use the label selector and read the Pod name included in the prefix."},{"title":"Changing the Deployment when the Service has no backends.","notice":"Compare the Service selector with the ready Pod labels. Fix the missing match first."}]
mnemonic: "Door, counter, tray, receipt."
rule: "Trace one request and use a piece of evidence at every hop."
recap: ["The browser URL must reach the Service's entry path.","Selectors and EndpointSlices show which backends the Service can reach.","A tagged request and serving Pod log can confirm which backend answered."]
reference: {"url":"learning-paths/kubernetes-delivery/trace-a-request/index.html","title":"Troubleshoot a Service route"}
docs: "https://kubernetes.io/docs/tasks/debug/debug-application/debug-service/"
---

## Why trace one request at a time?

A reply can fail at many places. Pick one request you can recognize and follow it. In our pizza shop, the ticket number ties the order to the receipt.

A **request log** records work a server received. The app's menu response also gives the serving Pod's name. Together they can prove where the request went.

<!-- second-diagram -->

First check the address the browser uses. Next check the Service and ready backends. Finally, look for the ticket in the Pod logs.

### What breaks when the rule selects nothing?

The front door opens and the counter exists, but it has no trays to offer. Compare the selector with real Pod labels before changing the app.
