---
objectives: ["Avoid double-counting when a sensor message repeats.", "Explain how a bounded queue helps a slow receiver."]
story: ["The delivery desk loses its connection after handing in one note. It tries again because it never saw the receipt.", "If the manager counts both notes as new orders, the branch prepares the same pizza twice."]
diagrams: [{"title": "A replay can deliver the same ticket twice", "description": "The sender cannot always tell what the receiver saw.", "steps": [{"icon": "network", "label": "First send", "caption": "The receiver records the event."}, {"icon": "network", "label": "Lost confirmation", "caption": "The sender does not know it arrived."}, {"icon": "image", "label": "Retry one ID", "caption": "The same ID lets the receiver detect a repeat."}]}, {"title": "Handle load without filling the kitchen", "description": "Decide what to do when work arrives too fast.", "steps": [{"icon": "image", "label": "Bounded buffer", "caption": "The waiting rail only holds so many events."}, {"icon": "api", "label": "Slow the sender", "caption": "Backpressure limits how quickly events enter."}, {"icon": "container", "label": "Process and confirm", "caption": "Store each ID uniquely and confirm after commit."}]}]
mapping: ["buffer", "telemetry", "idempotency", "backpressure"]
mistakes: [{"title": "Generate a new ID for every resend.", "notice": "Carry the first event ID through retries."}, {"title": "A full queue has nowhere to go.", "notice": "Use a documented limit and slow, reject, or prioritise new work before storage fills."}]
mnemonic: "Same ticket, same stamp."
rule: "Give retries the same event ID and commit the outcome before acknowledging it."
recap: ["A repeated event can arrive twice.", "Store one outcome per event ID.", "A bounded buffer and backpressure protect a slow reader."]
reference: {"url": "learning-paths/kubernetes-roadmap/edge-and-ai/index.html", "title": "Edge and AI"}
docs: "https://www.sqlite.org/lang_upsert.html"
lab_files: ["assets/examples/kubernetes-course/specialisation/pizza-replay.py"]
lab: |
  Use the Python command on your system. The script needs only its standard library and runs in a clean folder. It simulates receiving three messages and replays them.

  ```bash
  python3 pizza-replay.py
  python3 pizza-replay.py
  ```

  Expected evidence

  ```text
  oven-1: stored
  oven-2: stored
  oven-1: already stored
  Unique readings: 2
  ...
  Unique readings: 2
  ```

  On the first run, SQLite stores two distinct IDs. A repeat uses the same key and changes no record. On the second run, the disk file already holds both IDs. A real consumer should acknowledge only after the transaction commits.

  ### Clean up

  No cluster objects were created.

  Delete `pizza-replay.db` and the exercise script when finished. No cluster resources were created.
---

## A repeat should be safe

The ability to do the same operation again without repeating its intended effect is **idempotency**. The practice reader uses the event ID as a unique key.

The stored ID and recorded data change in one database action. A separate write for each can leave gaps if the program stops between them.

<!-- second-diagram -->

## Decide what to do when the reader falls behind

A temporary waiting area is a **buffer**. A signal that slows senders is **backpressure**. Set limits, observe queue age, and decide which records can be dropped if the limit is reached.

Measure oldest waiting event and processing delays. Important safety alerts should have a separate delivery plan from bulk telemetry.
