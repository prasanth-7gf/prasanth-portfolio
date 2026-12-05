---
objectives: ["Send a simulated EV sensor reading through an MQTT broker.", "Choose the main fields of a telemetry record."]
story: ["An oven sensor sends readings to a notice desk. The kitchen display watches that desk for new readings.", "If the sensor must call every display itself, every new display forces the sensor to change."]
diagrams: [{"title": "Publish once and subscribe where needed", "description": "A broker keeps senders separate from readers.", "steps": [{"icon": "container", "label": "Simulated device", "caption": "Publishes an identified reading."}, {"icon": "network", "label": "Broker and topic", "caption": "The broker routes the message by its topic name."}, {"icon": "container", "label": "Subscriber", "caption": "A waiting process receives the matching message."}]}, {"title": "Read the important pieces", "description": "A record can be understood when it arrives late or twice.", "steps": [{"icon": "image", "label": "Device ID", "caption": "Names the simulated device that produced the data."}, {"icon": "image", "label": "Event ID and time", "caption": "Connect retries to the same event and preserve when it happened."}, {"icon": "image", "label": "Reading with unit", "caption": "Use a known schema so 12.4 consistently means volts."}]}]
mapping: ["iot", "telemetry", "mqtt", "broker", "topic"]
mistakes: [{"title": "The publisher and subscriber use different topic names.", "notice": "Make the topic match exactly and wait for the subscriber before publishing."}, {"title": "A reading of 12.4 has no units.", "notice": "Include the unit in the field name or schema, and record the observation time."}]
mnemonic: "Device, topic, reader."
rule: "Give each reading an ID, time and unit, then publish to a known topic."
recap: ["Telemetry carries measurements.", "An MQTT broker routes by topic.", "Recipients need context to interpret or deduplicate a reading."]
reference: {"url": "learning-paths/kubernetes-roadmap/edge-and-ai/index.html", "title": "Edge and AI"}
docs: "https://mosquitto.org/man/mosquitto_pub-1.html"
lab_files: ["assets/examples/kubernetes-course/specialisation/pizza-mqtt.yaml", "assets/examples/kubernetes-course/specialisation/pizza-reading.json"]
lab: |
  Download the two files. Install neither a public listener nor a real device. Run the sample in Minikube.

  ```bash
  kubectl --context=pizza-lab apply -f pizza-mqtt.yaml
  kubectl --context=pizza-lab -n pizza-mqtt rollout status deploy/broker --timeout=180s
  kubectl --context=pizza-lab -n pizza-mqtt create configmap sample --from-file=pizza-reading.json
  kubectl --context=pizza-lab -n pizza-mqtt exec deploy/broker -- mosquitto_sub -h broker -t pizza/sim/battery -C 1 -W 120
  ```

  Wait for the subscriber to start. From a second terminal, publish one sample. This pipeline works in Bash and PowerShell.

  ```bash
  kubectl --context=pizza-lab -n pizza-mqtt get cm sample -o jsonpath="{.data.pizza-reading\.json}" | kubectl --context=pizza-lab -n pizza-mqtt exec -i deploy/broker -- mosquitto_pub -h broker -t pizza/sim/battery -s
  ```

  ```text
  {"event_id":"sim-battery-1","device_id":"ev-sim-7","voltage_v":12.4,"observed_at":"2026-01-01T00:00:00Z"}
  ```

  Apply starts the broker and its internal address. Sub waits for one matching message. The pipe reads the sample and sends it to mosquitto_pub. If the subscriber times out, start it again before republishing. This default QoS 0 sample can be lost if no subscriber is waiting.

  ### Clean up

  ```bash
  kubectl --context=pizza-lab delete namespace pizza-mqtt
  ```
---

## Send readings without coupling every device and display

Measurements sent by a device are **telemetry**. A network of such devices is part of the **Internet of Things (IoT)**. EVs and robots can send readings about power, temperature or faults.

A protocol that lets devices publish messages and other programs subscribe is **MQTT**. An exchange that handles the messages is a **broker**. A named channel is a **topic**.

<!-- second-diagram -->

## Design the message before using its values

Include an event ID, device ID, reading time and units. Keep device time distinct from the time the processor receives the record.

The lab uses anonymous access only inside a dedicated local cluster example. Real deployments should protect credentials and separate device read and write permissions.
