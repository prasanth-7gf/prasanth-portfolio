---
objectives: ["Read a simple CronJob schedule and its time zone.","Start one manual run and observe a separate scheduled Job."]
story: ["The kitchen needs the same order report at closing every day. A wall calendar tells the supervisor when to put a fresh report task on the board.","Each task has its own result. The calendar stays in place for the next time."]
diagrams: [{"title":"A calendar starts work","description":"The CronJob creates a Job at each eligible scheduled time.","steps":[{"icon":"api","label":"Schedule","caption":"The CronJob reads the calendar in its time zone."},{"icon":"api","label":"Job","caption":"The controller makes this run from jobTemplate."},{"icon":"pod","label":"Pod","caption":"The Job starts the short report task."}]},{"title":"Read the limits before using a real schedule","description":"Check whether a run may start, overlap, or remain in history.","steps":[{"icon":"api","label":"Starting deadline","caption":"An occurrence can be skipped if it is too late."},{"icon":"api","label":"Forbid overlap","caption":"Skip a scheduled start if this CronJob's earlier Job is still active."},{"icon":"node","label":"History limits","caption":"Keep only a small number of completed Jobs in the lab."}]}]
mapping: ["cron-job","cron-schedule","job","concurrency-policy","starting-deadline"]
lab_file: "assets/examples/kubernetes-course/storage/pizza-cronjob.yaml"
lab: |
  ### Set the calendar
  
  ```bash
  kubectl --context=pizza-lab -n default apply -f pizza-cronjob.yaml
  kubectl --context=pizza-lab -n default get cronjob pizza-minute-report
  ```
  
  `* * * * *` means every minute. The five fields are minute, hour, day of month, month, and day of week. The manifest sets the time zone to `Etc/UTC`.
  
  ### Run once without waiting for the clock
  
  ```bash
  kubectl --context=pizza-lab -n default create job pizza-report-now --from=cronjob/pizza-minute-report
  kubectl --context=pizza-lab -n default wait --for=condition=Complete job/pizza-report-now --timeout=180s
  kubectl --context=pizza-lab -n default logs job/pizza-report-now
  ```
  
  ```text
  Scheduled pizza report
  ```
  
  The manual run copies the job template. It has a separate name from scheduled Jobs and points back to the CronJob as its owner.
  
  ### Observe the calendar make a run
  
  ```bash
  kubectl --context=pizza-lab -n default get jobs -w
  ```
  
  Wait across a minute boundary. Look for a Job named `pizza-minute-report-...`, then press Ctrl+C. The automatically generated name differs from `pizza-report-now`.
  
  ### Clean up
  
  ```bash
  kubectl --context=pizza-lab -n default delete job pizza-report-now --ignore-not-found
  kubectl --context=pizza-lab -n default delete -f pizza-cronjob.yaml
  ```
  
  Deleting the CronJob normally removes Jobs it owns. The explicit manual cleanup also works if the run was already removed.
mistakes: [{"title":"Assuming a schedule guarantees exactly one run.","notice":"An occurrence can be missed and duplicate runs are possible. Make the task safe to repeat."},{"title":"Using local clock time without checking timeZone.","notice":"Write an explicit time zone for schedules that depend on clock time."},{"title":"Expecting the overlap rule to stop manual Jobs.","notice":"Forbid governs scheduled starts. Before a manual run, check whether another run is active."}]
mnemonic: "Calendar, Job, Pod."
rule: "Use a CronJob to schedule Jobs, and make each task safe to start again."
recap: ["A CronJob schedules Jobs from a template.","Its time zone and overlap policy affect scheduling.","Manual runs and scheduled runs are separate Jobs."]
reference: {"url":"learning-paths/kubernetes-delivery/diagnose-a-pod/index.html","title":"Read Pod logs and events"}
docs: "https://kubernetes.io/docs/concepts/workloads/controllers/cron-jobs/"
---

## Start a task on a schedule

A **CronJob** is the calendar. Each eligible time can create a new Job. The Job then starts a Pod for that one run.

A **cron schedule** is the five-field expression that says when to start. The lab uses every minute so you can watch it.

<!-- second-diagram -->

The **concurrency policy** says what to do if a scheduled Job still runs. `Forbid` skips that overlapping start. The **starting deadline** limits how late an occurrence may start.

A CronJob may miss an occurrence or create extra Jobs. Design the work so doing it twice does not charge twice or lose records.
