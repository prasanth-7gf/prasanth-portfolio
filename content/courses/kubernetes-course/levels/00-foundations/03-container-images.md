---
objectives: ["Explain how a stored image differs from a running container.","Create, start, inspect, and remove one small container."]
story: ["Two kitchen stations need identical tools. The restaurant packs a kit so each station gets the same tools and instructions.","Opening one kit gives a cook a place to work. Opening another kit gives a different cook their own place."]
diagrams: [{"title":"One packed kit, two running copies","description":"A reusable image can start more than one container.","steps":[{"icon":"image","label":"Stored image","caption":"The packed files and startup instructions can be used again."},{"icon":"container","label":"First container","caption":"A running copy works in its own environment."},{"icon":"container","label":"Another container","caption":"A second copy starts from the same image, with its own state."}]},{"title":"From download to finished work","description":"A container can exist before it starts and after it exits.","steps":[{"icon":"image","label":"Pull image","caption":"Copy the pack from an image registry."},{"icon":"container","label":"Create container","caption":"Prepare a named copy, without starting its program."},{"icon":"container","label":"Start it","caption":"Run the program and read its output."},{"icon":"api","label":"Inspect or remove","caption":"An exited container still has a record until removed."}]}]
mapping: ["image","registry","container","process"]
lab: |
  ### Run a small tool kit
  
  Install and start [Docker](https://docs.docker.com/get-docker/). On Windows use Linux containers for these examples. Run these commands one at a time in PowerShell, Bash, or zsh.
  
  ```bash
  docker version
  docker pull busybox:1.37.0
  docker create --name pizza-kit busybox:1.37.0 echo "Order ready"
  docker start -a pizza-kit
  docker ps -a --filter name=pizza-kit
  ```
  
  `version` checks your client and the Docker service. `pull` downloads a small Linux tool kit called BusyBox. `create` gives the container a name and tells it what to run.
  
  `start -a` starts it and displays its output. `ps -a` shows running and stopped containers. `--filter` narrows the list.
  
  Example lines, with the ID and time omitted:
  
  ```text
  Order ready
  NAMES       STATUS
  pizza-kit   Exited (0)
  ```
  
  The real table has more columns. Exit code `0` means the program finished successfully.
  
  ### Clean up
  
  ```bash
  docker rm pizza-kit
  docker image ls busybox
  ```
  
  The first command removes the finished container. The second still lists its image. Example:
  
  ```text
  pizza-kit
  REPOSITORY   TAG
  busybox      1.37.0
  ```
mistakes: [{"title":"Docker cannot connect to its service.","notice":"Start Docker Desktop or your local Docker service. Check docker version again for both Client and Server sections."},{"title":"The container disappeared from docker ps.","notice":"Add -a. The echo program already finished, but the stopped container remains."}]
mnemonic: "Pack once, run many."
rule: "An image is reusable input. A container is a separate copy that can run."
recap: ["An image holds files and startup instructions.","Docker can create several separate containers from the same image.","When the main process ends, the container exits."]
reference: {"url":"learning-paths/kubernetes-beginners/meet-the-cluster/index.html","title":"Images, containers, and Pods"}
docs: "https://docs.docker.com/get-started/docker-concepts/the-basics/what-is-a-container/"
---

## Why pack the app and its tools together?

A program needs files and tools to run. Two machines may have different versions. Packing the needed files together makes it easier to start the same app elsewhere.

A **container image** is that package. A **container** is a separate copy with a space for the program to run. The **registry** is a place to store and fetch images.

<!-- second-diagram -->

**Docker** is a set of tools to build, fetch, and run images. In `busybox:1.37.0`, `busybox` names the image. `1.37.0` is a **tag**, a label for a version.

A container isolates many parts of the app’s view, such as its files. It still shares an operating system kernel with its Linux host. A kernel is the core part of an operating system.

### What breaks without a kit?

A cook finds a missing tool at the second station. A program can fail the same way if a file or tool it needs is missing.
