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
