---
objectives: ["Explain why sensitive settings need different handling.","Mount a fake token and prove the file exists without printing its value."]
story: ["A cook needs a pass to enter the supply room. Pinning the pass next to the public menu would let everyone see it.","The manager keeps the pass in an envelope and delivers it to the cook who needs it."]
diagrams: [{"title":"An envelope for a sensitive setting","description":"Use a separate Secret and limit who can read it.","steps":[{"icon":"api","label":"Secret","caption":"The envelope carries a password, key, or token."},{"icon":"pod","label":"Selected Pod","caption":"The Pod asks to use that Secret by name."},{"icon":"container","label":"App reads a file","caption":"The app can open the mounted file when it needs the value."}]},{"title":"Check the envelope without opening it for everyone","description":"A diagnostic should prove the app sees the file without exposing the value.","steps":[{"icon":"container","label":"Test for the file","caption":"Check whether it is present and non-empty."},{"icon":"api","label":"Print only the result","caption":"A short confirmation is enough for this lab."},{"icon":"image","label":"Keep secrets out of logs","caption":"Logs, command history, and source code can outlive the app."}]}]
mapping: ["secret","token","volume","pod"]
lab_file: "assets/examples/kubernetes-course/networking/pizza-token-pod.yaml"
lab: |
  ### Create an intentionally fake token
  
  Use only the sample value `training-only`. A real value should not be passed this way because your terminal can keep the command in its history.
  
  ```bash
  kubectl --context=pizza-lab -n default create secret generic pizza-demo-token --from-literal=token=training-only
  kubectl --context=pizza-lab -n default apply -f pizza-token-pod.yaml
  kubectl --context=pizza-lab -n default wait --for=condition=Ready pod/pizza-token-reader --timeout=180s
  ```
  
  `create secret generic` makes a Secret with a key called `token`. The Pod mounts its keys as files under `/run/pizza`.
  
  ### Prove the app can see the file
  
  ```bash
  kubectl --context=pizza-lab -n default exec pizza-token-reader -- sh -c "test -s /run/pizza/token && echo Token file is present"
  ```
  
  `test -s` succeeds if the file exists and is not empty. The command prints only a status message.
  
  ```text
  Token file is present
  ```
  
  The mount uses a shared folder called a **volume**. The file name comes from the Secret key. Find `volumes` and `volumeMounts` in the download.
  
  ### Clean up
  
  ```bash
  kubectl --context=pizza-lab -n default delete -f pizza-token-pod.yaml
  kubectl --context=pizza-lab -n default delete secret pizza-demo-token
  ```
  
  The two delete messages identify the Pod and Secret by name.
mistakes: [{"title":"Treating base64 as a lock.","notice":"Base64 changes how bytes are written. A caller who can read the value can decode it."},{"title":"A Pod waits for a Secret that does not exist.","notice":"Check the name and namespace. kubectl describe pod shows mount events."},{"title":"Printing credentials as a health check.","notice":"Check presence or permissions. Avoid showing sensitive content in logs or terminal output."}]
mnemonic: "Envelope, permission, quiet check."
rule: "Give a Secret only to the app that needs it and avoid printing its contents."
recap: ["Keep sensitive values separate from ordinary settings and images.","A Secret mount can present each key as a file.","Base64 is a format. Protect access and stored data separately."]
reference: {"url":"learning-paths/kubernetes-roadmap/security/index.html","title":"Secure workloads and delivery"}
docs: "https://kubernetes.io/docs/concepts/configuration/secret/"
---

## Why use a different object?

A **Secret** holds sensitive data such as a password or a **token**, a value an app uses to prove its identity or permissions.

The Secret gives you a place to apply access controls. Kubernetes does not encrypt Secrets in its data store by default. Your cluster administrator can configure encryption at rest, which means encrypting saved data.

<!-- second-diagram -->

A value in the Secret's `data` field uses **base64**, a way to represent bytes as text. Anyone who can read it can decode it. Limit access to the Secret and the ability to create Pods that can mount it.

### What breaks if the pass is printed?

A log message or saved command can expose the value to people who do not need it. Confirm that the file exists and keep the value out of your output.
