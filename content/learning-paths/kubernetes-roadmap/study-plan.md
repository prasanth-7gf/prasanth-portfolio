---
title: Practice the roadmap in 60 days
summary: Use a two-hour daily routine, milestones, and interview prompts to turn the lessons into practical experience.
order: 10
visual:
  scene: page
  label: Daily two-hour routine
  items: ["25 minutes reading","60 minutes lab work","25 minutes troubleshooting","10 minutes explaining"]
  caption: For every concept, write what happened and prove it with a command, configuration, or measurement.
diagram: {"type":"flow","title":"How to study one Kubernetes concept","intro":"Use this loop for each lesson during the 60-day plan.","nodes":[{"label":"Understand it","text":"Explain what it is, why it exists, and how it works.","tone":"blue","tag":"25 min"},{"label":"Configure it","text":"Use the local lab, record a command or manifest, and capture the expected result.","tone":"violet","edge":"Build evidence","tag":"60 min"},{"label":"Break and recover","text":"Create one lab failure and find the first command that narrows it down.","tone":"orange","edge":"Confirm your mental model","tag":"25 min"},{"label":"Teach it back","text":"Sketch the flow and explain what evidence confirmed the cause.","tone":"green","edge":"Finish the study loop","tag":"10 min"}]}
---

## Use the six-question method

For every topic, answer **What is it? Why does it exist? How does it work internally? How do I configure it? How can it fail? How do I troubleshoot it?** Finish by explaining the result aloud in your own words.

| Days | Focus | Evidence to keep |
| --- | --- | --- |
| 1–7 | Fundamentals and YAML | Working local app, apply flow diagram, Pod replacement |
| 8–14 | Networking | Record DNS, Service, EndpointSlice and Pod-port checks |
| 15–23 | Placement, probes and scaling | Explain an unschedulable Pod, restore readiness, show HPA metrics |
| 24–30 | Storage | Recreate a Pod and prove its file persists, then outline restore steps |
| 31–38 | Security and DevSecOps | Role can list Pods, role cannot list Secrets, sketch image policy and AWS identity |
| 39–45 | Observability and troubleshooting | Write a short incident timeline with symptoms, evidence and recovery |
| 46–52 | Delivery and production EKS | Rollback evidence, GitOps change plan and a multi-AZ design |
| 53–60 | EV, robotics and AI capstone | Telemetry replay demo, buffer/lag measurements, recovery runbook |

## Ten interview prompts

1. What happens internally after you create a Deployment?
2. How do Pods on different nodes communicate?
3. How does a Service route traffic to a ready Pod?
4. What happens when a worker node fails?
5. How would you debug intermittent API latency?
6. How would you deploy an update without customer-visible downtime?
7. What happens when a container hits a CPU or memory limit?
8. How would you secure communication between microservices?
9. How would you design EKS for one million users, and what workload data do you need first?
10. How would you reduce Kubernetes costs while preserving reliability?

**Practice:** pick one prompt, draw the flow, name the first command you would run, and then explain what result would change your diagnosis.

## Free references

- [Kubernetes tutorials](https://kubernetes.io/docs/tutorials/) and [kubectl reference](https://kubernetes.io/docs/reference/kubectl/)
- [Minikube setup](https://minikube.sigs.k8s.io/docs/start/)
- [Amazon EKS best practices](https://docs.aws.amazon.com/eks/latest/best-practices/introduction.html)
- [CNCF Landscape](https://landscape.cncf.io/) for finding the projects in the advanced modules
