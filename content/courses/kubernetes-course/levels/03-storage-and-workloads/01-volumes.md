---
objectives: ["Share one file between two containers in a Pod.","Explain when an emptyDir keeps data and when it loses it."]
story: ["One cook writes an order and another reads it. They put the note on a shelf they both reach.","When the whole station closes and moves, the temporary shelf is gone. A fresh station starts with an empty shelf."]
diagrams: [{"title":"One shelf, two doors","description":"Both containers mount the same volume at different paths.","steps":[{"icon":"container","label":"Writer /write","caption":"The writer saves order.txt on the shared shelf."},{"icon":"api","label":"Volume orders","caption":"The named volume holds one shared set of files."},{"icon":"container","label":"Reader /read","caption":"The reader opens that same file through its own path."}]},{"title":"The shelf belongs to the Pod","description":"Compare a local container restart with a Pod replacement.","steps":[{"icon":"container","label":"Container restarts","caption":"An emptyDir stays available inside the surviving Pod."},{"icon":"pod","label":"Pod is removed","caption":"The Pod's temporary volume is removed too."},{"icon":"pod","label":"Replacement Pod","caption":"Its emptyDir starts empty, even with the same name."}]}]
mapping: ["volume","volume-mount","empty-dir","pod"]
lab_file: "assets/examples/kubernetes-course/storage/pizza-emptydir.yaml"
lab: |
  ### Put a note on the shared shelf
  
  Use the one-node `pizza-lab` Minikube profile from Foundations. Download the YAML and run commands from that folder.
  
  ```bash
  kubectl --context=pizza-lab -n default apply -f pizza-emptydir.yaml
  kubectl --context=pizza-lab -n default wait --for=condition=Ready pod/pizza-shelf --timeout=180s
  ```
  
  Open the YAML and find the volume named `orders`. Both containers refer to that name. The writer sees it at `/write`; the reader sees it at `/read`.
  
  ```bash
  kubectl --context=pizza-lab -n default exec pizza-shelf -c writer -- sh -c "echo order-17 > /write/order.txt"
  kubectl --context=pizza-lab -n default exec pizza-shelf -c reader -- cat /read/order.txt
  ```
  
  `-c` chooses the container in this two-container Pod.
  
  ```text
  order-17
  ```
  
  ### Replace the whole Pod
  
  ```bash
  kubectl --context=pizza-lab -n default delete pod pizza-shelf
  kubectl --context=pizza-lab -n default apply -f pizza-emptydir.yaml
  kubectl --context=pizza-lab -n default wait --for=condition=Ready pod/pizza-shelf --timeout=180s
  kubectl --context=pizza-lab -n default exec pizza-shelf -c reader -- sh -c "test ! -e /read/order.txt && echo The new shelf is empty"
  ```
  
  ```text
  The new shelf is empty
  ```
  
  The new Pod has the same name and YAML, but its temporary storage is different.
  
  ### Clean up
  
  ```bash
  kubectl --context=pizza-lab -n default delete pod pizza-shelf
  ```
mistakes: [{"title":"The reader cannot see the file.","notice":"Check that both volumeMounts entries point to orders. A matching path name alone does not share a filesystem."},{"title":"Expecting emptyDir to keep customer data.","notice":"It lasts only as long as the Pod stays on the node. Use persistent storage for data that must survive replacement."}]
mnemonic: "Same Pod, same shelf."
rule: "Share a short-lived file with emptyDir. Use a persistent volume if a new Pod needs it."
recap: ["A volume mount places storage at a path inside a container.","Two containers can mount the same named volume at different paths.","An emptyDir survives container restarts within a Pod, but it is removed when that Pod is removed from its node."]
reference: {"url":"learning-paths/kubernetes-beginners/follow-the-deployment/index.html","title":"How Kubernetes creates and replaces a Pod"}
docs: "https://kubernetes.io/docs/reference/storage/volume-types/#emptydir"
---

## A place for shared files

A **volume** is storage that a Pod can use. A **volume mount** is the path where a container can open those files.

The containers do not share every file. The YAML gives them a named place to share.

<!-- second-diagram -->

An **emptyDir** is a temporary volume that starts empty. A container restart within the same Pod leaves its files in place. A Pod replacement creates a new emptyDir.

Use this for notes, temporary files, and work the app can repeat. Next you will keep a file across Pod replacement.
