---
title: Follow Kubernetes networking end to end
summary: Connect CNI, DNS, Services, Ingress and NetworkPolicy, then diagnose one failed route.
order: 2
visual:
  scene: page
  label: A request in the cluster
  items: ["Client and DNS","Service or gateway","Ready endpoints","Pod and port"]
  caption: Use a separate test at each hop to isolate DNS, routing, selection and application failures.
diagram: {"type":"flow","title":"What a Service does with an internal request","intro":"Follow a request from the name a client uses to the Pod that answers it.","nodes":[{"label":"CoreDNS","text":"Resolve the Service name. Short names normally look in the caller’s namespace.","tone":"blue","tag":"Name"},{"label":"ClusterIP Service","text":"A stable virtual address and port identify the Service.","tone":"violet","edge":"Find the Service","tag":"IP:port"},{"label":"EndpointSlice and data plane","text":"Find ready endpoints. The network implementation forwards to a selected backend.","tone":"cyan","edge":"Resolve the backend","tag":"Pod IP"},{"label":"Pod application","text":"The listener receives traffic at targetPort if the network path and policy allow it.","tone":"green","edge":"Deliver the packet","tag":"App port"}],"feedback":"Ingress or Gateway API can handle the external HTTP route before the Service. CNI networking connects Pods and nodes."}
---

## How Pods across nodes communicate

Each Pod gets an IP and a network namespace shared by its containers. Containers in the same Pod can use localhost. The cluster’s CNI (Container Network Interface) implementation configures Pod networking. Routing or encapsulation between nodes depends on the implementation. CoreDNS usually resolves cluster names. The Service data plane can be implemented with kube-proxy or by the network provider.

| Type | When to use it |
| --- | --- |
| ClusterIP | Internal callers need a stable name and IP |
| NodePort | You need a port allocated on nodes |
| LoadBalancer | A supported provider should provision or configure an external or internal load balancer |
| ExternalName | DNS alias to an external hostname |
| Headless Service | Clients should discover individual backends via DNS |

Ingress defines HTTP(S) routes and needs an Ingress controller. Gateway API separates infrastructure ownership (GatewayClass and Gateway) from routes such as HTTPRoute. It also requires a compatible controller. A NetworkPolicy selects Pods and controls L3/L4 ingress or egress if the network implementation enforces it. Policies are additive, and the default allows traffic for a direction unless a policy selects the Pod for that direction. A default deny egress policy needs explicit allowances for DNS and other dependencies.

## Understand the data plane and security boundary

- **iptables and nftables** are Linux packet filtering and translation interfaces. In a cluster that uses kube-proxy, its selected mode determines how it implements Service forwarding. An **eBPF** implementation such as Cilium can handle these functions differently. Calico and Cilium provide networking or policy features depending on configuration. Check your cluster’s actual implementation before looking for rules.
- **DNAT** changes a packet's destination, for example from a Service IP and port to a backend IP and port. **SNAT** changes its source address. Whether an external client IP is preserved depends on the Service settings and load balancer configuration. Inspect where TLS terminates and whether traffic after that hop is encrypted.
- A service mesh such as **Istio** can use mTLS for mutual workload authentication and encrypted traffic. A mesh policy and a Kubernetes NetworkPolicy act at different layers.

## Verify DNS and endpoints from the lab

Keep the NGINX lab running. A curl from your workstation tests a different path than a request from inside the cluster.

```bash
kubectl --context=minikube -n k8s-beginner get svc hello-nginx
kubectl --context=minikube -n k8s-beginner get endpointslice -l kubernetes.io/service-name=hello-nginx
kubectl --context=minikube -n k8s-beginner run netcheck --rm -i --restart=Never --image=busybox:1.37 -- wget -qO- http://hello-nginx
```
If the name resolves but the request fails, check the route, ready endpoints, port, listener and policy. Continue with [Service troubleshooting](../../kubernetes-delivery/trace-a-request/index.html).

[Service types](https://kubernetes.io/docs/concepts/services-networking/service/) · [NetworkPolicy](https://kubernetes.io/docs/concepts/services-networking/network-policies/) · [Gateway API](https://gateway-api.sigs.k8s.io/)
