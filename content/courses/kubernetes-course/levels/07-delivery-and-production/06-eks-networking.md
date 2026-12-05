---
objectives: ["Draw where traffic and Pods live in a multi-zone design.", "Inspect a Pod rule that spreads copies across zones."]
story: ["Three branches can make the same pizza. If they all use ovens in one building, a power cut stops all of them.", "The plan needs separate buildings and a way to send customers to branches that still work."]
diagrams: [{"title": "An example production network", "description": "A public entrance can lead to apps in private areas.", "steps": [{"icon": "network", "label": "Customer", "caption": "Connects through the public entry."}, {"icon": "network", "label": "Load balancer", "caption": "Distributes allowed traffic to healthy targets."}, {"icon": "node", "label": "Private app subnets", "caption": "Worker capacity exists in several Availability Zones."}, {"icon": "image", "label": "Data tier", "caption": "Place or replicate storage according to its own failure model."}]}, {"title": "Spread independent copies", "description": "The scheduler compares suitable locations for matching Pods.", "steps": [{"icon": "pod", "label": "Three replicas", "caption": "One workload asks for three running copies."}, {"icon": "node", "label": "Zones A, B and C", "caption": "Nodes advertise their zone labels."}, {"icon": "api", "label": "Spread rule", "caption": "A missing eligible zone can leave replicas waiting."}]}]
mapping: ["availability-zone", "vpc", "subnet", "topology-spread", "deployment"]
mistakes: [{"title": "Three replicas always means three zones.", "notice": "Check the node labels, spread rules, and actual placement."}, {"title": "All app Pods moved, but the data was in one failed zone.", "notice": "Plan data replication or restoration separately from Pod placement."}]
mnemonic: "Spread the cooks and plan the fridge."
rule: "Verify app placement and data recovery as two separate parts of a zone failure."
recap: ["Subnets belong to zones.", "Spread rules help place replicas across eligible zones.", "Control-plane availability does not make app data redundant."]
reference: {"url": "learning-paths/kubernetes-roadmap/production-eks/index.html", "title": "Production EKS"}
docs: "https://docs.aws.amazon.com/eks/latest/best-practices/reliability.html"
lab_files: ["assets/examples/kubernetes-course/delivery-and-production/pizza-spread.yaml"]
lab: |
  Use the practice cluster to validate the shape of the Deployment. The exercise creates no AWS resources and does not change node labels.

  ```bash
  kubectl --context=pizza-lab get nodes -L topology.kubernetes.io/zone
  kubectl --context=pizza-lab -n default apply --dry-run=server -f pizza-spread.yaml
  kubectl --context=pizza-lab explain pod.spec.topologySpreadConstraints.minDomains
  ```

  Expected evidence

  ```text
  deployment.apps/pizza-spread created (server dry run)
  minDomains   <integer>
  ```

  The first line shows the zone label, which may be empty in Minikube. The dry run checks the object at the API. Explain shows the scheduling field. With three eligible AWS zones, sketch the 1–1–1 distribution. With fewer than three, a strict rule may leave extra copies Pending.

  ### Clean up

  No cluster objects were created.
---

## Keep a branch open after one location fails

An isolated location within an AWS Region is an **Availability Zone**, or **AZ**. A **virtual private cloud**, or **VPC**, is your AWS network. A **subnet** is one address range in an AZ.

A common EKS design puts workers in private subnets across multiple zones. Public entry points can target them. Keep IP addresses available for Pods and allow only required network paths.

<!-- second-diagram -->

## Spread copies and test loss

A **topology spread constraint** tells the scheduler how far apart copies should be. The sample requires balanced placement across eligible zones.

The AWS-managed EKS control plane has its own availability design. You still manage workload replicas, healthy targets and data recovery. A zone-bound volume needs its own recovery plan.
