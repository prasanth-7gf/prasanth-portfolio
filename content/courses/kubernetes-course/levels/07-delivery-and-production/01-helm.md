---
objectives: ["Render a chart into ordinary Kubernetes YAML.", "Install, upgrade and remove a named release."]
story: ["Two kitchens need the same counter with different staffing. Copying the whole plan makes small changes hard to track.", "The manager wants one plan with a few blanks that each kitchen can fill."]
diagrams: [{"title": "From recipe pack to Kubernetes objects", "description": "Helm fills chart templates with selected settings.", "steps": [{"icon": "image", "label": "Chart", "caption": "Contains metadata, templates and default values."}, {"icon": "api", "label": "Render", "caption": "Combine the templates and chosen values."}, {"icon": "pod", "label": "Release", "caption": "Helm records the named installation and revision."}]}, {"title": "A change produces a new release revision", "description": "Preview the requested change before sending it.", "steps": [{"icon": "image", "label": "Change replicas", "caption": "Choose a new staffing value."}, {"icon": "api", "label": "Review rendered YAML", "caption": "Inspect the generated Deployment."}, {"icon": "pod", "label": "Upgrade", "caption": "Helm applies the change and records it."}]}]
mapping: ["helm", "helm-chart", "helm-release", "deployment"]
mistakes: [{"title": "helm template showed a valid manifest, so the Pods must be Ready.", "notice": "Check the Deployment rollout after installation."}, {"title": "The template file is next to Chart.yaml.", "notice": "Move it into templates so Helm renders it."}]
mnemonic: "Pack, preview, release."
rule: "Render the chart, review the new state, then install or upgrade a named release."
recap: ["A chart packages templates and defaults.", "Helm fills the templates with values.", "A release records an installation and revisions."]
reference: {"url": "learning-paths/kubernetes-roadmap/platform-delivery/index.html", "title": "Platform delivery"}
docs: "https://helm.sh/docs/helm/helm_template/"
lab_files: ["assets/examples/kubernetes-course/delivery-and-production/Chart.yaml", "assets/examples/kubernetes-course/delivery-and-production/values.yaml", "assets/examples/kubernetes-course/delivery-and-production/helm-counter.yaml"]
lab: |
  Install Helm. Make a chart folder named pizza-chart. Put Chart.yaml and values.yaml in it. Put helm-counter.yaml in its templates subfolder.

  ```bash
  helm lint ./pizza-chart
  helm template pizza-helm ./pizza-chart
  helm --kube-context pizza-lab upgrade --install pizza-helm ./pizza-chart -n default
  helm --kube-context pizza-lab upgrade pizza-helm ./pizza-chart -n default --set replicas=2
  kubectl --context=pizza-lab -n default rollout status deployment/pizza-helm --timeout=180s
  helm --kube-context pizza-lab history pizza-helm -n default
  ```

  Expected evidence

  ```text
  replicas: 1 (in the original render)
  deployment "pizza-helm" successfully rolled out
  REVISION 1 ... superseded
  REVISION 2 ... deployed
  ```

  Lint checks the package. Template fills the values. The first upgrade installs the release if absent. The second requests two Pods. Rollout checks the result. History lists changes. If desired, use `helm --kube-context pizza-lab rollback pizza-helm 1 -n default` and check again.

  ### Clean up

  ```bash
  helm --kube-context pizza-lab uninstall pizza-helm -n default
  ```
---

## Reuse the plan without copying the whole thing

A package with fill-in-the-blank Kubernetes YAML is called a **chart**. A tool called **Helm** renders the blanks with chosen values.

A named installation of a chart is a **release**. More than one release can come from the same chart.

<!-- second-diagram -->

## Review what will reach the API

Helm’s templates can build complex YAML. `helm template` lets you inspect the output before installing. A successful render does not check whether the cluster accepts or runs it.

A release records revisions. You can inspect the history and choose a revision to roll back. Data migrations still need their own recovery plan.
