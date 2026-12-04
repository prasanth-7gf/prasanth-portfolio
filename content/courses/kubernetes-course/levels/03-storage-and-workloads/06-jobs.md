---
objectives: ["Choose a Job when work should finish.","Read the result and logs for a successful and a failing Job."]
story: ["At closing time, one cook counts the day's orders. After writing the report, they go home.","The manager needs proof the report was done. If the cook could not finish, the manager needs a reason."]
diagrams: [{"title":"Run until the task is done","description":"A Job creates Pods for a finite task.","steps":[{"icon":"api","label":"Job","caption":"Asks for one successful completion."},{"icon":"pod","label":"Task Pod","caption":"Runs the report command and exits."},{"icon":"api","label":"Complete condition","caption":"The controller records the successful result."}]},{"title":"A wrong result is still evidence","description":"Compare an exit code and the Job conditions.","steps":[{"icon":"container","label":"Process exits with 1","caption":"The report command reports a failure."},{"icon":"api","label":"Retry budget","caption":"backoffLimit controls how far retrying can go."},{"icon":"pod","label":"Failed Job","caption":"Inspect its Pod logs and describe output."}]}]
mapping: ["job","completion","parallelism","backoff-limit","pod"]
lab_file: "assets/examples/kubernetes-course/storage/pizza-jobs.yaml"
lab: |
  ### Compare two outcomes
  
  The download runs two Jobs. One prints a report message and exits normally. The second prints a sample error and exits with code 1.
  
  ```bash
  kubectl --context=pizza-lab -n default apply -f pizza-jobs.yaml
  kubectl --context=pizza-lab -n default wait --for=condition=Complete job/pizza-order-report --timeout=180s
  kubectl --context=pizza-lab -n default wait --for=condition=Failed job/pizza-failed-report --timeout=180s
  kubectl --context=pizza-lab -n default get jobs
  ```
  
  One wait expects success. The other confirms that the sample failure reached its terminal state.
  
  ```text
  job.batch/pizza-order-report condition met
  job.batch/pizza-failed-report condition met
  ```
  
  ### Read the explanation
  
  ```bash
  kubectl --context=pizza-lab -n default logs job/pizza-order-report
  kubectl --context=pizza-lab -n default logs job/pizza-failed-report
  kubectl --context=pizza-lab -n default describe job pizza-failed-report
  ```
  
  ```text
  Daily order report complete
  Sample failure: missing order sheet
  ```
  
  The failing Job has `backoffLimit: 0`. That keeps this lab from retrying the planned error.
  
  ### Clean up
  
  ```bash
  kubectl --context=pizza-lab -n default delete -f pizza-jobs.yaml
  ```
  
  The Job controller's Pods are normally removed along with their Job.
mistakes: [{"title":"Waiting for Ready on a short-lived process.","notice":"Wait for the Job condition Complete or inspect Failed. The Pod can finish successfully without staying ready."},{"title":"Assuming a Job only ever starts one process.","notice":"Failures and controller behavior can lead to extra attempts. Treat retryable work as a normal possibility."}]
mnemonic: "Run, report, stop."
rule: "Use a Job for work with a finish line. Check what it finished and whether it succeeded."
recap: ["A Job asks for successful task completions.","parallelism describes how many task Pods can run at once.","Read Job conditions and the task Pod logs to understand the result."]
reference: {"url":"learning-paths/kubernetes-delivery/diagnose-a-pod/index.html","title":"Read Pod logs and events"}
docs: "https://kubernetes.io/docs/concepts/workloads/controllers/job/"
---

## Run work with a finish line

A **Job** makes Pods for a task that ends. A successful process usually exits with code 0. The Job counts successful **completions**.

**Parallelism** is how many task Pods can run at once. The first lab Job needs one completion and one active Pod.

<!-- second-diagram -->

A nonzero exit code marks a failure. The controller may try again. **Backoff limit** sets a failure budget for those retries.

Plan for repeat attempts. For example, write a report to the same known name so a retry does not create extra receipts.
