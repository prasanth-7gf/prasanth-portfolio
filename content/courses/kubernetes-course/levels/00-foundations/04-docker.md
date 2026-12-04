---
objectives: ["Build a small web server image from a Dockerfile.","Publish a local port, verify the menu, and remove the lab container."]
story: ["The kitchen has a standard counter kit. You want the same kit with your own menu inside.","Write down which kit to start from and which menu to pack. Next time, a cook can build it the same way."]
diagrams: [{"title":"Build a kit with your menu","description":"A build puts your files into a new image.","steps":[{"icon":"image","label":"Base image","caption":"Start from a kit with a web server inside."},{"icon":"api","label":"Dockerfile","caption":"Tell Docker to copy your menu into that web server’s folder."},{"icon":"image","label":"Your image","caption":"The built kit now carries your menu."}]},{"title":"Open one test counter","description":"Run your image and join a port on your computer to the app’s port.","steps":[{"icon":"network","label":"Browser :8081","caption":"Ask at the port on your own computer."},{"icon":"api","label":"Published port","caption":"Docker forwards from the host port to port 80 of the container."},{"icon":"container","label":"NGINX :80","caption":"The running server replies with the menu in the image."}]}]
mapping: ["dockerfile","image","container","port","server"]
lab_files: ["assets/examples/kubernetes-course/foundations/Dockerfile","assets/examples/kubernetes-course/foundations/pizza-menu.html"]
lab: |
  ### Build your image
  
  Save the two downloads in one new folder. Keep the filename `Dockerfile` with no extension. Open a terminal there with Docker running.
  
  ```bash
  docker build -t pizza-menu:lesson .
  docker image ls pizza-menu
  ```
  
  `build` reads the Dockerfile. `-t` sets a name and tag. The final dot gives Docker the current folder as its **build context**, the files it may use.
  
  Typical listing, shortened:
  
  ```text
  REPOSITORY   TAG
  pizza-menu   lesson
  ```
  
  ### Run the kit and open the menu
  
  ```bash
  docker run -d --name pizza-menu -p 127.0.0.1:8081:80 pizza-menu:lesson
  docker ps --filter name=pizza-menu
  ```
  
  `run` creates and starts the container. `-d` leaves it running in the background. `-p` publishes port 8081 on your computer and sends it to port 80 inside.
  
  Open [http://127.0.0.1:8081](http://127.0.0.1:8081). Expected:
  
  ```text
  Pizza is ready!
  Margherita · tomato, mozzarella, and basil
  ```
  
  ```bash
  docker logs --tail 5 pizza-menu
  ```
  
  After the browser loads the page, the log should include a line for `GET /` with status `200`. A missing icon can produce a separate 404.
  
  ### Clean up
  
  ```bash
  docker stop pizza-menu
  docker rm pizza-menu
  ```
  
  Each line should print `pizza-menu`. The image stays available. Remove it later with `docker image rm pizza-menu:lesson` if you want the disk space.
mistakes: [{"title":"Docker cannot find the menu.","notice":"Run docker build from the folder that holds both downloads and keep the filename pizza-menu.html."},{"title":"The original welcome page still appears.","notice":"Check you built the custom image and ran pizza-menu:lesson. The original NGINX image has its own default page."},{"title":"The port is already busy.","notice":"Use 127.0.0.1:8082:80 and open port 8082. Keep the right-hand port at 80."}]
mnemonic: "Build the kit. Run the kit. Visit its counter."
rule: "Build creates an image. Run starts a container from that image."
recap: ["A Dockerfile gives Docker the build instructions.","Your image contains both the web server and your menu.","In a port mapping, the host port comes before the container port."]
reference: {"url":"learning-paths/kubernetes-beginners/deploy-nginx/index.html","title":"Run NGINX on Kubernetes"}
docs: "https://docs.docker.com/reference/dockerfile/"
---

## Why write down how to pack the kit?

A **Dockerfile** is a text recipe for building an image. It helps another computer build the same app from the same steps.

```dockerfile
FROM nginx:1.28-alpine
COPY pizza-menu.html /usr/share/nginx/html/index.html
```

`FROM` chooses the starting kit. `COPY` adds your own menu to the place the web server looks.

The file called `index.html` is the default page at the counter. **NGINX** is the web server in this kit.

<!-- second-diagram -->

The **host** is the computer or environment running Docker. Publishing a port connects a host port to a container port.

### What breaks without a connection?

The web server can run inside the container while your browser has no route to it. Publishing the local port gives your browser a route.
