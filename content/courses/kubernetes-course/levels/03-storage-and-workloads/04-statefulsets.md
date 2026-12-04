---
objectives: ["Explain why some replicas need stable names and their own storage.","Replace one StatefulSet Pod and prove it kept its name and data."]
story: ["Your restaurant has two registers. Each one handles different orders and keeps its own notebook.","A replacement worker sits at register zero. They need register zero's name and notebook, even though the worker changed."]
diagrams: [{"title":"Each register keeps its station number","description":"A StatefulSet gives each replica an ordinal and its own claim.","steps":[{"icon":"api","label":"StatefulSet","caption":"The set defines the numbered workers and their recipes."},{"icon":"pod","label":"pizza-ledger-0","caption":"The first replica mounts its own data-pizza-ledger-0 claim."},{"icon":"pod","label":"pizza-ledger-1","caption":"The second mounts a different claim."}]},{"title":"Replace a worker, keep the station","description":"The Pod object changes. The numbered identity and claim stay.","steps":[{"icon":"container","label":"Write to ordinal zero","caption":"Save one note in the first replica's own storage."},{"icon":"pod","label":"Replace Pod zero","caption":"The controller creates a new Pod with the same stable name."},{"icon":"node","label":"Mount the same claim","caption":"The new Pod zero can read its old note."}]}]
mapping: ["stateful-set","ordinal","headless-service","claim-template","pvc"]
lab_file: "assets/examples/kubernetes-course/storage/pizza-statefulset.yaml"
lab: |
  ### Start two named workers
  
  Use `pizza-lab` with a working default StorageClass, as in the previous lab.
  
  ```bash
  kubectl --context=pizza-lab -n default apply -f pizza-statefulset.yaml
  kubectl --context=pizza-lab -n default rollout status statefulset/pizza-ledger --timeout=180s
  kubectl --context=pizza-lab -n default get pods -l app=pizza-ledger
  kubectl --context=pizza-lab -n default get pvc data-pizza-ledger-0 data-pizza-ledger-1
  kubectl --context=pizza-lab -n default get svc pizza-ledger
  ```
  
  Expect Pods `pizza-ledger-0` and `pizza-ledger-1`, and two bound claims.
  
  ```text
  NAME                  STATUS
   data-pizza-ledger-0  Bound
   data-pizza-ledger-1  Bound
  
  NAME           TYPE        CLUSTER-IP
  pizza-ledger   ClusterIP   None
  ```
  
  The Service is **headless**. It has no Service virtual IP. It provides naming for the StatefulSet's Pods. This lab does not need an HTTP listener.
  
  ### Prove ordinal zero keeps its notebook
  
  ```bash
  kubectl --context=pizza-lab -n default exec pizza-ledger-0 -- sh -c "echo register-0 > /ledger/note.txt"
  kubectl --context=pizza-lab -n default get pod pizza-ledger-0 -o "custom-columns=NAME:.metadata.name,UID:.metadata.uid"
  kubectl --context=pizza-lab -n default delete pod pizza-ledger-0
  kubectl --context=pizza-lab -n default get pods -l app=pizza-ledger -w
  ```
  
  Stop the watch with Ctrl+C when the new `pizza-ledger-0` is ready. Wait for the ready row if it is still starting.
  
  ```bash
  kubectl --context=pizza-lab -n default get pod pizza-ledger-0 -o "custom-columns=NAME:.metadata.name,UID:.metadata.uid"
  kubectl --context=pizza-lab -n default exec pizza-ledger-0 -- cat /ledger/note.txt
  ```
  
  The object UID should have changed. The name stays `pizza-ledger-0`, and the note prints `register-0`.
  
  ### Clean up
  
  ```bash
  kubectl --context=pizza-lab -n default delete -f pizza-statefulset.yaml
  kubectl --context=pizza-lab -n default delete pvc data-pizza-ledger-0 data-pizza-ledger-1
  ```
  
  The default StatefulSet claim retention keeps the two claims after the set is deleted. The second command removes this lab's saved data.
mistakes: [{"title":"Expecting both replicas to share the same notebook.","notice":"The claim template gives each ordinal its own claim. It does not provide database replication."},{"title":"Expecting a Pod IP to stay fixed.","notice":"Compare the Pod name and UID. The stable identity is different from its current network address."}]
mnemonic: "Same number, same notebook."
rule: "Use a StatefulSet when a replica needs a stable identity or its own persistent claim."
recap: ["The ordinal gives each StatefulSet replica a numbered identity.","A claim template can give each replica separate storage.","A replacement can have the same name and claim while its Pod UID changes."]
reference: {"url":"learning-paths/kubernetes-delivery/read-the-rollout/index.html","title":"Inspect Pods during a rollout"}
docs: "https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/"
---

## Keep a name and its own files

A **StatefulSet** manages replicas with stable identities. An **ordinal** is the number at the end of a Pod name, such as zero in `pizza-ledger-0`.

A **claim template** is a pattern for making a claim per replica. The replacement for a replica can use its existing claim again.

<!-- second-diagram -->

A **headless Service** sets `clusterIP: None`. It helps clients find the Pod identities rather than using a shared virtual IP.

This setup does not copy data between replicas. A database must supply its own replication when that is needed.
