---
objectives: ["Separate Kubernetes permission from AWS permission.", "Match an EKS ServiceAccount to a narrowly scoped AWS role."]
story: ["The menu importer can read orders at the restaurant. It also needs one file from a supplier.", "A permanent shared supplier password would give every worker the same outside access."]
diagrams: [{"title": "Ask for temporary AWS credentials", "description": "An EKS workload can exchange proof of identity for AWS credentials.", "steps": [{"icon": "pod", "label": "Importer Pod", "caption": "The Pod selects the menu-import ServiceAccount."}, {"icon": "api", "label": "Identity issuer", "caption": "The EKS token identifies the namespace and account."}, {"icon": "api", "label": "AWS role", "caption": "AWS checks the issuer and subject before issuing short-lived credentials."}]}, {"title": "Trust and permissions answer separate questions", "description": "The trust policy lets the workload use a role. The permissions policy limits its work.", "steps": [{"icon": "api", "label": "Trust policy", "caption": "Check the token audience and exact ServiceAccount subject."}, {"icon": "image", "label": "Permissions policy", "caption": "Allow reading only the menu object."}, {"icon": "network", "label": "Supplier file", "caption": "The app uses temporary AWS credentials to request the object."}]}]
mapping: ["service-account", "irsa", "oidc", "iam-trust-policy", "iam-permissions-policy", "eks-pod-identity"]
mistakes: [{"title": "The Pod’s Kubernetes read permissions work but AWS denies access.", "notice": "Inspect the AWS identity, trust conditions and role permissions separately."}, {"title": "A ServiceAccount annotation feeds credentials into Minikube.", "notice": "IRSA depends on EKS identity configuration and AWS trust."}]
mnemonic: "Trust asks who. Permissions ask what."
rule: "Match the expected workload in trust and grant the role access only to the AWS resources it needs."
recap: ["A workload can use temporary credentials instead of long-lived keys.", "IRSA trust checks the issuer and intended workload.", "Kubernetes RBAC and AWS IAM control different actions."]
reference: {"url": "learning-paths/kubernetes-roadmap/security/index.html", "title": "Kubernetes security"}
docs: "https://docs.aws.amazon.com/eks/latest/userguide/iam-roles-for-service-accounts.html"
lab_files: ["assets/examples/kubernetes-course/security/pizza-irsa.yaml", "assets/examples/kubernetes-course/security/pizza-irsa-trust.json", "assets/examples/kubernetes-course/security/pizza-s3-read.json"]
lab: |
  Download all three files. They use fictional AWS identifiers. The local lab creates only a Kubernetes namespace and account.

  ```bash
  kubectl --context=pizza-lab apply -f pizza-irsa.yaml
  kubectl --context=pizza-lab -n pizza-aws get serviceaccount menu-import -o yaml
  ```

  ```text
  name: menu-import
  namespace: pizza-aws
  eks.amazonaws.com/role-arn: arn:aws:iam::123456789012:role/pizza-menu-reader
  ```

  Read the account fields in the output. Open the trust JSON and find the condition ending in `:sub`. Its value is `system:serviceaccount:pizza-aws:menu-import`.

  Open the permissions JSON. It permits `s3:GetObject` for one object. The local annotation alone cannot obtain AWS credentials. That requires a real EKS identity setup, matching AWS role, and supported AWS client.

  ### Clean up

  ```bash
  kubectl --context=pizza-lab delete namespace pizza-aws
  ```
---

## Give one workload an outside pass

AWS runs managed Kubernetes through **Elastic Kubernetes Service (EKS)**. AWS controls access through **Identity and Access Management (IAM)**.

**IAM roles for service accounts (IRSA)** connects a Kubernetes identity to temporary AWS credentials. It uses a standard for verifying an issuer of identity tokens called **OpenID Connect (OIDC)**.

<!-- second-diagram -->

## Read who may enter and what they may do

The **IAM trust policy** checks who can use a role. The token subject names the Kubernetes namespace and ServiceAccount. The audience says the token is meant for AWS Security Token Service.

The **IAM permissions policy** limits actions on AWS resources. **EKS Pod Identity** is another option. It uses an EKS association and its agent in supported environments. Check the support requirements before choosing.
