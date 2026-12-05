Start with the question you want to answer. In this sheet, **replace uppercase placeholders** such as POD, DEPLOYMENT, and CONTEXT. Read the active context and name the namespace before changing anything. Course labs use the explicit context pizza-lab.

## First look

**Remember: context → get → describe → logs → top.** Events and previous logs are often the shortest path to a cause.

```bash
kubectl config current-context
kubectl config get-contexts
kubectl config use-context CONTEXT
kubectl get namespaces
kubectl get nodes -o wide
kubectl get pods -A -o wide
kubectl -n NAMESPACE get pod POD -w
kubectl -n NAMESPACE describe pod POD
kubectl -n NAMESPACE get events --sort-by=.metadata.creationTimestamp
kubectl top nodes
kubectl -n NAMESPACE top pods --containers
```

Top needs a working resource metrics API. A completed one-time Pod can be healthy. Read its expected lifecycle before treating it as a failure.

## Identity and permissions

```bash
kubectl auth whoami
kubectl -n NAMESPACE auth can-i list pods
kubectl -n NAMESPACE auth can-i get secrets --as=system:serviceaccount:NAMESPACE:SA
kubectl -n NAMESPACE get serviceaccounts,roles,rolebindings
aws sts get-caller-identity
aws eks describe-cluster --name CLUSTER --region REGION --query 'cluster.resourcesVpcConfig.endpointPrivateAccess'
aws eks update-kubeconfig --region REGION --name CLUSTER
```

The impersonation check needs permission to act as the named identity. A private EKS endpoint needs a working network path from your current host. An authentication error and an RBAC denial take different checks.

## Logs, restarts, and processes

```bash
kubectl -n NAMESPACE logs POD -c CONTAINER
kubectl -n NAMESPACE logs POD -c CONTAINER --previous
kubectl -n NAMESPACE logs POD --all-containers --since=1h --timestamps --prefix
kubectl -n NAMESPACE logs POD -c CONTAINER -f --tail=100
kubectl -n NAMESPACE exec POD -c CONTAINER -- sh -c "id; ls -l"
kubectl -n NAMESPACE get pod POD -o yaml
```

Use the container that failed. Look at **Last State**, **Reason**, exit code, restarts and events. A minimal image may have no shell. Read [logs and events](../06-observability/logs-and-events/) and [container restarts](../06-observability/restarting-containers/).

## Services, routes, and DNS

```bash
kubectl -n NAMESPACE get svc,ingress
kubectl -n NAMESPACE get gateway,httproute
kubectl -n NAMESPACE describe svc SERVICE
kubectl -n NAMESPACE get endpointslices -l kubernetes.io/service-name=SERVICE -o yaml
kubectl -n NAMESPACE get pods --show-labels
kubectl -n NAMESPACE exec POD -- nslookup SERVICE.NAMESPACE.svc.cluster.local
kubectl -n NAMESPACE port-forward svc/SERVICE 8080:80
```

Gateway and HTTPRoute require the Gateway API resource definitions. Use a debug client that has the right network policy and DNS tools. A port-forward can test an app without proving that the original route works.

## Capacity, scheduling, and node maintenance

```bash
kubectl get nodes -o wide --sort-by=.metadata.creationTimestamp
kubectl describe node NODE
kubectl get pods -A --field-selector spec.nodeName=NODE -o wide
kubectl -n NAMESPACE get hpa,pdb
kubectl -n NAMESPACE describe hpa HPA
kubectl get nodeclaims,nodepools
kubectl -n karpenter logs deployment/karpenter --since=1h
```

The last two commands apply only where Karpenter is installed under that name and namespace. Check capacity and disruption budgets before touching a live node.

### Controlled maintenance

When authorised and with capacity available, cordon to prevent most new scheduling. Drain uses the eviction path and can block on a budget. Review what would be removed. Adding --delete-emptydir-data permits loss of that temporary data.

