## 1. Set up the practice branch

Use Docker-based Minikube and kubectl. Start the pizza-lab profile from Level 0.

Save all downloads in one project folder. Move the Dockerfile and app.py into a new api subfolder. Keep the other files at the top.

```bash
minikube -p pizza-lab image build -t pizza-orders-api:1 ./api
kubectl --context=pizza-lab create namespace pizza-project
kubectl --context=pizza-lab -n pizza-project create secret generic orders-db --from-literal=password=practice-pizza-only
kubectl --context=pizza-lab -n pizza-project create configmap orders-frontend --from-file=index.html --from-file=default.conf
kubectl --context=pizza-lab -n pizza-project create configmap orders-db-schema --from-file=ledger.sql
```

Build creates the API image where Minikube can use it. The namespace groups the practice objects. The Secret contains a fake password. The ConfigMaps store the site and table definition.

## 2. Start all three tiers

Apply the manifest. Wait for the database, initialise the table, then check the API and frontend.

```bash
kubectl --context=pizza-lab apply -f pizza-project.yaml
kubectl --context=pizza-lab -n pizza-project rollout status sts/orders-db --timeout=180s
kubectl --context=pizza-lab -n pizza-project get cm orders-db-schema -o jsonpath="{.data.ledger\.sql}" | kubectl --context=pizza-lab -n pizza-project exec -i orders-db-0 -- psql -v ON_ERROR_STOP=1 -U pizza -d pizza
kubectl --context=pizza-lab -n pizza-project rollout status deploy/orders-api --timeout=180s
kubectl --context=pizza-lab -n pizza-project rollout status deploy/orders-web --timeout=180s
kubectl --context=pizza-lab -n pizza-project get pods,svc,pvc
```

```text
CREATE TABLE
... successfully rolled out
ledger-orders-db-0   Bound
```

The StatefulSet provides the database and its storage claim. The pipe loads the SQL. The Deployments run the API and web server. If the claim stays Pending, check the default StorageClass from Level 3.

## 3. Prove the full request path

Open a local port to the frontend. Leave it running and open http://127.0.0.1:8090/ in a browser.

```bash
kubectl --context=pizza-lab -n pizza-project port-forward service/orders-web 8090:80
```

Select **Place one order**, then **Check order count**. Expect one saved order on a clean run. You can also test the two requests from another terminal. Use curl.exe on Windows if needed.

```bash
curl -X POST http://127.0.0.1:8090/api/orders
curl http://127.0.0.1:8090/api/orders
```

```text
{"order_id":1}
{"orders":1}
```

Nginx forwards the browser request to the API Service. The API saves or reads a row through PostgreSQL.

## 4. Prove the ledger survives replacement

The next command interrupts only the practice database. Note the order count first. Delete its Pod, wait, then check the count again.

```bash
kubectl --context=pizza-lab -n pizza-project delete pod orders-db-0
kubectl --context=pizza-lab -n pizza-project rollout status sts/orders-db --timeout=180s
kubectl --context=pizza-lab -n pizza-project rollout status deploy/orders-api --timeout=180s
kubectl --context=pizza-lab -n pizza-project get pvc
```

If the browser reports the ledger is unavailable, wait for the database and the API readiness probes. The storage claim should stay Bound.

## 5. Clean up

Stop the port-forward with Ctrl+C. Delete this practice namespace after collecting evidence. Deleting the namespace removes the claim and can delete the practice ledger data.

```bash
kubectl --context=pizza-lab delete namespace pizza-project
```
