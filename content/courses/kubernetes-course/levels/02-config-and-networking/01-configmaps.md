---
objectives: ["Explain why ordinary settings live outside the image.","Change a ConfigMap and see when a new value reaches the app."]
story: ["The pizza shop changes its special on Tuesdays. Repacking every cooking kit for one new topping would waste time.","The manager keeps a recipe card separate. Each cook can read the recipe they need."]
diagrams: [{"title":"One app, separate settings","description":"The same container image can start with different settings.","steps":[{"icon":"image","label":"App image","caption":"The packed program stays the same."},{"icon":"api","label":"ConfigMap","caption":"The recipe card stores an ordinary setting by key."},{"icon":"container","label":"App starts","caption":"The Pod supplies the selected setting to the app."}]},{"title":"Watch when the new setting arrives","description":"A value copied into an environment variable stays in that running container.","steps":[{"icon":"api","label":"Edit the card","caption":"Change menu from Margherita to Marinara."},{"icon":"container","label":"Old container","caption":"The running reader still sees Margherita."},{"icon":"container","label":"New container","caption":"A fresh reader starts with Marinara."}]}]
mapping: ["image","configmap","environment-variable","pod"]
lab_file: "assets/examples/kubernetes-course/networking/pizza-config.yaml"
lab: |
  ### Read a named setting
  
  Use the local `pizza-lab` context from Foundations. Download the file and open a terminal in that folder.
  
  ```yaml
  apiVersion: v1
  kind: ConfigMap
  metadata:
    name: pizza-settings
  data:
    menu: Margherita
  ---
  apiVersion: v1
  kind: Pod
  metadata:
    name: pizza-config-reader
  spec:
    automountServiceAccountToken: false
    containers:
      - name: reader
        image: busybox:1.37.0
        command: ["sleep", "3600"]
        env:
          - name: MENU_NAME
            valueFrom:
              configMapKeyRef:
                name: pizza-settings
                key: menu
  ```
  
  The ConfigMap stores `menu`. The Pod copies it into a setting named `MENU_NAME` when the container starts.
  
  ```bash
  kubectl --context=pizza-lab -n default apply -f pizza-config.yaml
  kubectl --context=pizza-lab -n default wait --for=condition=Ready pod/pizza-config-reader --timeout=180s
  kubectl --context=pizza-lab -n default exec pizza-config-reader -- printenv MENU_NAME
  ```
  
  `exec` runs a command in the Pod. `printenv` asks for one environment value.
  
  ```text
  Margherita
  ```
  
  ### Change the card
  
  ```bash
  kubectl --context=pizza-lab -n default create configmap pizza-settings --from-literal=menu=Marinara --dry-run=client -o yaml | kubectl --context=pizza-lab -n default apply -f -
  kubectl --context=pizza-lab -n default exec pizza-config-reader -- printenv MENU_NAME
  ```
  
  The first command makes a YAML description and sends it into `apply`. The running container still prints `Margherita`.
  
  Replace only the practice Pod. First delete it.
  
  ```bash
  kubectl --context=pizza-lab -n default delete pod pizza-config-reader
  ```
  
  Open `pizza-config.yaml` in an editor. Change `menu: Margherita` to `menu: Marinara`, then save it. Apply the updated file:
  
  ```bash
  kubectl --context=pizza-lab -n default apply -f pizza-config.yaml
  kubectl --context=pizza-lab -n default wait --for=condition=Ready pod/pizza-config-reader --timeout=180s
  kubectl --context=pizza-lab -n default exec pizza-config-reader -- printenv MENU_NAME
  ```
  
  Expected: `Marinara`. A small edit to the card can be picked up without building a new image.
  
  ### Clean up
  
  ```bash
  kubectl --context=pizza-lab -n default delete -f pizza-config.yaml
  ```
  
  Keep the changed file as notes or download the original again.
mistakes: [{"title":"The reader keeps the old setting.","notice":"Environment variables are copied at container start. Re-create the lab Pod with the updated file."},{"title":"A required key cannot be found.","notice":"Check the ConfigMap name, namespace, and key. Use kubectl describe pod to see startup events."}]
mnemonic: "Change the card, keep the kit."
rule: "Keep ordinary app settings in a ConfigMap and choose how the app reads them."
recap: ["A ConfigMap holds ordinary key-value settings.","A container reads environment variables at startup.","A mounted file has different update behavior. The app still has to read the new file."]
reference: {"url":"learning-paths/kubernetes-roadmap/workloads/index.html","title":"Workloads and app configuration"}
docs: "https://kubernetes.io/docs/concepts/configuration/configmap/"
---

## Why separate the card from the kit?

A **ConfigMap** is a Kubernetes object for ordinary settings, such as a menu name. Each setting has a name called a **key** and a value.

A Pod can pass a value into the app at startup. An **environment variable** is a named setting that a running program can read. The app can also read settings as files.

<!-- second-diagram -->

Mounted ConfigMap files can change after a short delay. Your app must read the changed file for it to take effect. A file mounted using a `subPath` has different update behavior and does not receive those changes.

### What breaks if settings live in the image?

Every menu change needs a new image. Separate the recipe card so each location can use the same image with its own settings.