```bash
kubectl drain NODE --ignore-daemonsets --dry-run=server
kubectl cordon NODE
kubectl drain NODE --ignore-daemonsets
kubectl uncordon NODE
```

For a stuck Pod, inspect its finalizers and node first. A finalizer is a marker that lets a controller complete cleanup. Force deletion can remove the API record before the process is confirmed stopped. Removing finalizers can skip cleanup. Keep both actions for a reviewed last-resort runbook.

## Deployments, DaemonSets, Jobs, and storage

```bash
kubectl -n NAMESPACE rollout status deployment/DEPLOYMENT --timeout=120s
kubectl -n NAMESPACE rollout history deployment/DEPLOYMENT
kubectl -n NAMESPACE rollout status daemonset/DAEMONSET --timeout=120s
kubectl -n NAMESPACE get deployment,replicaset,daemonset,statefulset
kubectl -n NAMESPACE get jobs,cronjobs
kubectl -n NAMESPACE logs job/JOB
kubectl -n NAMESPACE get configmaps,secrets
kubectl -n NAMESPACE get pvc
kubectl get pv,storageclass
kubectl -n NAMESPACE describe pvc PVC
```

Check workload history before a rollback. Restart changes the Pod template annotation to replace Pods; undo changes the selected Deployment revision.

```bash
kubectl -n NAMESPACE rollout restart deployment/DEPLOYMENT
kubectl -n NAMESPACE rollout undo deployment/DEPLOYMENT --to-revision=REVISION
```

## Validate and deliver

```bash
kubectl api-resources
kubectl explain deployment.spec.template.spec
kubectl -n NAMESPACE diff -f manifest.yaml
kubectl -n NAMESPACE apply --dry-run=server -f manifest.yaml
kubectl -n NAMESPACE apply -f manifest.yaml
kubectl kustomize overlays/practice
helm lint ./chart
helm template RELEASE ./chart
helm -n NAMESPACE list
helm -n NAMESPACE history RELEASE
helm -n NAMESPACE get values RELEASE
helm -n NAMESPACE upgrade RELEASE ./chart -f values.yaml --dry-run --hide-secret
helm -n NAMESPACE rollback RELEASE REVISION
```

Diff can return 1 when it finds differences. Keep rendered Secrets out of shared logs. Match Helm and kubectl to the same intended cluster before any write.

## Companion Linux, networking, and database checks

**Remember: id → ls -l → tail → ss → df.** Run network checks from the host that saw the problem.

```bash
id
ls -l PATH
namei -l PATH
command -v setfacl
find . -name "FILENAME"
rg -n "PATTERN" .
ps aux
ss -lntp
ss -lntp 'sport = :3003'
tail -n 100 -f app.log
journalctl -u SERVICE -n 100
systemctl status SERVICE
dmesg -T
df -h
du -h --max-depth=1 .
free -h
top
nslookup HOST
curl -v --max-time 10 URL
nc -vz HOST 3003
ip a
ip route
```

For an approved bastion path, forward only to a destination you can access and keep the local bind private. Inspect a public key fingerprint without printing its private key.

```bash
ssh-keygen -lf KEY_PATH.pub
ssh -i KEY_PATH -N -L 127.0.0.1:5435:DB_HOST:5432 BASTION_USER@BASTION_HOST
psql -h 127.0.0.1 -p 5435 -U DB_USER -d DB_NAME
aws iam get-role --role-name ROLE --query Role.AssumeRolePolicyDocument
```

Try plain EXPLAIN before using EXPLAIN ANALYZE on a production query. ANALYZE executes the statement. Review the AWS trust policy issuer, audience, and subject when a role assumption fails.

```sql
SELECT pid, now() - query_start AS runtime, state, wait_event
FROM pg_stat_activity
WHERE state <> 'idle'
ORDER BY runtime DESC;
```

Use [the kubectl reference](https://kubernetes.io/docs/reference/kubectl/) or command-specific help when you forget a flag.

```bash
kubectl logs --help
kubectl explain pod.spec
man ss
```
