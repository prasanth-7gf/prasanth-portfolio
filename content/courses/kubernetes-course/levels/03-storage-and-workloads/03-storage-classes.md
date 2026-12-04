---
objectives: ["Explain how a StorageClass guides creation of a volume.","Choose the matching class and check its reclaim and binding policies."]
story: ["The kitchen can request a shelf for today or a fridge for long storage. Each catalog entry describes who supplies it.","A request ticket names the catalog entry. The shop gets the kind of storage it asked for."]
diagrams: [{"title":"Read the storage catalog","description":"A class tells Kubernetes which provider and policies to use.","steps":[{"icon":"api","label":"PVC selects a class","caption":"storageClassName points to pizza-local-lab."},{"icon":"api","label":"Provisioner","caption":"Minikube's provider creates storage for the request."},{"icon":"node","label":"PV binds","caption":"Kubernetes links the new volume to the waiting claim."}]},{"title":"Choose when and what to keep","description":"Binding timing and reclaim policy answer different questions.","steps":[{"icon":"api","label":"Binding mode","caption":"Immediate can start provisioning when the claim is made."},{"icon":"node","label":"First consumer","caption":"WaitForFirstConsumer can use the Pod's placement before choosing storage."},{"icon":"api","label":"Reclaim policy","caption":"Delete or Retain controls what happens to dynamically provisioned storage after claim removal."}]}]
mapping: ["storage-class","provisioner","reclaim-policy","binding-mode","pvc"]
lab_file: "assets/examples/kubernetes-course/storage/pizza-storageclass.yaml"
lab: |
  ### Confirm the Minikube provisioner
  
  ```bash
  kubectl --context=pizza-lab get storageclass
  ```
  
  This example uses the default Minikube host-path provisioner. Continue only if you see `k8s.io/minikube-hostpath` in the `PROVISIONER` column. If it is missing, use the one-node Foundations profile with its standard storage addons.
  
  ### Create a class and request its storage
  
  ```bash
  kubectl --context=pizza-lab -n default apply -f pizza-storageclass.yaml
  kubectl --context=pizza-lab -n default wait "--for=jsonpath={.status.phase}=Bound" pvc/pizza-class-claim --timeout=180s
  kubectl --context=pizza-lab get storageclass pizza-local-lab
  kubectl --context=pizza-lab -n default get pvc pizza-class-claim
  ```
  
  The class is cluster-wide. The claim is in `default`. This lab uses an explicit name and does not set a new default class.
  
  ```text
  NAME              PROVISIONER                  RECLAIMPOLICY   VOLUMEBINDINGMODE
  pizza-local-lab   k8s.io/minikube-hostpath      Delete          Immediate
  
  NAME                STATUS   VOLUME    CAPACITY   STORAGECLASS
  pizza-class-claim   Bound    pvc-…     100Mi      pizza-local-lab
  ```
  
  The columns are shortened. The generated volume name will differ.
  
  ### Clean up
  
  ```bash
  kubectl --context=pizza-lab -n default delete pvc pizza-class-claim
  kubectl --context=pizza-lab delete storageclass pizza-local-lab
  ```
  
  The sample Delete policy can remove the temporary volume. Avoid deleting claims with real data.
mistakes: [{"title":"Using an unavailable provisioner.","notice":"Copying a class does not install its driver. Check what provisioner the cluster actually runs."},{"title":"Assuming Pending always means broken.","notice":"A class with WaitForFirstConsumer can wait on a Pod. Read the claim events and class binding mode together."}]
mnemonic: "Class chooses how, claim asks how much."
rule: "Use a class supported by the cluster, and read its cleanup policy before storing data."
recap: ["A StorageClass guides dynamic provisioning.","Binding mode controls when storage is selected or created.","Reclaim policy governs what happens after the claim is removed."]
reference: {"url":"learning-paths/kubernetes-beginners/follow-the-deployment/index.html","title":"How Kubernetes creates and replaces a Pod"}
docs: "https://kubernetes.io/docs/concepts/storage/storage-classes/"
---

## The catalog behind a claim

A **StorageClass** is a recipe for making a volume. A **provisioner** is the software that follows the recipe.

Creating storage in response to a claim is **dynamic provisioning**. Here the Minikube provider creates a local volume.

<!-- second-diagram -->

The **binding mode** controls timing. `Immediate` acts without waiting for a Pod. `WaitForFirstConsumer` can consider where the Pod will run if the driver supports it.

The **reclaim policy** controls cleanup. With a supported Delete policy, deleting a bound claim can remove the underlying storage. Retain leaves it for manual recovery or cleanup.
