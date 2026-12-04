---
objectives: ["Tell a program, a running process, a client, and a server apart.","Send a browser request to a tiny server on your own computer."]
story: ["A customer asks the pizza counter for a menu. A worker hears the request, finds the menu, and hands it back.","If nobody works that counter, the menu can still be inside. The customer needs someone to answer."]
diagrams: [{"title":"Order in, menu out","description":"Trace the conversation between the browser and the server.","steps":[{"icon":"network","label":"Browser","caption":"A customer asks for the menu."},{"icon":"api","label":"Request","caption":"The browser asks for one file by name."},{"icon":"container","label":"Server","caption":"The server finds the file and sends it back."}]},{"title":"Stored instructions or running worker?","description":"The recipe can sit still. A worker must follow it.","steps":[{"icon":"image","label":"Program","caption":"Instructions are stored as files."},{"icon":"container","label":"Process","caption":"A running copy of the instructions does the work."},{"icon":"network","label":"Port","caption":"A numbered network door gives the browser somewhere to connect."}]}]
mapping: ["program","process","client","server","port"]
lab_file: "assets/examples/kubernetes-course/foundations/pizza-menu.html"
lab: |
  ### Open a local test counter
  
  Install [Python 3](https://www.python.org/downloads/) if you do not have it. Download the menu above and put it by itself in a new folder named `pizza-web`.
  
  Open that folder in a terminal. A **terminal** is a window where you type instructions. On Windows, you can open PowerShell from the folder. The next lesson explains those commands.
  
  ```bash
  python --version
  python -m http.server 8080 --bind 127.0.0.1
  ```
  
  The first line checks Python. The next line runs its small web server. On a Mac or Linux, try `python3` if `python` is missing. On Windows, try `py -3` instead.
  
  `8080` is the port. The address `127.0.0.1` means this computer. Binding to it keeps the lab on your own machine.
  
  ```text
  Serving HTTP on 127.0.0.1 port 8080 (http://127.0.0.1:8080/) ...
  ```
  
  Keep the terminal open. Visit [http://127.0.0.1:8080/pizza-menu.html](http://127.0.0.1:8080/pizza-menu.html).
  
  ```text
  Pizza is ready!
  ```
  
  Your browser should show that heading. The terminal should log a GET request for `/pizza-menu.html` with a `200` status. GET means “give me this.” The number `200` means the request worked.
  
  ### Clean up
  
  Press Ctrl+C in the server terminal. Refresh the browser to see that the server has stopped. Keep the menu for the Docker lesson.
mistakes: [{"title":"The port is already busy.","notice":"Start the command with port 8081 instead, then open the matching URL."},{"title":"The browser shows 404.","notice":"Check the exact filename and the folder where you started the server. The server answered but did not find the file."}]
mnemonic: "Ask, find, reply."
rule: "A client asks. A running server answers."
recap: ["A program is instructions stored as files.","A process is a running copy of a program.","A client sends a request to a server, which sends a reply."]
reference: {"url":"learning-paths/kubernetes-beginners/meet-the-cluster/index.html","title":"How Kubernetes fits together"}
docs: "https://docs.python.org/3/library/http.server.html"
---

## Why does an app need a running program?

A **program** is a set of instructions a computer can follow. A **process** is one running copy of those instructions.

A **server** is a running program that waits for requests and replies. The program that asks is a **client**. Your browser can be a client, even when the server is on the same computer.

<!-- second-diagram -->

A **port** is a numbered door for network traffic. It helps a request reach the right running program. The web’s request and response rules are called **HTTP**.

### What breaks if the worker stops?

The menu file stays in the folder, but the browser cannot reach a server at that port. Starting the server again reopens the counter.
