---
objectives: ["Tell a storage request from the storage supplied to it.","Write a file, replace the Pod, and read the file from the same claim."]
story: ["The kitchen keeps completed orders in a fridge that stays after a cook leaves. A cook requests a fridge instead of building one.","A new cook can find the same records if they use the same request ticket."]
diagrams: [{"title":"A claim asks for storage","description":"The claim and volume are separate objects.","steps":[{"icon":"pod","label":"Pod","caption":"Mounts the claim at /orders."},{"icon":"api","label":"PVC","caption":"Requests storage with a size and access mode."},{"icon":"node","label":"PV","caption":"Represents the storage bound to that request."}]},{"title":"Keep the fridge when the worker leaves","description":"The claim stays while the Pod changes.","steps":[{"icon":"container","label":"First Pod writes","caption":"The note is written at the mounted path."},{"icon":"pod","label":"Replace only the Pod","caption":"The claim and its volume stay in place."},{"icon":"container","label":"New Pod reads","caption":"It opens the file when it mounts the same claim."}]}]
mapping: ["pvc","pv","volume-mount","access-mode","binding"]
lab_file: "assets/examples/kubernetes-course/storage/pizza-claim.yaml"
lab: |
  ### Check that your local cluster provides storage
  
  ```bash
  kubectl --context=pizza-lab get storageclass
  ```
  
  Minikube normally shows a default class named `standard`. A StorageClass tells Kubernetes how to provide storage. This claim leaves the class name out, so it can use your default.
  
  ### Write one note and replace only the Pod
  
  ```bash
  kubectl --context=pizza-lab -n default apply -f pizza-claim.yaml
  kubectl --context=pizza-lab -n default wait --for=condition=Ready pod/pizza-ledger-reader --timeout=180s
  kubectl --context=pizza-lab -n default get pvc pizza-orders
  kubectl --context=pizza-lab get pv
  kubectl --context=pizza-lab -n default exec pizza-ledger-reader -- sh -c "echo order-17 > /orders/order.txt"
  ```
  
  Look for a claim that says `Bound`. The generated volume name varies.
  
  ```text
  NAME           STATUS   VOLUME          CAPACITY   ACCESS MODES
  pizza-orders   Bound    pvc-…          100Mi      RWO
  ```
  
  ```bash
  kubectl --context=pizza-lab -n default delete pod pizza-ledger-reader
  kubectl --context=pizza-lab -n default apply -f pizza-claim.yaml
  kubectl --context=pizza-lab -n default wait --for=condition=Ready pod/pizza-ledger-reader --timeout=180s
  kubectl --context=pizza-lab -n default exec pizza-ledger-reader -- cat /orders/order.txt
  ```
  
  ```text
  order-17
  ```
  
  The note survived because you kept `pizza-orders` and mounted it again.
  
  ### Clean up
  
  Remove the lab Pod first. Then delete the claim. With the usual Minikube Delete policy, the lab storage is also deleted.
  
  ```bash
  kubectl --context=pizza-lab -n default delete pod pizza-ledger-reader
  kubectl --context=pizza-lab -n default delete pvc pizza-orders
  ```
mistakes: [{"title":"The claim stays Pending.","notice":"Describe the PVC and check for a default StorageClass and a running provisioner."},{"title":"Thinking ReadWriteOnce means one Pod only.","notice":"It refers to mounting read-write from one node. ReadWriteOncePod is a different access mode supported by compatible CSI volumes."}]
mnemonic: "Claim, bind, mount."
rule: "Keep the claim when you replace the Pod and still need its data."
recap: ["A PVC asks for storage. A PV records the volume that supplies it.","A Pod mounts a PVC from its own namespace.","Deleting the Pod is different from deleting the claim."]
reference: {"url":"learning-paths/kubernetes-beginners/follow-the-deployment/index.html","title":"How Kubernetes creates and replaces a Pod"}
docs: "https://kubernetes.io/docs/concepts/storage/persistent-volumes/"
---

## Ask for storage that can stay

A **PersistentVolumeClaim (PVC)** is a storage request. A **PersistentVolume (PV)** represents the available storage. **Binding** joins one claim to a matching PV.

The claim describes a size and an **access mode**. In the lab, **ReadWriteOnce** asks for a volume that can be mounted read-write from one node.

<!-- second-diagram -->

The Pod names the claim in `persistentVolumeClaim.claimName`. It does not need to know the disk or folder underneath.

Persistent means the data can survive Pod replacement. Backups and recovery are separate work.
