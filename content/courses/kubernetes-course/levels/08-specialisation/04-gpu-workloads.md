---
objectives: ["Find out whether nodes advertise a GPU resource.", "Explain why a GPU Pod waits on a CPU-only cluster."]
story: ["Dozens of orders need chopping at once. One station has a machine that can chop many ingredients in parallel.", "If the manager sends a recipe there without checking the equipment list, the work just waits."]
diagrams: [{"title": "A node must advertise its equipment", "description": "The scheduler needs an account of the available devices.", "steps": [{"icon": "node", "label": "GPU and driver", "caption": "The node has usable hardware and a compatible driver."}, {"icon": "api", "label": "Device plugin", "caption": "The plugin advertises an extended resource."}, {"icon": "pod", "label": "GPU request", "caption": "A Pod asks for a whole unit of that resource."}]}, {"title": "Choose the path based on capacity", "description": "A device request does not install a device.", "steps": [{"icon": "api", "label": "Inspect nodes", "caption": "Look for the named resource in allocatable capacity."}, {"icon": "node", "label": "No suitable slot", "caption": "The Pod stays Pending if capacity is missing."}, {"icon": "container", "label": "Verify the GPU", "caption": "On a configured node, a compatible test command lists the device."}]}]
mapping: ["gpu", "device-plugin", "scheduler", "resource-limit", "pending"]
mistakes: [{"title": "Installing the Pod manifest should make a GPU appear.", "notice": "Inspect the hardware, driver and device plugin first."}, {"title": "A GPU-named node label proves there is a free GPU.", "notice": "Check the advertised capacity and current allocations too."}]
mnemonic: "Have gear, report gear, ask for gear."
rule: "A GPU Pod needs a matching advertised device with available capacity."
recap: ["Drivers make the hardware usable.", "A device plugin advertises the resource.", "The scheduler needs free capacity for the request."]
reference: {"url": "learning-paths/kubernetes-roadmap/edge-and-ai/index.html", "title": "Edge and AI"}
docs: "https://kubernetes.io/docs/tasks/manage-gpus/scheduling-gpus/"
lab_files: ["assets/examples/kubernetes-course/specialisation/pizza-gpu.yaml"]
lab: |
  Run these commands on your CPU-only pizza-lab profile. If it already has a GPU configured, use the dry run below instead. This exercise does not install drivers.

  ```bash
  kubectl --context=pizza-lab get nodes -o 'custom-columns=NAME:.metadata.name,GPU:.status.allocatable.nvidia\.com/gpu'
  kubectl --context=pizza-lab -n default apply -f pizza-gpu.yaml
  kubectl --context=pizza-lab -n default get pod pizza-gpu
  kubectl --context=pizza-lab -n default describe pod pizza-gpu
  ```

  Expected evidence

  ```text
  NAME        GPU
  pizza-lab   <none>
  ... FailedScheduling ... Insufficient nvidia.com/gpu
  ```

  The columns command checks allocatable GPUs. Apply asks for one. Get may show Pending. Describe explains the missing resource. Allow a moment for the scheduling event. If using a configured GPU profile, validate with `kubectl --context=pizza-lab -n default apply --dry-run=server -f pizza-gpu.yaml` instead and skip deletion.

  ### Clean up

  ```bash
  kubectl --context=pizza-lab -n default delete -f pizza-gpu.yaml --ignore-not-found
  ```
---

## Ask for the equipment rather than guessing

A **graphics processing unit**, or **GPU**, can run many calculations in parallel. Kubernetes can place a Pod on a node with a matching advertised resource.

A **device plugin** tells the node how many devices are available and helps provide an allocated device to the container. Drivers and compatible images still matter.

<!-- second-diagram -->

## Read a resource request as a placement condition

A vendor-specific name such as `nvidia.com/gpu` is an **extended resource**. A GPU limit without a request supplies the corresponding request. If both are given, they must match.

The CPU-only practice cluster can demonstrate why the Pod waits. Real GPU use needs configured hardware, a compatible driver and a workload that uses it.
