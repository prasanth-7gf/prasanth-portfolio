---
title: Check Linux and PostgreSQL from EKS
summary: Inspect permissions, ports, DNS and disk space, then check the database when the evidence points there.
order: 8
visual:
  scene: page
  label: Linux checks
  items: [Identity and files, Process and logs, Network and ports, Disk and memory]
  caption: Run these checks from the host or container that saw the failure whenever possible.
diagram: {"type":"flow","title":"Find the layer causing a slow request","intro":"Use each check to decide whether to move deeper toward the database.","nodes":[{"label":"Host and service","text":"Check process status, CPU or memory pressure, disk space and / or logs.","tone":"blue","tag":"systemctl · df"},{"label":"Listener and network","text":"Verify the listener, DNS result and reachable endpoint from the failed caller.","tone":"cyan","edge":"Check where the request stops","tag":"ss · curl"},{"label":"Database connection","text":"Confirm the client uses the intended host and port or a verified tunnel.","tone":"violet","edge":"Check the downstream hop","tag":"psql"},{"label":"Active PostgreSQL work","text":"Inspect query duration and wait events before changing a workload.","tone":"orange","edge":"Test the database theory","tag":"pg_stat_activity"}]}
---

## Identity and file permissions

Remember **whoami or id → ls -l → tail → ss → df**. Substitute your application directory for `/srv/demo`.

```bash
whoami
id
ls -l /srv/demo
namei -l /srv/demo/app.log
command -v setfacl
find /srv/demo -name '*.log'
grep -rn -- 'connection refused' /srv/demo
```
Use `namei -l` to find a parent directory with restrictive permissions. Use `chmod 600 ~/.ssh/example_db_key` on a private key you own. Use `chown user:group FILE` only after confirming the owner the service expects.

## Processes, logs and capacity

```bash
ps aux | grep '[d]emo-api'
sudo ss -lntp 'sport = :3003'
ss -tulpn
lsof -i :3003
tail -n 100 -f /srv/demo/app.log
```
On a systemd host, check the unit's status and logs before a restart. `systemctl restart` affects the running service. `systemctl enable` changes startup at boot.

```bash
systemctl status demo-api.service
journalctl -u demo-api.service -f
journalctl -xe
sudo dmesg -T | tail
df -h
du -h --max-depth=1 /srv/demo | sort -h
free -h
top
```
Use `htop` if installed. Check DNS and routing from the failing environment. Use `ping HOST` and `traceroute HOST` as additional clues when ICMP and trace probes are allowed.

```bash
nslookup demo-api.demo-qa.svc.cluster.local
dig +short demo-api.demo-qa.svc.cluster.local
curl -v --max-time 10 http://demo-api.demo-qa.svc.cluster.local:3003/healthz
ip a
ip route
```
## PostgreSQL over an authorized bastion

Replace `DB_HOST`, `BASTION_HOST`, and the example accounts. Run the tunnel in one terminal and connect from a second one. The bastion needs access to the database port.

```bash
ssh -i ~/.ssh/example_db_key -N -o ExitOnForwardFailure=yes -L 127.0.0.1:5435:DB_HOST:5432 example-user@BASTION_HOST
```

```bash
ss -ltnp | grep 5435
psql -h 127.0.0.1 -p 5435 -U example_user -d example_db
```
If authentication fails, check which key is offered. With authorization, review the bastion's `sshd` or `ssh` journal unit or the system authentication log.

```bash
ssh -vvv -i ~/.ssh/example_db_key example-user@BASTION_HOST
ssh-keygen -lf ~/.ssh/example_db_key.pub
```
Check for active queries and wait events before attributing latency to Kubernetes.

```sql
SELECT pid, now() - query_start AS runtime, state, wait_event_type, wait_event
FROM pg_stat_activity
WHERE state = 'active' AND pid <> pg_backend_pid()
ORDER BY runtime DESC;
```
`EXPLAIN` shows an estimated plan. `EXPLAIN (ANALYZE, BUFFERS)` executes the query. Use it deliberately on a representative read query in an appropriate environment.
