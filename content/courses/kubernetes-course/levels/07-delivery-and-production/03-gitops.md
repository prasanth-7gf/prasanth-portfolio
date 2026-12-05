---
objectives: ["Compare a reviewed file with a changed live Deployment.", "Explain how Argo CD or Flux can repeat that check."]
story: ["The approved shift plan says two workers. Someone changes the live roster to one.", "Without a check against the plan, the mistake can outlive the person who made it."]
diagrams: [{"title": "Two versions of the plan", "description": "The controller compares an approved source with live state.", "steps": [{"icon": "image", "label": "Git revision", "caption": "Holds the reviewed plan."}, {"icon": "api", "label": "Reconciler", "caption": "Compares desired and actual state."}, {"icon": "pod", "label": "Live state", "caption": "A manual change can create a difference called drift."}]}, {"title": "Choose how to handle drift", "description": "The controller can report a difference or correct it when configured.", "steps": [{"icon": "api", "label": "Detect difference", "caption": "Show a live change against the source."}, {"icon": "api", "label": "Sync decision", "caption": "Use manual sync or configured automatic reconciliation."}, {"icon": "pod", "label": "Verify result", "caption": "Check both sync status and application health."}]}]
mapping: ["gitops", "desired-state", "deployment"]
mistakes: [{"title": "Sync success proves the app serves requests.", "notice": "Check readiness and test a request after sync."}, {"title": "A manual fix keeps being undone.", "notice": "Change the source, or coordinate the emergency change with the reconciliation policy."}]
mnemonic: "Review, compare, reconcile."
rule: "Make the durable edit in Git and verify both sync and health."
recap: ["Git can hold the approved state.", "Drift means running state differs from the source.", "Reconciliation brings the two back together."]
reference: {"url": "learning-paths/kubernetes-roadmap/platform-delivery/index.html", "title": "Platform delivery"}
docs: "https://argo-cd.readthedocs.io/en/stable/user-guide/auto_sync/"
lab_files: ["assets/examples/kubernetes-course/delivery-and-production/pizza-plan.yaml"]
lab: |
  Use the downloaded file as a stand-in for a reviewed Git revision. The commands act as the reconciliation loop. No controller is required for this lab.

  ```bash
  kubectl --context=pizza-lab -n default apply -f pizza-plan.yaml
  kubectl --context=pizza-lab -n default rollout status deploy/pizza-plan --timeout=180s
  kubectl --context=pizza-lab -n default scale deploy/pizza-plan --replicas=1
  kubectl --context=pizza-lab -n default diff -f pizza-plan.yaml
  kubectl --context=pizza-lab -n default apply -f pizza-plan.yaml
  kubectl --context=pizza-lab -n default rollout status deploy/pizza-plan --timeout=180s
  kubectl --context=pizza-lab -n default get deploy pizza-plan
  ```

  Expected evidence

  ```text
  -  replicas: 1
  +  replicas: 2
  pizza-plan   2/2
  ```

  Apply sets two replicas. Scale creates drift. Diff shows the detected change and normally exits with code 1 when differences exist. Apply reconciles it. Get verifies both replicas are ready. These lines are separate commands.

  ### Clean up

  ```bash
  kubectl --context=pizza-lab -n default delete -f pizza-plan.yaml
  ```
---

## Make the reviewed plan the source

Files in a history of changes describe the **desired state**. **GitOps** uses that source and a controller to reconcile the running system.

A difference between the approved and actual system is **drift**. A direct change may be reported or reverted, depending on the rules.

<!-- second-diagram -->

## Separate detecting the change from correcting it

**Argo CD** and **Flux** are GitOps tools. Argo CD compares an Application with its source. Automated sync and self-healing are configurable.

Flux controllers fetch sources and reconcile objects such as Kustomizations. In both tools, deleting objects removed from the source needs the relevant prune setting and care.
