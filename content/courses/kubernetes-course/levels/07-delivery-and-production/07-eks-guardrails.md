---
objectives: ["Separate human access, workload access and capacity limits.", "Use a namespace quota and identify costs it cannot show."]
story: ["The new branch has limited oven time and a budget. A cook needs a small badge, and a shift lead can approve larger changes.", "Neither a badge nor a limit on ovens tells you the total amount on the electricity bill."]
diagrams: [{"title": "Three checks protect a branch", "description": "Apply each policy where its decision lives.", "steps": [{"icon": "api", "label": "Human access", "caption": "Choose who can manage the cluster and what they can change."}, {"icon": "pod", "label": "Workload access", "caption": "Give apps their own permissions and safe Pod settings."}, {"icon": "node", "label": "Capacity", "caption": "Limit resource requests and plan node capacity for peaks."}]}, {"title": "A quota and a bill answer different questions", "description": "Measure usage and costs alongside declared capacity.", "steps": [{"icon": "api", "label": "Quota usage", "caption": "Shows declared requests and counts."}, {"icon": "node", "label": "Actual consumption", "caption": "Measure CPU, memory and node capacity."}, {"icon": "image", "label": "Allocated cost", "caption": "Attribute compute, storage, network and shared services."}]}]
mapping: ["rbac", "service-account", "pod-security-admission", "resource-quota", "cost-allocation"]
mistakes: [{"title": "Set a quota and assume AWS spending is capped.", "notice": "Cloud charges include items outside the namespace quota."}, {"title": "Reduce requests until the bill looks smaller on paper.", "notice": "Compare actual performance and capacity headroom first."}]
mnemonic: "Keys, capacity, receipts."
rule: "Control who can act, how much they can request, and how actual spend is measured."
recap: ["Human and workload identities have different jobs.", "A quota limits declared requests or counts.", "Cloud cost includes details outside the Kubernetes quota."]
reference: {"url": "learning-paths/kubernetes-roadmap/production-eks/index.html", "title": "Production EKS"}
docs: "https://docs.aws.amazon.com/eks/latest/best-practices/security.html"
lab_files: ["assets/examples/kubernetes-course/delivery-and-production/pizza-guardrails.yaml"]
lab: |
  Apply an isolated quota and a small Restricted Pod. The practice only uses Minikube.

  ```bash
  kubectl --context=pizza-lab apply -f pizza-guardrails.yaml
  kubectl --context=pizza-lab -n pizza-budget wait --for=condition=Ready pod/budget-counter --timeout=120s
  kubectl --context=pizza-lab -n pizza-budget describe resourcequota counter-budget
  kubectl --context=pizza-lab -n pizza-budget get pod budget-counter -o wide
  ```

  Expected evidence

  ```text
  Resource         Used   Hard
  pods             1      2
  requests.cpu     100m   250m
  requests.memory  48Mi   128Mi
  ```

  Apply sets the namespace guard and starts one allowed Pod. Wait checks it can run. Describe compares requested capacity with the budget. Get shows placement. If you add a second identical Pod, 200m fits; a third fails the count and CPU budgets.

  ### Clean up

  ```bash
  kubectl --context=pizza-lab delete namespace pizza-budget
  ```
---

## Give people and apps different powers

For EKS, map signed-in people to authorised Kubernetes access with access entries or your existing configured method. Use RBAC for specific operations. Use a separate identity for each AWS workload that needs it.

A limit on how much a namespace may request is a **ResourceQuota**. Policies can also reject unsafe Pods.

<!-- second-diagram -->

## Measure usage, then attribute cost

Connecting expenses to teams or apps is **cost allocation**. Track node hours, storage, load balancers, outbound traffic and other shared spend.

For example, four nodes at a fictional rate of 0.10 per hour for 24 hours cost 9.60 for compute. That calculation excludes other charges. Right-size requests using observed load and keep margin for failures.
