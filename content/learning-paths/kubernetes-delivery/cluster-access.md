---
title: Connect to EKS and check access
summary: Identify your AWS role, select the intended cluster, and separate network, authentication and permissions errors.
order: 4
visual:
  scene: page
  label: Before you troubleshoot
  items: [AWS identity, Kubernetes context, API connection, RBAC permission]
  caption: The AWS CLI identifies your IAM role. Kubernetes checks its own identity and permissions after the API is reachable.
---

## Start with the identity and target

Examples in this path use a fictional cluster named `example-eks`, a namespace named `demo-qa`, and an app named `demo-api`. Substitute your own values. Use the AWS profile your team assigned to you and run these checks from the same terminal or host where kubectl failed.

```bash
aws sts get-caller-identity
kubectl config current-context
kubectl config get-contexts
```
Writing kubeconfig can change your current context. Use an alias you can recognize and specify that context explicitly when working across environments. The AWS CLI must be able to describe the cluster, and kubectl must reach its API.

```bash
aws eks update-kubeconfig --region us-west-2 --name example-eks --alias example-eks
kubectl config use-context example-eks
kubectl --context example-eks auth whoami
kubectl --context example-eks auth can-i list pods -n demo-qa
kubectl --context example-eks auth can-i delete pods -n monitoring
kubectl --context example-eks auth can-i get pods -n demo-qa --as=example-user
```
The final check asks to impersonate another Kubernetes user. It requires permission to impersonate that identity. A check for your own identity needs no `--as` flag.

## Decide what the error means

<figure class="lesson-flow">
<figcaption>Where the request stops</figcaption>
<ul role="list">
<li><strong>Timeout or DNS error</strong>Check how your terminal reaches the EKS API endpoint.</li>
<li><strong>Unauthorized</strong>Check the AWS credentials and whether the IAM principal has cluster access.</li>
<li><strong>Forbidden</strong>The API recognized an identity. Check its permissions for the resource and namespace.</li>
</ul>
</figure>

For a private endpoint, check DNS, network routes and HTTPS access from the relevant VPC or connected network. If you run kubectl from WSL or a bastion, verify from there. An EC2 shell may pick up its instance role if your intended credentials are absent. For authorization, check EKS access entries and policies, the legacy `aws-auth` mapping if the cluster still uses it, and Kubernetes RBAC. If a permission check returns `no`, use the correct authorized role or request the missing access.

[Amazon EKS cluster endpoint access](https://docs.aws.amazon.com/eks/latest/userguide/cluster-endpoint.html) · [Amazon EKS access entries](https://docs.aws.amazon.com/eks/latest/userguide/access-entries.html)
