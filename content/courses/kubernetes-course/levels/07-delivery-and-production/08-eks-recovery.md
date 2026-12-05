---
objectives: ["Set data-loss and restore-time targets.", "Run a local restore drill and verify data."]
story: ["A branch loses its order ledger after a flood. There is a copy, but no one has tried to reopen from it.", "The manager needs to know how many tickets might be lost and how long the counter might be closed."]
diagrams: [{"title": "Two targets for recovery", "description": "One is about data age. The other is about time to reopen.", "steps": [{"icon": "image", "label": "Last usable backup", "caption": "Shows the point you can return to."}, {"icon": "api", "label": "Outage", "caption": "Measure elapsed time and potentially lost data."}, {"icon": "network", "label": "Service returns", "caption": "Verify the restored state with a real check."}]}, {"title": "Rebuild and verify a clean copy", "description": "Restoring a backup is a practice, not just a file.", "steps": [{"icon": "image", "label": "Save data", "caption": "Choose the records or storage to recover."}, {"icon": "pod", "label": "Restore separately", "caption": "Open a clean practice area and load the saved data."}, {"icon": "api", "label": "Verify known value", "caption": "Confirm the reopened service can use the data."}]}]
mapping: ["rpo", "rto", "restore-drill", "configmap"]
mistakes: [{"title": "The backup job is green, so recovery is done.", "notice": "Check the restored value and test the application that needs it."}, {"title": "A replica of the same service counts as a historical backup.", "notice": "Replication can copy a deletion or corruption. Keep recoverable versions."}]
mnemonic: "Point is data. Time is service."
rule: "Save the data, rehearse the restore, and verify the reopened service."
recap: ["RPO sets the tolerable data-loss window.", "RTO sets the target time to reopen.", "A restore drill proves the backup can be used."]
reference: {"url": "learning-paths/kubernetes-roadmap/production-eks/index.html", "title": "Production EKS"}
docs: "https://docs.aws.amazon.com/eks/latest/best-practices/reliability.html"
lab: |
  Use two named ConfigMaps to model a source ledger and a restored copy. Start a timer when you delete the source.

  ```bash
  kubectl --context=pizza-lab -n default create configmap pizza-ledger --from-literal=orders=42
  kubectl --context=pizza-lab -n default get configmap pizza-ledger -o jsonpath="{.data.orders}"
  kubectl --context=pizza-lab -n default delete configmap pizza-ledger
  kubectl --context=pizza-lab -n default create configmap pizza-ledger-restored --from-literal=orders=42
  kubectl --context=pizza-lab -n default get configmap pizza-ledger-restored -o jsonpath="{.data.orders}"
  ```

  Expected evidence

  ```text
  42
  ... configmap "pizza-ledger" deleted
  42
  ```

  Create records a known practice value. Save the first reading as your backup evidence. Delete models loss. Create restores from the saved value under a new name. Read it back and stop the timer. Compare the time and latest restored record with your targets.

  ### Clean up

  ```bash
  kubectl --context=pizza-lab -n default delete configmap pizza-ledger-restored
  ```
---

## Know what you can lose

The age of data you can afford to lose is the **recovery point objective**, or **RPO**. For example, up to 15 minutes of changes.

The target length of an outage is the **recovery time objective**, or **RTO**. For example, restore the order service within 60 minutes.

<!-- second-diagram -->

## Test your restore before the real outage

A **restore drill** rebuilds a working copy and checks it. Keep application manifests, durable data, required identities and dependencies in your recovery plan.

A database backup needs a database-aware restore test. For EKS, plan access to cluster definitions, encryption keys and backups during a regional or account problem.
