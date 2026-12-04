---
objectives: ["Read a key, a value, and a list item in YAML.","See how an indent changes what belongs to what, then read a field from a real Pod file."]
story: ["The counter writes one order with two toppings. If the toppings sit under the wrong order, the cook makes the wrong pizza.","YAML uses spaces to make the groups on a page clear."]
diagrams: [{"title":"Read an order from left to right","description":"Names, values, and lists describe the order.","steps":[{"icon":"api","label":"Key","caption":"The name before the colon says what the setting means."},{"icon":"image","label":"Value","caption":"The text after the colon gives the setting."},{"icon":"container","label":"List item","caption":"A dash marks one item in a list."}]},{"title":"Follow the spaces into the manifest","description":"Each deeper indent belongs to the group above it.","steps":[{"icon":"pod","label":"spec","caption":"The spec says what the Pod should run."},{"icon":"api","label":"containers","caption":"This field holds the list of containers."},{"icon":"container","label":"First item","caption":"The first dash begins one container, with a name and image."}]}]
mapping: ["yaml","manifest","pod","container"]
lab_file: "assets/examples/kubernetes-course/foundations/pizza-foundations.yaml"
lab: |
  ### Read a real Pod file
  
  Download `pizza-foundations.yaml` and open it in a plain text editor. A **Pod** is a group of one or more containers that Kubernetes puts on one machine.
  
  ```yaml
  apiVersion: v1
  kind: Pod
  metadata:
    name: pizza-foundations
  spec:
    containers:
      - name: pizza-web
        image: nginx:1.28-alpine
        ports:
          - containerPort: 80
  ```
  
  `kind` names the object. `metadata` gives it a name. `spec` asks for one container. The image sets the app package and the port describes where it listens.
  
  ### Ask a YAML reader for a value
  
  Use Docker from the last lesson. Run in the folder holding the download. This command runs **yq**, a tool that reads YAML.
  
  ```bash
  docker run --rm --mount "type=bind,source=$PWD,target=/workdir,readonly" mikefarah/yq:4.45.4 ".spec.containers[0].name" /workdir/pizza-foundations.yaml
  ```
  
  `--mount` lets the reader see your current folder under `/workdir`. `readonly` prevents changes from inside the container. `[0]` picks the first entry.
  
  ```text
  pizza-web
  ```
  
  Now change the text `name: pizza-web` to `name: demo-web` and run the same command. It should print `demo-web`.
  
  Try an unfinished quote, such as `name: "demo-web`. Read the error and undo that edit. A file can also parse successfully while using fields Kubernetes rejects.
  
  ### Clean up
  
  Restore `name: pizza-web` or download a fresh copy. `--rm` removes the reader container after each command. Keep the YAML for the local cluster lesson.
mistakes: [{"title":"The YAML reader reports a line error.","notice":"Use spaces for indentation and check for missing quotes or a dash at the wrong level."},{"title":"The reader returns null.","notice":"Check the field names and indentation. Read .spec before reading its child containers."},{"title":"The file cannot be opened.","notice":"Check that the download is in your current folder and still ends in .yaml."}]
mnemonic: "Name, colon, value. Dash for each item."
rule: "Indent children under their parent and line up siblings at the same depth."
recap: ["A key names a setting and a value gives it meaning.","A dash starts a list item.","A Kubernetes manifest uses a specific object type and structure."]
reference: {"url":"learning-paths/kubernetes-beginners/read-the-yaml/index.html","title":"Read your first Kubernetes YAML"}
docs: "https://kubernetes.io/docs/concepts/overview/working-with-objects/kubernetes-objects/"
---

## Why keep instructions in a file?

An order written down can be read again. **YAML** is a text format that lets you write settings in groups. A file that tells Kubernetes what you want is called a **manifest**.

```yaml
order: margherita
toppings:
  - tomato
  - basil
```

A **key** names a setting. A **value** gives the setting its contents. The value for `order` is `margherita`. The value for `toppings` is a **list**, a group of items.

<!-- second-diagram -->

**Indentation** means spaces at the start of a line. Indent both toppings by two spaces to put them under the same key. Use spaces instead of tab characters.

### What breaks when indenting goes wrong?

A topping may land outside its order. The YAML reader might reject the page, or Kubernetes might read a valid page with an unexpected structure.
