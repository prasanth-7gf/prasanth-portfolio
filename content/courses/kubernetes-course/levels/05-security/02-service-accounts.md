---
objectives: ["Choose a named identity for a Pod.", "Check whether its API credential is mounted without exposing it."]
story: ["Two prep workers wear the same job badge. Only one needs a pass that opens the order window.", "If the pass goes into every tray, more places hold a credential that could be misused."]
diagrams: [{"title": "Badge and credential", "description": "A Pod selects an identity, and mounting its proof is a separate setting.", "steps": [{"icon": "pod", "label": "Order tray", "caption": "A Pod names a ServiceAccount."}, {"icon": "api", "label": "Staff badge", "caption": "The account gives the workload a Kubernetes identity."}, {"icon": "image", "label": "Badge proof", "caption": "A mounted token lets a client prove its identity."}]}, {"title": "Compare two trays", "description": "Both Pods use the same account but only one receives a token.", "steps": [{"icon": "pod", "label": "Prep without pass", "caption": "This Pod inherits automount disabled."}, {"icon": "pod", "label": "Prep with pass", "caption": "This Pod explicitly enables the mount."}, {"icon": "api", "label": "API access", "caption": "RBAC still controls what a verified account can do."}]}]
mapping: ["service-account", "service-account-token", "rbac"]
mistakes: [{"title": "A token was found when you expected none.", "notice": "Check the setting on the Pod as well as on the ServiceAccount."}, {"title": "A valid token gets Forbidden.", "notice": "Check RBAC grants. Proving identity is one part of gaining access."}]
mnemonic: "Badge, proof, permission."
rule: "Choose a ServiceAccount, mount proof only when necessary, and grant only the permissions it needs."
recap: ["A Pod selects its ServiceAccount by name.", "The automatic token mount can be disabled.", "RBAC decides the actions an authenticated account may take."]
reference: {"url": "learning-paths/kubernetes-roadmap/security/index.html", "title": "Kubernetes security"}
docs: "https://kubernetes.io/docs/concepts/security/service-accounts/"
lab_files: ["assets/examples/kubernetes-course/security/pizza-accounts.yaml"]
lab: |
  Download the manifest. The test reads file metadata and prints only a status word.

  ```bash
  kubectl --context=pizza-lab apply -f pizza-accounts.yaml
  kubectl --context=pizza-lab -n pizza-identity wait --for=condition=Ready pod --all --timeout=120s
  kubectl --context=pizza-lab -n pizza-identity exec prep-no-token -- sh -c "test -f /var/run/secrets/kubernetes.io/serviceaccount/token && echo present || echo absent"
  kubectl --context=pizza-lab -n pizza-identity exec prep-with-token -- sh -c "test -f /var/run/secrets/kubernetes.io/serviceaccount/token && echo present || echo absent"
  ```

  Expected evidence

  ```text
  absent
  present
  ```

  Apply starts two trays with the same badge. Wait gives the containers time to start. Each exec command checks whether the token file exists.

  ### Clean up

  ```bash
  kubectl --context=pizza-lab delete namespace pizza-identity
  ```
---

## Name the identity

A named badge for a program is a **ServiceAccount**. Use `serviceAccountName` in the Pod to select it. If you leave the name out, Kubernetes uses the namespace’s `default` account.

Proof the program can show the API is a **ServiceAccount token**. Kubernetes can place a short-lived token in a file inside the container.

<!-- second-diagram -->

## Mount the pass only where it is needed

`automountServiceAccountToken` controls the automatic token mount. A value set on the Pod wins over the ServiceAccount setting.

The mount gives the program a way to identify itself to Kubernetes. The rules from the previous lesson still decide what the program may do.
