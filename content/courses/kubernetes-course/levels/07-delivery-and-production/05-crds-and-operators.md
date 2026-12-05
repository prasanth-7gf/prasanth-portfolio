---
objectives: ["Introduce a small resource type to the API.", "Explain what a controller must do after a resource is created."]
story: ["The restaurant takes pizza orders but has no form for a batch bake. Staff keep using unrelated forms.", "A new form can capture the batch size. A manager still needs to turn it into work."]
diagrams: [{"title": "Add a new kind of order", "description": "The API learns how to store and validate instances of the new form.", "steps": [{"icon": "image", "label": "Form definition", "caption": "The CRD describes the group, name and valid fields."}, {"icon": "api", "label": "Order window", "caption": "The API serves the new type after the definition is established."}, {"icon": "image", "label": "Bake instance", "caption": "One order requests a batch of three pizzas."}]}, {"title": "A controller gives a form behaviour", "description": "A resource can exist before anyone acts on it.", "steps": [{"icon": "api", "label": "Read desired plan", "caption": "An operator watches for Bake objects."}, {"icon": "container", "label": "Do the work", "caption": "A real operator could create a Job or coordinate several steps."}, {"icon": "api", "label": "Report progress", "caption": "The status reports what happened to the order."}]}]
mapping: ["crd", "operator", "desired-state"]
mistakes: [{"title": "A CRD was installed, but nothing happened.", "notice": "Check that a compatible controller is installed and watching the type."}, {"title": "Removing the CRD is just cleanup for one object.", "notice": "A CRD deletion removes that type’s stored objects across the cluster. Only remove the dedicated lab CRD here."}]
mnemonic: "Form, request, worker, report."
rule: "A CRD defines a type; a controller supplies its behaviour."
recap: ["A CRD defines a new API resource type.", "The custom resource carries desired state.", "A controller can act and update status."]
reference: {"url": "learning-paths/kubernetes-roadmap/platform-delivery/index.html", "title": "Platform delivery"}
docs: "https://kubernetes.io/docs/concepts/extend-kubernetes/operator/"
lab_files: ["assets/examples/kubernetes-course/delivery-and-production/pizza-bakes-crd.yaml", "assets/examples/kubernetes-course/delivery-and-production/pizza-bake.yaml", "assets/examples/kubernetes-course/delivery-and-production/pizza-bake-status.yaml"]
lab: |
  Save all three files. The CRD is cluster-scoped, so use your local practice cluster with administrator permissions.

  ```bash
  kubectl --context=pizza-lab apply -f pizza-bakes-crd.yaml
  kubectl --context=pizza-lab wait --for=condition=Established crd/bakes.pizza.training --timeout=60s
  kubectl --context=pizza-lab -n default apply -f pizza-bake.yaml
  kubectl --context=pizza-lab -n default get bake lunch -o yaml
  kubectl --context=pizza-lab -n default patch bake lunch --subresource=status --type=merge --patch-file=pizza-bake-status.yaml
  kubectl --context=pizza-lab -n default get bake lunch -o yaml
  ```

  Expected evidence

  ```text
  spec:
    pies: 3
  status:
    phase: Prepared
  ```

  Apply teaches the API the new form. Wait confirms it is ready to serve. The second apply writes a Bake. Patch models a controller updating status. No pizzas or Jobs are actually created.

  ### Clean up

  ```bash
  kubectl --context=pizza-lab -n default delete -f pizza-bake.yaml
  kubectl --context=pizza-lab delete -f pizza-bakes-crd.yaml
  ```
---

## Teach the window to recognise one new form

A **CustomResourceDefinition**, or **CRD**, adds a new type to the API. Its schema describes which fields are valid.

A saved form of that type is a **custom resource**. Here the resource is a Bake with a requested number of pies.

<!-- second-diagram -->

## Give the new form someone who acts on it

An **operator** is a controller that uses its knowledge of an application to automate work. It can watch custom resources and make changes until the actual state matches the request.

The `spec` says what you want. The `status` says what has happened. In the lab you write status manually to model what an operator reports.
