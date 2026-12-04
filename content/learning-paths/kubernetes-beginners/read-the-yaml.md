---
title: Read your first Kubernetes YAML
summary: Learn what each part of a working NGINX Deployment and ClusterIP Service does.
order: 2
visual:
  scene: search
  label: Service selector and Pod label
  focus: "app: hello-nginx"
  caption: The Service looks for Pods with this label. The same label must appear on the Pods created by the Deployment.
diagram: {"type":"branches","title":"One YAML file, two jobs","intro":"Both objects use the same app label to connect routing and workload management.","nodes":[{"label":"Deployment","text":"Creates Pods by using a template that includes this label.","tone":"violet","edge":"Template places the label","tag":"apps/v1"},{"label":"Service","text":"Selects Pods with this label and maps port 80 to their named HTTP port.","tone":"green","edge":"Selector matches the label","tag":"v1"}],"feedback":"If those labels differ, the app can be healthy while the Service has no matching Pods.","root":{"label":"Named app label","text":"The Pod template has app: hello-nginx.","tone":"blue","tag":"app: hello-nginx"}}
---

## Get the sample manifest

<a href="../../../assets/examples/kubernetes/hello-nginx.yaml" download>Download hello-nginx.yaml</a>

A **manifest** is a file that describes Kubernetes resources. This file contains two YAML documents separated by `---`. Use spaces for indentation.

```yaml
apiVersion: apps/v1
kind: Deployment
metadata:
  name: hello-nginx
spec:
  replicas: 2
  selector:
    matchLabels:
      app: hello-nginx
  template:
    metadata:
      labels:
        app: hello-nginx
    spec:
      containers:
        - name: nginx
          image: nginx:stable-alpine
          ports:
            - name: http
              containerPort: 80
          readinessProbe:
            httpGet:
              path: /
              port: http
---
apiVersion: v1
kind: Service
metadata:
  name: hello-nginx
spec:
  type: ClusterIP
  selector:
    app: hello-nginx
  ports:
    - name: http
      port: 80
      targetPort: http
```

## Read the Deployment from top to bottom

- **`apiVersion: apps/v1` and `kind: Deployment`** tell Kubernetes which resource type and API version to use. **`metadata.name`** gives the Deployment a name.
- **`spec.replicas: 2`** asks for two copies of the Pod. **`spec.selector.matchLabels`** tells the Deployment which Pods belong to it. It must match the labels under **`template.metadata.labels`**.
- **`template.spec.containers`** describes what each Pod runs. This one runs NGINX and defines a port called `http` for port 80. The port declaration names the port that NGINX listens on.
- **`readinessProbe`** asks Kubernetes to send an HTTP request to `/` on the named port. A successful check marks the container ready. A Pod that fails readiness is left out of regular Service traffic.

## Read the Service

- **`type: ClusterIP`** gives the Service an address that clients inside the cluster can use.
- **`selector.app: hello-nginx`** matches the label on the Pods. The Deployment and Service can share a name, but the labels are what connect them.
- **`port: 80`** is where clients connect to the Service. **`targetPort: http`** resolves to the port named `http` on a matching Pod. Here, both ports are 80.

[Read more about Kubernetes Services](https://kubernetes.io/docs/concepts/services-networking/service/)
