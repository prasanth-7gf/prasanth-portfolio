---
title: Operate Helm releases and check CI access
summary: Inspect deployed values, preview upgrades, roll back by revision, and diagnose an AWS OIDC trust error.
order: 7
visual:
  scene: page
  label: Helm release checklist
  items: [Read release history, Render proposed changes, Apply reviewed upgrade, Verify rollout]
  caption: Compare the proposed chart and values with the installed release before applying a change.
diagram: {"type":"flow","title":"From chart edit to verified release","intro":"Inspect the current release and preview changes before applying.","nodes":[{"label":"Current release","text":"Read the deployed chart, values and revision history.","tone":"blue","tag":"helm history"},{"label":"Proposed release","text":"Pin the chart version and render the planned values.","tone":"violet","edge":"Preview changes","tag":"dry-run"},{"label":"Upgrade","text":"Apply the reviewed release and check workload rollout.","tone":"orange","edge":"Release change"},{"label":"Verify or roll back","text":"Verify app health. If recovery calls for rollback, choose the known good revision.","tone":"green","edge":"Decide from evidence","tag":"helm status"}],"feedback":"If CI fails before deployment, identify whether role assumption failed or Kubernetes denied a later action."}
---

## Inspect a release

```bash
helm list -n monitoring
helm status loki -n monitoring
helm history loki -n monitoring
helm get values loki -n monitoring
helm get values loki -n monitoring --all
```
Use `--all` to include computed defaults. Values can contain sensitive data. Use the chart and pinned version from your release configuration. The following preview assumes `grafana/loki` is the chart you actually intend to upgrade. Replace `CHART_VERSION` and use the values for that chart. Existing Loki Stack installations require their chart or a separate migration plan.

```bash
helm upgrade loki grafana/loki --version CHART_VERSION -n monitoring -f values-loki.yaml --dry-run --debug --hide-secret
```
`--hide-secret` hides Secret manifests in supported Helm versions. Check `helm upgrade --help` for flags before sharing any dry-run output. After review, run the upgrade without the preview flags and check `helm status` and the workload rollout.

## Roll back when the release is the problem

Choose the known-good revision from `helm history`. The example uses revision 3. Rolling back changes the running release and does not reverse external side effects such as database migrations.

```bash
helm rollback loki 3 -n monitoring --wait
```

## Diagnose an OIDC AccessDenied in CI

```bash
aws iam get-role --role-name example-ci-deploy --query Role.AssumeRolePolicyDocument
aws sts get-caller-identity
```
Check which command failed. An error at `AssumeRoleWithWebIdentity` points to role trust or token claims. Verify the OIDC provider, the `aud` claim and the exact `sub` for the repository, branch or GitHub environment. Verify that the workflow can request the token with `id-token: write`. After role assumption succeeds, an EKS API denial points to the role's cluster access and Kubernetes permissions.

[Helm upgrade flags](https://helm.sh/docs/helm/helm_upgrade/) · [AWS IAM GitHub OIDC guidance](https://docs.aws.amazon.com/IAM/latest/UserGuide/id_roles_create_for-idp_oidc.html)
