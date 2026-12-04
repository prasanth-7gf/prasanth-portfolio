---
title: Kubernetes for beginners
summary: Start a local cluster, read a Deployment and Service manifest, then run and inspect your first NGINX app.
level: Beginner
order: 2
visual:
  scene: rollout
  label: Ready NGINX replicas
  ready: 2
  total: 2
  caption: The lab asks Kubernetes to keep two NGINX Pods ready. You'll see how a single YAML file describes the app and its Service.
diagram: {"type":"flow","title":"Your first Kubernetes deployment","intro":"Follow one web server from the diagram to a browser.","nodes":[{"label":"Build the mental model","text":"Learn where the cluster, namespace, Deployment, and Pod fit.","tone":"blue"},{"label":"Read the YAML","text":"Match the Deployment’s Pod labels with the Service selector.","tone":"violet","edge":"Describe the app"},{"label":"Run the lab","text":"Deploy two NGINX replicas on Minikube and port-forward the Service.","tone":"orange","edge":"Apply and verify"},{"label":"Watch recovery","text":"Delete one lab Pod and watch a ReplicaSet create a replacement.","tone":"green","edge":"Observe reconciliation"}]}
---

You'll build a small Kubernetes lab on your own computer, deploy a web server, and see how Kubernetes replaces a Pod when you remove it. Every module uses the same NGINX example.

Start with the first lesson if Kubernetes is new to you. The lab uses Minikube and Docker Desktop, so you can practice without an AWS account. Basic terminal commands are enough to get started.

After the lab, continue with [Kubernetes from rollout to request](../kubernetes-delivery/index.html) to learn about rollout status, request routing, and autoscaling.

See the [Kubernetes concept roadmap](../kubernetes-roadmap/index.html) for the full checklist, advanced labs and 60-day study plan.
