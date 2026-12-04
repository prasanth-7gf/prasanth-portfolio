---
objectives: ["Follow a rolling update from one ReplicaSet version to another.","Roll back a practice change and prove the old setting returned."]
story: ["The kitchen wants to start a new menu. A shift manager opens a new tray with the updated instructions while the old trays keep serving.","If the new menu causes trouble, the manager can bring back the earlier recipe."]
diagrams: [{"title":"Change a running app in steps","description":"The Deployment moves Pods from an old template to a new one.","steps":[{"icon":"pod","label":"Old shift","caption":"Two v1 Pods are available."},{"icon":"api","label":"New revision","caption":"A change to the Pod template starts a new ReplicaSet for v2."},{"icon":"pod","label":"Rolling update","caption":"The controller adds new Pods and removes old ones in stages."},{"icon":"pod","label":"New shift","caption":"Two v2 Pods are available after the rollout finishes."}]},{"title":"Return to an earlier template","description":"A rollback restores a saved template when its revision is available.","steps":[{"icon":"api","label":"Read history","caption":"Find the rollout's saved revisions."},{"icon":"api","label":"Undo","caption":"Request the earlier Pod template."},{"icon":"pod","label":"Verify","caption":"Wait for the rollout and confirm the template now says v1."}]}]
mapping: ["deployment","replicaset","revision","rolling-update","rollback"]
lab: |
  ### Start version 1
  
  Download `pizza-deployment.yaml`. It asks for two Pods and sets `MENU_VERSION` to `v1`. A **readiness check** tells Kubernetes when a Pod is ready to receive traffic.
  
  ```bash
  kubectl --context=pizza-lab -n default apply -f pizza-deployment.yaml
  kubectl --context=pizza-lab -n default rollout status deployment/pizza-release --timeout=180s
  kubectl --context=pizza-lab -n default get rs -l app=pizza-release
  ```
  
  `rollout status` waits for the requested update to finish. `get rs` lists the ReplicaSets for this app.
  
  ```text
  deployment.apps/pizza-release created
  deployment "pizza-release" successfully rolled out
  NAME                       DESIRED   CURRENT   READY
  pizza-release-...          2         2         2
  ```
  
  The ReplicaSet name has a generated suffix.
  
  ### Roll out a template change
  
  ```bash
  kubectl --context=pizza-lab -n default set env deployment/pizza-release MENU_VERSION=v2
  kubectl --context=pizza-lab -n default rollout status deployment/pizza-release --timeout=180s
  kubectl --context=pizza-lab -n default rollout history deployment/pizza-release
  kubectl --context=pizza-lab -n default get deployment pizza-release -o "custom-columns=NAME:.metadata.name,MENU:.spec.template.spec.containers[0].env[0].value"
  ```
  
  `set env` changes a value the container receives. The change starts a new rollout because it alters the Pod template. The menu label is a practice setting; NGINX serves the same page.
  
  ```text
  NAME            MENU
  pizza-release   v2
  ```
  
  ### Roll back and prove it
  
  ```bash
  kubectl --context=pizza-lab -n default rollout undo deployment/pizza-release
  kubectl --context=pizza-lab -n default rollout status deployment/pizza-release --timeout=180s
  kubectl --context=pizza-lab -n default get deployment pizza-release -o "custom-columns=NAME:.metadata.name,MENU:.spec.template.spec.containers[0].env[0].value"
  ```
  
  `undo` requests the previous revision. Read the template again after the rollout succeeds.
  
  ```text
  NAME            MENU
  pizza-release   v1
  ```
  
  On a shared team, update the source manifest or release definition too. Otherwise another apply can reintroduce the unwanted template.
  
  ### Clean up
  
  ```bash
  kubectl --context=pizza-lab -n default delete -f pizza-deployment.yaml
  ```
  
  Expect `deployment.apps "pizza-release" deleted`.
lab_file: "assets/examples/kubernetes-course/core-concepts/pizza-deployment.yaml"
mistakes: [{"title":"Assuming rollout status checks business behavior.","notice":"It checks rollout progress. Also send a real request or check application metrics before trusting a release."},{"title":"Expecting a rollback to reverse data changes.","notice":"A Deployment rollback restores a Pod template. It cannot undo a database or message already written."}]
mnemonic: "Change, watch, verify."
rule: "A rollout moves between Pod templates. A rollback requests an earlier saved template."
recap: ["A Deployment manages ReplicaSets for application versions.","Changing the Pod template starts a rollout.","A rollback restores a saved template. Verify the app afterward."]
reference: {"url":"learning-paths/kubernetes-delivery/read-the-rollout/index.html","title":"Inspect and operate a rollout"}
docs: "https://kubernetes.io/docs/concepts/workloads/controllers/deployment/"
---

## Why manage a change in stages?

A **Deployment** is the shift manager. It manages ReplicaSets for the app. A saved version of the Pod template is a **revision**.

A **rolling update** moves toward the new template in stages. In this lab, `maxSurge: 1` allows one extra Pod. `maxUnavailable: 0` asks the rollout to preserve its available count.

<!-- second-diagram -->

A **rollback** asks for an earlier saved template. Watch the new rollout finish and check the actual setting.

### What breaks if the kitchen swaps every tray at once?

The counter can have nothing ready while the new trays start. A staged rollout can reduce that gap. Correct checks and enough capacity still matter.
