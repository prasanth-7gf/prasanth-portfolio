---
objectives: ["Give one workload read access in one namespace.", "Predict and verify which requests are denied."]
story: ["The menu reader needs to see order trays. A master key would also open the safe.", "If everyone gets a master key, one ordinary mistake can affect the whole restaurant."]
diagrams: [{"title": "Permission comes from a binding", "description": "A named badge gets the actions written on the permission list.", "steps": [{"icon": "api", "label": "Staff badge", "caption": "The ServiceAccount is the named identity."}, {"icon": "api", "label": "Signed assignment", "caption": "The RoleBinding connects the identity to a Role."}, {"icon": "api", "label": "Permission list", "caption": "The Role allows reading Pods in this namespace."}]}, {"title": "The same badge makes two requests", "description": "The API checks the verb, resource and scope of each request.", "steps": [{"icon": "pod", "label": "List Pods", "caption": "The permission list includes this request."}, {"icon": "image", "label": "List Secrets", "caption": "There is no rule that allows this action."}, {"icon": "api", "label": "Other namespace", "caption": "This assignment does not travel to another section."}]}]
mapping: ["role", "role-binding", "rbac", "least-privilege"]
mistakes: [{"title": "The Role exists, but the answer is no.", "notice": "Check the binding’s subject, role reference and namespace."}, {"title": "The test asks about your own account.", "notice": "Include the full ServiceAccount identity with --as."}]
mnemonic: "List, link, check."
rule: "Put the minimum actions in the Role, link one identity, and check both an allowed and a denied request."
recap: ["A Role lists permitted actions.", "A RoleBinding connects the rules to an identity.", "Scope and verb both matter."]
reference: {"url": "learning-paths/kubernetes-roadmap/security/index.html", "title": "Kubernetes security"}
docs: "https://kubernetes.io/docs/reference/access-authn-authz/rbac/"
lab_files: ["assets/examples/kubernetes-course/security/pizza-rbac.yaml"]
lab: |
  Download the manifest. Run these commands as the administrator of your local practice cluster.

  ```bash
  kubectl --context=pizza-lab apply -f pizza-rbac.yaml
  kubectl --context=pizza-lab -n pizza-rbac auth can-i list pods --as=system:serviceaccount:pizza-rbac:menu-reader
  kubectl --context=pizza-lab -n pizza-rbac auth can-i list secrets --as=system:serviceaccount:pizza-rbac:menu-reader
  kubectl --context=pizza-lab -n default auth can-i list pods --as=system:serviceaccount:pizza-rbac:menu-reader
  ```

  Expected evidence

  ```text
  yes
  no
  no
  ```

  The first line creates the objects. Each `can-i` line asks about a specific action. `--as` tests as the named badge and requires impersonation permission.

  ### Clean up

  ```bash
  kubectl --context=pizza-lab delete namespace pizza-rbac
  ```
---

## Give a reader only what it needs

A list of allowed actions in one named section is a **Role**. A signed assignment that gives it to a named identity is a **RoleBinding**.

The system is **role-based access control**, or **RBAC**. The action name, such as `list`, is the **verb**. The object type, such as `pods`, is the **resource**.

<!-- second-diagram -->

## Ask the API before using the badge

Kubernetes RBAC grants permissions. It does not have deny rules that cancel a different grant.

**Least privilege** means giving only the access needed for the task. A cluster-wide permission list is a **ClusterRole**. A RoleBinding can refer to it while keeping its grants within the binding’s namespace.
