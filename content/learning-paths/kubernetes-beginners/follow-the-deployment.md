---
title: What happens after kubectl apply
summary: Trace the YAML from the API server to a running Pod, then watch Kubernetes replace a Pod.
order: 4
visual:
  scene: rollout
  label: NGINX replicas ready
  ready: 2
  total: 2
  caption: When you delete one Pod, the ReplicaSet notices the missing replica and creates a new Pod. The expected result is two ready replicas again.
diagram: {"type":"flow","title":"What happens after kubectl apply","intro":"The API accepts your request. Separate components then create and start the Pods.","nodes":[{"label":"API server and etcd","text":"Validate the Deployment and Service and record the desired resources.","tone":"blue","tag":"API"},{"label":"Controllers","text":"The Deployment creates a ReplicaSet, which creates Pod objects.","tone":"violet","edge":"Reconcile desired state"},{"label":"Scheduler","text":"Pick eligible nodes for the unscheduled Pods.","tone":"orange","edge":"Assign each Pod"},{"label":"Kubelet and runtime","text":"Pull the image as needed, start NGINX and run the readiness check.","tone":"cyan","edge":"Start the containers"},{"label":"Ready backend","text":"A matching ready Pod is available through the Service.","tone":"green","edge":"Begin serving traffic"}],"feedback":"If a Pod disappears, the ReplicaSet creates another Pod to restore the requested count."}
---

## Follow the deployment from file to browser

| Step | What happens |
| --- | --- |
| 1. Submit the YAML | `kubectl` reads the file and sends the Deployment and Service to the Kubernetes API. The API server checks the requests and stores the accepted objects in etcd, the cluster's data store. |
| 2. Create the Pods | The Deployment controller creates a ReplicaSet for the Pod template. The ReplicaSet controller creates two Pod objects to match the requested replica count. |
| 3. Pick a node | The scheduler assigns each new Pod to a suitable node. Both can run on the same node in this lab. |
| 4. Start NGINX | The kubelet on the assigned node asks the container runtime to fetch the image if needed and start NGINX. The readiness check then tries the HTTP endpoint. |
| 5. Send traffic | Kubernetes records matching Pods in the Service's EndpointSlices. Once the Pods are ready, the Service can route in-cluster traffic to them. For the browser test, `kubectl port-forward` picks one matching Pod. |

## Watch Kubernetes replace a Pod

With the sample still running, get the Pod names.

```sh
kubectl --context=minikube -n k8s-beginner get pods -l app=hello-nginx
```

Replace `POD_NAME` with one exact name from the output and delete that one Pod. Then watch for its replacement.

```sh
kubectl --context=minikube -n k8s-beginner delete pod POD_NAME
kubectl --context=minikube -n k8s-beginner get pods -l app=hello-nginx -w
```

Look for a new Pod name and wait until two Pods show `1/1` ready. Press **Ctrl+C** to stop watching. If you still had a port forward open and it used the deleted Pod, start it again.

## Know where to look when it gets stuck

| Symptom | First thing to check |
| --- | --- |
| Pod stays `Pending` | Use `kubectl describe pod` and read the Events section for scheduling problems. |
| Pod shows `ImagePullBackOff` | Check the image tag and whether the node can reach the image registry. |
| Pod shows `Running` with `0/1` ready | Check the readiness probe in `kubectl describe pod` and read the container logs. |
| Service has no ready endpoints | Check that the selector matches the Pod labels and that the Pods are ready. |

Run the relevant commands with `--context=minikube -n k8s-beginner`, just as in the lab. For example:

```sh
kubectl --context=minikube -n k8s-beginner describe pod POD_NAME
kubectl --context=minikube -n k8s-beginner logs POD_NAME
kubectl --context=minikube -n k8s-beginner get endpointslices -l kubernetes.io/service-name=hello-nginx
```

## Clean up

From the folder containing the downloaded manifest, remove the two resources defined in the file. If you're done with the local cluster, you can stop it too.

```sh
kubectl --context=minikube -n k8s-beginner delete -f hello-nginx.yaml
minikube stop
```

Next, [read a rollout](../../kubernetes-delivery/read-the-rollout/index.html) to see how these checks apply when you're shipping a new version of an app.
