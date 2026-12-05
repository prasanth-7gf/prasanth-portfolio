---
objectives: ["Tell rolling, canary and blue-green strategies apart.", "Switch a local Service between two ready versions."]
story: ["A new dough recipe is ready. The manager can replace cooks in shifts, serve a few trial orders, or switch the whole counter.", "If every order uses the new recipe before a test, every customer feels the same mistake."]
diagrams: [{"title": "Three ways to introduce a version", "description": "Choose how many users see the new version and when.", "steps": [{"icon": "pod", "label": "Rolling", "caption": "Replace old Pods in batches while the app remains available."}, {"icon": "network", "label": "Canary", "caption": "Give a small traffic share to the trial, then measure."}, {"icon": "network", "label": "Blue-green", "caption": "Keep both versions ready, then switch traffic."}]}, {"title": "Switch the counter in the lab", "description": "Use a stable address and change its selected version.", "steps": [{"icon": "pod", "label": "Stable and trial", "caption": "Both versions are ready and have their own preview addresses."}, {"icon": "network", "label": "Active Service", "caption": "One selector chooses the live version."}, {"icon": "api", "label": "Check and recover", "caption": "Verify the result and switch back if the new version slips."}]}]
mapping: ["deployment", "canary-release", "blue-green", "service", "readiness-probe"]
mistakes: [{"title": "One trial Pod out of ten guarantees exactly 10% of traffic.", "notice": "Connection handling and load balancing vary. Use a supported weight-based route for intentional traffic shares."}, {"title": "The switch was instant in one test, so all users must already see it.", "notice": "Wait for endpoint updates, verify several requests, and account for existing connections."}]
mnemonic: "Mix by batches, share a trial, or switch the counter."
rule: "Choose a release strategy by how you move traffic and how you can undo the change."
recap: ["Rolling updates replace Pods in batches.", "Canaries deliberately start with part of the traffic.", "Blue-green keeps a second version ready for a switch."]
reference: {"url": "learning-paths/kubernetes-roadmap/platform-delivery/index.html", "title": "Platform delivery"}
docs: "https://argo-rollouts.readthedocs.io/en/stable/concepts/"
lab_files: ["assets/examples/kubernetes-course/delivery-and-production/pizza-release.yaml"]
lab: |
  Apply the manifest to start two small versions. Then inspect the Service endpoint list.

  ```bash
  kubectl --context=pizza-lab -n default apply -f pizza-release.yaml
  kubectl --context=pizza-lab -n default wait --for=condition=Ready pod/pizza-stable pod/pizza-trial --timeout=120s
  kubectl --context=pizza-lab -n default get endpointslice -l kubernetes.io/service-name=pizza-release
  kubectl --context=pizza-lab -n default run pizza-release-check --image=busybox:1.37.0 --restart=Never -- sleep 900
  kubectl --context=pizza-lab -n default wait --for=condition=Ready pod/pizza-release-check --timeout=120s
  kubectl --context=pizza-lab -n default exec pizza-release-check -- wget -qO- http://pizza-release
  kubectl --context=pizza-lab -n default exec pizza-release-check -- wget -qO- http://pizza-trial
  ```

  ```text
  stable
  trial
  ```

  Wait checks both versions. The first wget calls the active Service. The second previews the trial directly.

  Edit only the last Service in pizza-release.yaml. Set its version selector to `trial`. Then apply and read the active address again.

  ```bash
  kubectl --context=pizza-lab -n default apply -f pizza-release.yaml
  kubectl --context=pizza-lab -n default exec pizza-release-check -- wget -qO- http://pizza-release
  ```

  Expect `trial` after EndpointSlice and network updates. Set the active Service selector back to `stable` and reapply to rehearse rollback. This lab switches all traffic.

  ### Clean up

  ```bash
  kubectl --context=pizza-lab -n default delete -f pizza-release.yaml
  kubectl --context=pizza-lab -n default delete pod pizza-release-check
  ```
---

## Limit the effect of a bad change

A **rolling update** replaces old Pods in batches. A **canary release** gives a small traffic share to the new version and checks results.

A **blue-green release** keeps two versions ready and switches the live route. The old one can stay ready for rollback.

<!-- second-diagram -->

## Separate readiness from release approval

A readiness probe says whether a Pod can take requests. A rollout check can also compare error rates, response time and correctness.

An ordinary Service selector cannot promise a percentage split. Use a supported Gateway API implementation or a rollout controller for deliberate traffic weights.
