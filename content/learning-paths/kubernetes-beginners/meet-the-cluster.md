---
title: What Kubernetes does
summary: Learn why Kubernetes exists and how images, Pods, Deployments and Services fit together.
order: 1
visual:
  scene: rollout
  label: Desired replicas ready
  ready: 2
  total: 2
  caption: With two replicas requested, Kubernetes works to keep two Pods running. If a Pod is deleted, a controller creates a replacement.
diagram: {"type":"hierarchy","title":"From AWS to a running app","intro":"The outer boxes show where resources are grouped. Inside the namespace, controllers manage the running copies.","root":{"label":"AWS Cloud","text":"Your account and region, for example us-west-2.","tone":"orange","children":[{"label":"EKS cluster","text":"AWS manages the Kubernetes control plane. Worker capacity runs Pods.","tone":"blue","edge":"Hosts the cluster","children":[{"label":"Namespace","text":"A logical scope for app resources, for example demo-dev.","tone":"green","edge":"Groups names and resources","children":[{"label":"Deployment","text":"Describes the app, image, replica count and rollout strategy.","tone":"violet","edge":"In this namespace","children":[{"label":"ReplicaSet","text":"Keeps the requested number of matching Pods present.","tone":"rose","edge":"Deployment manages it","children":[{"label":"Pod","text":"The scheduled unit. It runs on a worker node and can hold several containers.","tone":"blue","edge":"ReplicaSet creates it","tag":"Pod","children":[{"label":"Init container","text":"Optional setup such as preparing a shared file; a regular init container runs to completion.","tone":"orange","edge":"Runs before the app"},{"label":"App container","text":"Runs the main process, such as NGINX. Readiness determines when it can take traffic.","tone":"green","edge":"Starts after regular init containers complete"}]}]}]}]}]}]},"feedback":"The namespace is a logical boundary. The Pod runs on a worker node, and the Service is a separate object that finds ready Pods by label."}
---

## Start with a web server

You can run one NGINX container on your laptop. When you need several copies, you also need a way to start them, replace failed ones, and give callers a stable address. Kubernetes provides those controls. You describe what you want and its controllers work to make the running system match.

| Term | What it means in this lab |
| --- | --- |
| Image | The packaged NGINX software fetched from a container registry. |
| Container | A running instance of that image. |
| Pod | The unit Kubernetes schedules. Each lab Pod runs one NGINX container. |
| Node | A machine where Pods can run. A local lab can use one node for everything. |
| Deployment | Describes the Pod template and the desired number of replicas. It manages a ReplicaSet, which creates and replaces Pods. |
| Service | Gives callers a stable address for a group of Pods selected by label. |

## Who runs the cluster?

A **cluster** is the whole Kubernetes system. The **control plane** accepts changes through its API, keeps track of cluster state and decides where Pods should run. On each node, the **kubelet** works with a container runtime to start the containers for its assigned Pods.

A **namespace** groups resources within a cluster. This course uses a namespace called `k8s-beginner` so the lab objects are easy to find.

## Two kinds of deployment

First you **set up Kubernetes itself**. Minikube creates a small cluster on your computer. On AWS, Amazon EKS provides a managed control plane, with compute configured to run your workloads.

Then you **deploy an app to the cluster**. You'll use `kubectl` to send the NGINX manifest to the Kubernetes API. The same Deployment and Service concepts apply to both Minikube and EKS.

[Read more about Kubernetes components](https://kubernetes.io/docs/concepts/overview/components/)
