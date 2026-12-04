---
title: Secure workloads and delivery
summary: Separate Kubernetes and AWS permissions, restrict how Pods run, and verify what reaches a cluster.
order: 5
visual:
  scene: page
  label: Security checkpoints
  items: ["Workload identity","Admission and runtime","Network and secrets","Image verification"]
  caption: RBAC answers API permission questions. NetworkPolicy and Pod security controls apply to different boundaries.
diagram: {"type":"branches","title":"Three security boundaries for one workload","intro":"Find the control that answers each permission question.","nodes":[{"label":"Kubernetes API","text":"RBAC checks verbs and resources; admission applies policies to writes.","tone":"violet","edge":"Can it list Pods?"},{"label":"AWS resource","text":"EKS Pod Identity or IRSA can provide credentials. IAM permissions govern the AWS action.","tone":"orange","edge":"Can it read a bucket?"},{"label":"Application traffic","text":"NetworkPolicy limits network access where enforced. TLS or mTLS protects connections.","tone":"cyan","edge":"Can it connect to the app?"}],"feedback":"Use the local RBAC manifest to compare an allowed Pod listing with a denied Secret listing.","root":{"label":"A Pod running with a ServiceAccount","text":"The account identifies the workload. Separate policies control what it can do.","tone":"blue","tag":"Workload identity"}}
---

## Identity and permissions

Authentication identifies the caller. Authorization checks the verb and resource. Admission can validate or mutate an authorized create or update before storage. A ServiceAccount gives a workload Kubernetes identity. Role and RoleBinding can grant access within a namespace. A ClusterRole can describe cluster-scoped permissions or describe permissions reused by RoleBindings. ClusterRoleBinding grants its permissions cluster-wide.

On EKS, an access entry can associate a human or CI IAM principal with cluster access. EKS Pod Identity and IRSA (IAM Roles for Service Accounts) instead give an authorized workload AWS credentials. Pod Identity associates a role with a service account and uses the agent on supported nodes. IRSA uses a cluster OIDC provider and a service account trust relationship. Kubernetes RBAC still governs Kubernetes API operations.

<a href="../../../assets/examples/kubernetes/pod-reader-rbac.yaml" download>Download pod-reader-rbac.yaml</a>

```yaml
apiVersion: v1
kind: ServiceAccount
metadata:
  name: lab-reader
automountServiceAccountToken: false
---
apiVersion: rbac.authorization.k8s.io/v1
kind: Role
metadata:
  name: lab-pod-reader
rules:
  - apiGroups: [""]
    resources: ["pods"]
    verbs: ["get", "list", "watch"]
---
apiVersion: rbac.authorization.k8s.io/v1
kind: RoleBinding
metadata:
  name: lab-pod-reader
subjects:
  - kind: ServiceAccount
    name: lab-reader
    namespace: k8s-beginner
roleRef:
  apiGroup: rbac.authorization.k8s.io
  kind: Role
  name: lab-pod-reader
```

Apply this to the existing `k8s-beginner` namespace on the local Minikube cluster. The verification commands impersonate the ServiceAccount, so use an authorized local administrator.

```bash
kubectl --context=minikube -n k8s-beginner apply -f pod-reader-rbac.yaml
kubectl --context=minikube -n k8s-beginner auth can-i list pods --as=system:serviceaccount:k8s-beginner:lab-reader
kubectl --context=minikube -n k8s-beginner auth can-i list secrets --as=system:serviceaccount:k8s-beginner:lab-reader
kubectl --context=minikube -n k8s-beginner delete -f pod-reader-rbac.yaml
```
Expect `yes` for Pods and `no` for Secrets, assuming another binding has not granted that account wider access.

## Layer the controls

- **Pod Security Standards and securityContext.** Use the appropriate namespace admission profile. Look for nonroot users, dropped capabilities, seccomp, and disabled privilege escalation. A read-only root filesystem can be another control if your app supports it.
- **NetworkPolicy and encryption.** Scope traffic to required callers and destinations. Use TLS for application traffic and mTLS when both peers need to authenticate.
- **Secret management.** Use encryption at rest, restricted RBAC, and an external secret store where appropriate. An External Secrets Operator can sync data into Kubernetes Secrets. Rotate the source and account for when the app reloads it.
- **Build and admission policy.** Scan images or manifests with Trivy, record an SBOM, pin the reviewed artifact by digest, and sign or verify signatures with Cosign. OPA Gatekeeper or Kyverno can enforce metadata and allowed image rules. Check which signature or attestation mechanism your admission setup supports.

**Practice:** sketch the smallest set of permissions a web workload needs to reach an AWS bucket and read no Kubernetes objects. Identify where to check each denial.

[Kubernetes RBAC](https://kubernetes.io/docs/reference/access-authn-authz/rbac/) · [Pod Security Standards](https://kubernetes.io/docs/concepts/security/pod-security-standards/) · [AWS workload identity](https://docs.aws.amazon.com/eks/latest/userguide/service-accounts.html)
