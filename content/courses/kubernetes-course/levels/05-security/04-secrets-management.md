---
objectives: ["Observe how environment and file-based Secret updates differ.", "Explain how to rotate a value without interrupting every client."]
story: ["The fridge supplier changes its pickup code. Some workers read it from a board. Others memorized it at shift start.", "If the old code stops working too soon, part of the kitchen loses its supplies."]
diagrams: [{"title": "Two copies of one setting", "description": "The application can read a Secret at startup or from a mounted file.", "steps": [{"icon": "image", "label": "Sealed envelope", "caption": "The Kubernetes Secret holds a training value."}, {"icon": "container", "label": "Startup copy", "caption": "An environment variable keeps the value from startup."}, {"icon": "pod", "label": "Mounted file", "caption": "Kubernetes can refresh this mounted file after a delay."}]}, {"title": "Rotate in safe order", "description": "Allow old and new values to overlap if the system supports it.", "steps": [{"icon": "image", "label": "Issue new code", "caption": "Create a replacement and keep the previous code working temporarily."}, {"icon": "container", "label": "Move and verify", "caption": "Reload or restart the clients and check their requests."}, {"icon": "api", "label": "Retire old code", "caption": "Remove the previous credential after the move is confirmed."}]}]
mapping: ["secret", "environment-variable", "volume", "secret-rotation", "encryption-at-rest"]
mistakes: [{"title": "The old value still appears after a Secret edit.", "notice": "Check whether the app uses an environment variable or holds the file open."}, {"title": "A base64 value looks unreadable.", "notice": "Treat it as sensitive. Anyone who has it can decode it."}]
mnemonic: "Issue, move, verify, retire."
rule: "Keep a working path for clients until the new value has been tested."
recap: ["A mounted Secret file can update later.", "An environment variable is copied at startup.", "Protect stored values and avoid exposing them in output."]
reference: {"url": "learning-paths/kubernetes-roadmap/security/index.html", "title": "Kubernetes security"}
docs: "https://kubernetes.io/docs/concepts/configuration/secret/"
lab_files: ["assets/examples/kubernetes-course/security/pizza-rotate.yaml"]
lab: |
  Download the Deployment and use the invented code in these commands. Never pass a real password on a command line.

  ```bash
  kubectl --context=pizza-lab -n default create secret generic pizza-note --from-literal=code=training-v1
  kubectl --context=pizza-lab -n default apply -f pizza-rotate.yaml
  kubectl --context=pizza-lab -n default rollout status deployment/pizza-notes --timeout=120s
  kubectl --context=pizza-lab -n default create secret generic pizza-note --from-literal=code=training-v2 --dry-run=client -o yaml | kubectl --context=pizza-lab -n default apply -f -
  kubectl --context=pizza-lab -n default exec deploy/pizza-notes -- sh -c "grep -qx training-v2 /note/code && echo file-updated"
  kubectl --context=pizza-lab -n default exec deploy/pizza-notes -- sh -c 'test "$TRAINING_CODE" = training-v1 && echo env-old'
  ```

  Run the file check again if it exits without output. Give the mounted file time to refresh. In PowerShell, keep the single quotes around the shell test.

  ```text
  file-updated
  env-old
  ```

  Create writes the training value. Apply starts the reader. The pipe replaces the Secret. The two exec lines compare a mounted file with the startup environment.

  ```bash
  kubectl --context=pizza-lab -n default rollout restart deployment/pizza-notes
  kubectl --context=pizza-lab -n default rollout status deployment/pizza-notes --timeout=120s
  kubectl --context=pizza-lab -n default exec deploy/pizza-notes -- sh -c 'test "$TRAINING_CODE" = training-v2 && echo env-updated'
  ```

  ```text
  env-updated
  ```

  Restart replaces the Pod. Wait for the new one before checking its startup value.

  ### Clean up

  ```bash
  kubectl --context=pizza-lab -n default delete deployment/pizza-notes secret/pizza-note
  ```
---

## Give each client the new value

Replacing a sensitive value is **secret rotation**. The safest order depends on whether the service accepts both values during the move.

A file mounted from a Secret may update after a delay. Your program must read it again or reload. A mount for one file using `subPath` does not receive these updates.

<!-- second-diagram -->

## Protect the envelope at every step

Changing the look of text is **encoding**. The base64 form of Secret data is reversible. It is different from **encryption at rest**, which protects stored data with encryption.

Use RBAC, avoid printing values, and check how the cluster stores them. A manager for sensitive values outside the cluster can help with rotation.
