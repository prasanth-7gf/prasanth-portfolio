---
objectives: ["Put tags on Pods and find Pods that match a rule.","See what happens when a tag changes."]
story: ["The counter puts a red tag on trays for pickup. Another tray carries a tag for prep.","A worker can ask for pickup trays without memorizing their names. The matching rule reads the tags."]
diagrams: [{"title":"Give each tray a useful tag","description":"The key names a category. Its value names a choice.","steps":[{"icon":"pod","label":"counter-tray","caption":"Carries station=counter."},{"icon":"image","label":"station=counter","caption":"The key is station. Its value is counter."},{"icon":"api","label":"Select station=counter","caption":"Only the matching tray is returned."}]},{"title":"Change a tag and run the same rule","description":"The label changes; the Pod keeps its name.","steps":[{"icon":"pod","label":"prep-tray","caption":"Starts with station=prep and stays out of the counter result."},{"icon":"image","label":"Update label","caption":"Change station to counter."},{"icon":"api","label":"Run the selector again","caption":"Both Pods now match station=counter."}]}]
mapping: ["pod","label","selector"]
lab: |
  ### Tag two trays
  
  Run these commands in the `pizza-lab` cluster. Each command creates one practice Pod.
  
  ```bash
  kubectl --context=pizza-lab -n default run counter-tray --image=nginx:1.28-alpine --labels=station=counter
  kubectl --context=pizza-lab -n default run prep-tray --image=nginx:1.28-alpine --labels=station=prep
  kubectl --context=pizza-lab -n default get pods -l station=counter --show-labels
  ```
  
  `--labels` writes the tag as you create the Pod. `-l` filters the list by a matching rule. `--show-labels` prints the tags.
  
  ```text
  NAME           READY   STATUS    RESTARTS   AGE   LABELS
  counter-tray   1/1     Running   0          8s    station=counter
  ```
  
  The status may still be starting. The important part is that only `counter-tray` matches.
  
  ### Move the prep tray into the counter group
  
  ```bash
  kubectl --context=pizza-lab -n default label pod prep-tray station=counter --overwrite
  kubectl --context=pizza-lab -n default get pods -l station=counter --show-labels
  ```
  
  `--overwrite` permits replacing the old value. Both tray names should now appear, each with `station=counter`.
  
  Try `-l "station in (counter,prep)"` for either value. A comma between separate conditions means both conditions must match.
  
  ### Clean up
  
  ```bash
  kubectl --context=pizza-lab -n default delete pod counter-tray prep-tray
  ```
  
  Expect two deleted Pod messages.
mistakes: [{"title":"The selector returns no results.","notice":"List the Pods with --show-labels. Check the spelling and the namespace."},{"title":"Thinking a label only changes appearance.","notice":"Services and controllers can use labels. Check who matches a label before editing it on a shared cluster."}]
mnemonic: "Tag first, match next."
rule: "A selector finds resources whose labels fit its rule."
recap: ["A label has a key and value.","A selector matches resources by label.","Changing a label can change which groups see a Pod."]
reference: {"url":"learning-paths/kubernetes-delivery/trace-a-request/index.html","title":"How Services use labels"}
docs: "https://kubernetes.io/docs/concepts/overview/working-with-objects/labels/"
---

## Why group trays by tags?

A name identifies one tray. A **label** is a small key and value that let many trays share a group. A matching rule is called a **selector**.

A rule that says `station=counter` matches only trays with that key and value.

<!-- second-diagram -->

Labels do not have to be unique. Services and some controllers use their own selectors to find matching Pods.

### What breaks if the tags are wrong?

The pickup counter cannot find a ready tray when its tag says prep. Check what the rule matches before blaming the cook.
