---
objectives: ["Keep a reusable base and a small environment-specific edit.", "Render and apply the selected overlay."]
story: ["The training counter needs extra workers on practice day. The usual menu stays the same.", "Copies of the entire recipe sheet would make it easy to fix only one copy by accident."]
diagrams: [{"title": "Combine a base and an edit", "description": "The original is readable Kubernetes YAML.", "steps": [{"icon": "image", "label": "Base plan", "caption": "Defines the counter Deployment with one replica."}, {"icon": "image", "label": "Practice overlay", "caption": "Changes just its replica count."}, {"icon": "api", "label": "Rendered plan", "caption": "Contains one Deployment asking for two replicas."}]}, {"title": "Review the final form", "description": "Both the base and the overlay can be rendered.", "steps": [{"icon": "api", "label": "Render base", "caption": "Baseline count stays one."}, {"icon": "api", "label": "Render practice", "caption": "The output changes to two."}, {"icon": "pod", "label": "Apply practice", "caption": "The cluster receives the selected rendered plan."}]}]
mapping: ["kustomize", "overlay", "deployment"]
mistakes: [{"title": "kubectl apply -f points to kustomization.yaml.", "notice": "Use -k with its directory to render then apply."}, {"title": "A second folder is called practice but output is still one replica.", "notice": "Compare the two renders and the name in the replica edit."}]
mnemonic: "Keep the recipe, layer the edits."
rule: "Keep common parts in the base and render the chosen overlay to verify its changes."
recap: ["A base holds common resources.", "An overlay describes only the differences.", "kubectl kustomize previews the result."]
reference: {"url": "learning-paths/kubernetes-roadmap/platform-delivery/index.html", "title": "Platform delivery"}
docs: "https://kubernetes.io/docs/tasks/manage-kubernetes-objects/kustomization/"
lab_files: ["assets/examples/kubernetes-course/delivery-and-production/kustomize/base/deployment.yaml", "assets/examples/kubernetes-course/delivery-and-production/kustomize/base/kustomization.yaml", "assets/examples/kubernetes-course/delivery-and-production/kustomize/practice/kustomization.yaml"]
lab: |
  Place the downloaded Deployment and base kustomization.yaml under pizza-kustom/base. Place the practice kustomization.yaml under pizza-kustom/practice. Both index files must have the exact name kustomization.yaml.

  ```bash
  kubectl kustomize pizza-kustom/base
  kubectl kustomize pizza-kustom/practice
  kubectl --context=pizza-lab -n default apply -k pizza-kustom/practice
  kubectl --context=pizza-lab -n default rollout status deploy/pizza-kustom --timeout=180s
  kubectl --context=pizza-lab -n default get deploy pizza-kustom
  ```

  Expected evidence

  ```text
  base: replicas: 1
  practice: replicas: 2
  pizza-kustom   2/2
  ```

  The first two commands render without applying. Apply -k uses the overlay. Rollout and get check the Deployment actually reaches its target.

  ### Clean up

  ```bash
  kubectl --context=pizza-lab -n default delete -k pizza-kustom/practice
  ```
---

## Put common rules in one place

A tool called **Kustomize** starts with ordinary resource files. The reusable set is a **base**.

A set of edits for one environment is an **overlay**. In this example it changes only the replica count.

<!-- second-diagram -->

## Inspect the completed edit

One overlay can adjust names, labels, images or other fields. Render the exact folder you plan to apply.

The Kubernetes API receives the final objects. It does not store the overlay as a separate workload.
