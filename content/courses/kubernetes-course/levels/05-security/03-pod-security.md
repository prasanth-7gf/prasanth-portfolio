---
objectives: ["Read the key safety settings of a Pod.", "Use a server-side dry run to verify namespace rules."]
story: ["A prep worker needs a knife and a cutting board. They do not need the restaurant’s master keys.", "If every tray can change its own safety rules, a simple mistake could spill beyond one station."]
diagrams: [{"title": "Two decisions at the order window", "description": "Identity permission and Pod safety answer different questions.", "steps": [{"icon": "api", "label": "RBAC", "caption": "Can this identity submit a Pod?"}, {"icon": "api", "label": "Safety inspector", "caption": "Do the Pod settings match the namespace rules?"}, {"icon": "pod", "label": "Accepted tray", "caption": "Only an accepted Pod can be scheduled."}]}, {"title": "Build a Restricted tray", "description": "These settings help limit what the process can do.", "steps": [{"icon": "container", "label": "Worker ID 10000", "caption": "The process starts without the system’s root identity."}, {"icon": "container", "label": "Drop capabilities", "caption": "The container starts without most special permissions normally available."}, {"icon": "container", "label": "RuntimeDefault", "caption": "The runtime’s system-call filter limits which low-level actions are allowed."}]}]
mapping: ["pod-security-admission", "security-context", "non-root", "seccomp"]
mistakes: [{"title": "The unsafe request passes a local dry run.", "notice": "Use --dry-run=server to include API admission checks."}, {"title": "A Pod is still running after the policy changed.", "notice": "Admission checks new and updated Pods on applicable requests. Existing Pods are not automatically evicted."}]
mnemonic: "Check the badge, then check the tray."
rule: "RBAC controls who may submit a Pod, and Pod Security Admission checks the Pod settings."
recap: ["A namespace can enforce safety rules for Pod creation.", "A non-root UID avoids running as user zero.", "A server-side dry run exercises admission without keeping the Pod."]
reference: {"url": "learning-paths/kubernetes-roadmap/security/index.html", "title": "Kubernetes security"}
docs: "https://kubernetes.io/docs/concepts/security/pod-security-standards/"
lab_files: ["assets/examples/kubernetes-course/security/pizza-restricted.yaml"]
lab: |
  Download the manifest. First apply the policy and its compliant Pod.

  ```bash
  kubectl --context=pizza-lab apply -f pizza-restricted.yaml
  kubectl --context=pizza-lab -n pizza-guard wait --for=jsonpath="{.status.phase}"=Succeeded pod/safe-prep --timeout=120s
  kubectl --context=pizza-lab -n pizza-guard logs safe-prep
  kubectl --context=pizza-lab -n pizza-guard run root-check --image=busybox:1.37.0 --dry-run=server --restart=Never -- id -u
  ```

  Expected evidence

  ```text
  10000
  Error from server (Forbidden): ... violates PodSecurity "restricted:..."
  ```

  Wait checks that the UID command finished. Logs show the UID. The last line sends a plain Pod for inspection without saving it. It should be rejected.

  ### Clean up

  ```bash
  kubectl --context=pizza-lab delete namespace pizza-guard
  ```
---

## Check the tray before it reaches a station

The API can inspect a Pod against safety rules before it exists. That built-in check is **Pod Security Admission**. A namespace label can enforce the **Restricted** rules.

**Baseline** blocks some common ways a Pod can get too much power. Restricted adds tighter settings. **Privileged** applies no restrictions from these standards.

<!-- second-diagram -->

## Read the settings on each container

A group of safety settings is a **security context**. Root means user ID zero. Set a **non-root** user when the program can run without root.

Special pieces of system power are called **capabilities**. The lab drops them. A low-level function the program asks the operating system to perform is a system call. **Seccomp** limits those calls.
