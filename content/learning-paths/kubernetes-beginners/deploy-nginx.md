---
title: Deploy NGINX on a local cluster
summary: Start Minikube, apply the manifest, check the rollout, then open your web server in a browser.
order: 3
visual:
  scene: page
  label: Lab sequence
  items:
    - Start Minikube
    - Apply the YAML
    - Wait for two ready Pods
    - Open NGINX locally
  caption: Apply submits the configuration. Rollout status tells you when the Deployment is ready.
---

## Start Kubernetes locally

Install [Minikube](https://minikube.sigs.k8s.io/docs/start/) and [kubectl](https://kubernetes.io/docs/tasks/tools/) and start Docker Desktop in Linux containers mode. Run this lab from a terminal on your own computer.

```sh
minikube start --driver=docker
kubectl --context=minikube get nodes
kubectl --context=minikube create namespace k8s-beginner
```

The node should show `Ready`. If the namespace already exists from an earlier run, continue. The commands explicitly use the `minikube` context to target the local cluster.

## Apply the sample and check the rollout

<a href="../../../assets/examples/kubernetes/hello-nginx.yaml" download>Download hello-nginx.yaml</a>. Run these commands from the folder where you saved the file.

```sh
kubectl --context=minikube -n k8s-beginner apply -f hello-nginx.yaml
kubectl --context=minikube -n k8s-beginner rollout status deployment/hello-nginx
kubectl --context=minikube -n k8s-beginner get deploy,rs,pods,svc
```

Look for `2/2` ready replicas on the Deployment and `1/1` ready containers on each of its two Pods. You'll also see a ReplicaSet and a Service of type `ClusterIP`. The names and addresses that Kubernetes generates will vary.

## Open NGINX in your browser

Run this command and leave the terminal open.

```sh
kubectl --context=minikube -n k8s-beginner port-forward service/hello-nginx 8080:80
```

Open [http://localhost:8080](http://localhost:8080). You should see **Welcome to nginx!**. The port forward takes a connection to local port 8080 and forwards it to port 80 on a Pod selected through the Service. This is a way to try the app locally. The Service itself stays inside the cluster.

If port 8080 is in use, use `8081:80` and open [http://localhost:8081](http://localhost:8081). Press **Ctrl+C** to stop the port forward. Keep the app running for the next lesson.
