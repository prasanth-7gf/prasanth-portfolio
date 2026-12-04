---
title: Follow Kubernetes networking end to end
summary: Connect CNI, DNS, Services, Ingress and NetworkPolicy, then diagnose one failed route.
order: 2
visual:
  scene: page
  label: A request in the cluster
  items: ["Client and DNS","Service or gateway","Ready endpoints","Pod and port"]
  caption: Use a separate test at each hop to isolate DNS, routing, selection and application failures.
---

## How Pods across nodes communicate

Each Pod gets an IP and a network namespace shared by its containers. Containers in the same Pod can use localhost. The cluster’s CNI (Container Network Interface) implementation configures Pod networking. Routing or encapsulation between nodes depends on the implementation. CoreDNS usually resolves cluster names. The Service data plane can be implemented with kube-proxy or by the network provider.

<figure class="lesson-flow">
<figcaption>Trace a request to a healthy Pod</figcaption>
<ol role="list">
<li><strong>Name</strong>Cluster DNS resolves the Service name. Short names normally resolve in the caller’s namespace.</li>
<li><strong>Service</strong>ClusterIP gives clients a stable virtual IP and port.</li>
<li><strong>Backends</strong>EndpointSlices record Pod addresses, ports and readiness for a Service.</li>
<li><strong>Listener</strong>The data plane sends traffic to the selected ready backend on its target port.</li>
</ol>
</figure>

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
