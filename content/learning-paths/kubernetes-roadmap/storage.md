---
title: Keep application data across Pod replacements
summary: Follow a PVC to a bound volume, choose an access mode, and recover data from a recreated Pod.
order: 4
visual:
  scene: page
  label: Storage decisions
  items: ["Who provisions it?","Which nodes can mount it?","What gets deleted?","How do we restore it?"]
  caption: A replacement Pod can mount the same claim if the claim and its backing volume survive.
---

## Trace the volume

A PersistentVolumeClaim (PVC) is a workload's request for storage. A PersistentVolume (PV) describes the provisioned volume. A StorageClass selects a provisioner and its policy for new volumes. A CSI driver (Container Storage Interface) connects Kubernetes to storage such as EBS or EFS. A `WaitForFirstConsumer` binding mode can wait for the scheduler to choose a suitable topology.

<figure class="lesson-flow">
<figcaption>From claim to mount</figcaption>
<ol role="list">
<li><strong>Pod</strong>References a PVC by name and mounts it under a container path.</li>
<li><strong>Claim</strong>Requests capacity and an access mode in the Pod’s namespace.</li>
<li><strong>StorageClass and provisioner</strong>Provision a compatible PV when dynamic provisioning is configured.</li>
<li><strong>Node and CSI driver</strong>Attach and mount the volume so the container can read or write it.</li>
</ol>
</figure>

ReadWriteOnce means writable by one node, which can run more than one Pod. ReadWriteOncePod restricts a compatible CSI volume to one Pod. ReadWriteMany supports multiple nodes if the backend allows it. EBS commonly provides block volumes tied to an Availability Zone. EFS provides shared file storage. Check the reclaim policy before deleting a claim. Data retention, volume snapshots and an application consistent backup are separate design decisions.

## Lab on a disposable local cluster

<a href="../../../assets/examples/kubernetes/persistent-data.yaml" download>Download persistent-data.yaml</a>. This needs a default StorageClass and a supported dynamic provisioner.

```yaml
apiVersion: v1
kind: PersistentVolumeClaim
metadata:
  name: lab-data
spec:
  accessModes:
    - ReadWriteOnce
  resources:
    requests:
      storage: 100Mi
---
apiVersion: v1
kind: Pod
metadata:
  name: storage-demo
spec:
  containers:
    - name: writer
      image: busybox:1.37
      command: ["sh", "-c", "date >> /data/starts.log; sleep 3600"]
      volumeMounts:
        - name: data
          mountPath: /data
  volumes:
    - name: data
      persistentVolumeClaim:
        claimName: lab-data
```

```bash
kubectl --context=minikube get storageclass
kubectl --context=minikube -n k8s-beginner apply -f persistent-data.yaml
kubectl --context=minikube -n k8s-beginner wait --for=condition=Ready pod/storage-demo --timeout=120s
kubectl --context=minikube -n k8s-beginner get pvc
kubectl --context=minikube -n k8s-beginner exec storage-demo -- cat /data/starts.log
```
Delete only the lab Pod with `kubectl --context=minikube -n k8s-beginner delete pod storage-demo`, then reapply and wait again. The file should contain two entries. If mounting fails, describe the Pod and PVC. Check provisioning, topology, driver logs and access mode. Clean up the lab objects with `kubectl --context=minikube -n k8s-beginner delete -f persistent-data.yaml`. This may remove the backing lab volume.

[Persistent volumes and storage](https://kubernetes.io/docs/concepts/storage/persistent-volumes/) · [StatefulSets](https://kubernetes.io/docs/concepts/workloads/controllers/statefulset/)
