---
title: Design a production EKS cluster
summary: Connect AWS networking, access, availability, storage, recovery and cost in one cluster design.
order: 8
visual:
  scene: page
  label: Production EKS design
  items: ["Network and endpoints","Compute and placement","Identity and data","Recovery and costs"]
  caption: Plan the API path and the application traffic path separately, then test one failure in each.
diagram: {"type":"branches","title":"EKS has two different traffic paths","intro":"Inspect the route used by your terminal separately from the route used by your customers.","nodes":[{"label":"Operator or CI → API endpoint","text":"The terminal or runner reaches the public or private endpoint. IAM access and Kubernetes authorization govern API calls.","tone":"violet","edge":"Manage the cluster","tag":"HTTPS API"},{"label":"Customer → DNS → load balancer → app","text":"Route 53 can point to an ALB or NLB. Verify the listener, target health, port mapping and app response.","tone":"green","edge":"Use the application","tag":"App traffic"}],"feedback":"A successful kubectl command proves the API route works. Run a real request to check the customer route.","root":{"label":"Amazon EKS cluster","text":"The AWS managed control plane serves the Kubernetes API. The workload runs on compute in the cluster network.","tone":"blue","tag":"EKS"}}
---

## Map the control and traffic paths

The AWS Load Balancer Controller reconciles supported Ingress and Service objects with AWS load balancers. Choose an ALB for HTTP routing or an NLB for transport-level traffic. Choose where to terminate TLS, place WAF on a supported HTTP entry point if required, and check target registration and Pod selectors. VPC CNI IP capacity, security groups and cross-zone paths affect whether a target is reachable.

AWS manages the EKS control plane. Design worker capacity and subnets across Availability Zones, and decide whether the API endpoint is private or publicly reachable with restrictions. CI and operators must be able to reach that API. The AWS VPC CNI commonly assigns VPC addresses to Pods. Budget subnet IPs separately from CPU and memory.

| Design choice | What to verify |
| --- | --- |
| Managed node groups, Karpenter, or Fargate | Workload requirements, disruption, scaling behavior, and DaemonSet or volume compatibility |
| Identity and image delivery | Access entries and RBAC for callers, IRSA or Pod Identity for workloads, and ECR access |
| Add-ons and versions | CoreDNS, VPC CNI, kube-proxy, CSI and supported Kubernetes version combinations |
| Durable data | EBS zone placement or EFS sharing, Secrets Manager integration, backups and timed restore drills |
| Availability | Replica spread, readiness, PodDisruptionBudgets, autoscaling headroom and documented failover |
| Cost | Requests vs usage, Spot for interruption-tolerant work, idle nodes, cross-AZ traffic, NAT and observability costs |

## Make capacity and recovery measurable

If asked to support one million users, ask for peak requests per second, concurrency, latency objective, payload size and regions. Load test the app and dependencies with those inputs before picking node sizes. Keep a rollback plan for workloads and read release notes for cluster and add-on upgrades. Test a simulated AZ or node failure, a rollback, and a restore against your RTO and RPO. Maintain a smaller baseline and scale for actual demand.

```bash
aws eks describe-cluster --region us-west-2 --name example-eks --query 'cluster.{version:version,vpc:resourcesVpcConfig}'
kubectl get nodes -L topology.kubernetes.io/zone
kubectl -n kube-system get pods -o wide
```
Use an authorized sandbox. The lab can also be done as a design exercise using the [EKS Best Practices Guide](https://docs.aws.amazon.com/eks/latest/best-practices/introduction.html) and [networking guidance](https://docs.aws.amazon.com/eks/latest/best-practices/networking.html). For a denied request, follow [EKS access checks](../../kubernetes-delivery/cluster-access/index.html).
