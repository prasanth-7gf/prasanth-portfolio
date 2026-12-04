---
title: Apply Kubernetes to EV, robotics and AI
summary: Design edge telemetry, message processing and cloud inference while planning for loss of connectivity.
order: 9
visual:
  scene: page
  label: Edge system stages
  items: ["Local device signals","Durable message delivery","Cloud processing","Inference and monitoring"]
  caption: An offline edge site needs a bounded buffer and a way to replay messages when its connection returns.
diagram: {"type":"flow","title":"Trace an EV telemetry event","intro":"Follow a simulated observation from a device to cloud processing.","nodes":[{"label":"Device or edge site","text":"Collect an event with an ID and timestamp. Buffer it if the uplink drops.","tone":"blue","tag":"Edge"},{"label":"MQTT broker","text":"An authenticated device publishes to a broker such as EMQX.","tone":"cyan","edge":"Send or replay","tag":"MQTT"},{"label":"Cloud stream","text":"A bridge can write to Kafka. Watch consumer lag and handle duplicate IDs.","tone":"violet","edge":"Retain the event","tag":"Kafka"},{"label":"Processing and inference","text":"Consumers transform or score the event. Track errors and inference latency.","tone":"green","edge":"Process the event","tag":"App"}],"feedback":"Keep time-critical vehicle control local. Use the capstone to demonstrate reconnect, replay, and deduplication."}
---

## Follow an EV or robot telemetry event

| Need | Tools to explore | Design question |
| --- | --- | --- |
| Lightweight local Kubernetes | K3s | Can the edge host afford the CPU, RAM and storage for its services? |
| Cloud-to-edge management | KubeEdge or OpenYurt | Which workloads keep functioning during an outage, and what gets synchronized later? |
| Messaging and buffering | MQTT, EMQX, Kafka with Strimzi | How much data can you buffer? How do consumers handle duplicates or out-of-order events? |
| Event driven autoscaling | KEDA | Which metric should increase consumers, and what is the broker's lag when you hit capacity? |
| GPU scheduling and serving | NVIDIA GPU Operator, KServe | How do you provision GPU support, isolate GPU pools and observe model readiness? |
| Distributed AI jobs | Ray, KubeRay | How much compute do workers need, and what happens when a worker disappears? |
| Experiment and model lifecycle | MLflow | Can you trace a deployed model to its version, training run and evaluation? |
| Multiple clusters | GitOps fleet with Argo CD ApplicationSet or an equivalent | How do you apply changes in waves, scope credentials, and recover one region or site? |

## Capstone lab

Start with a simulated sender, local MQTT broker and one consumer. Give every message a stable event ID and include its observation timestamp. Stop the reader briefly, then reconnect. Check whether the expected data arrived, how long lag lasted and how the consumer handled duplicates. Next, describe how you would move aggregation to Kafka, trigger replica changes with KEDA, and roll out an inference service. Use the simplest local pipeline first, then choose one specialized tool to operate hands-on.

**Deliverables:** architecture and trust boundaries, a local deployment, a replay demonstration, lag and error metrics, and a short recovery runbook. Measure before widening scope to multiple clusters.

[KubeEdge](https://kubeedge.io/docs/) · [KEDA](https://keda.sh/docs/) · [KubeRay](https://docs.ray.io/en/latest/cluster/kubernetes/index.html) · [KServe](https://kserve.github.io/website/) · [MLflow](https://mlflow.org/docs/latest/)
