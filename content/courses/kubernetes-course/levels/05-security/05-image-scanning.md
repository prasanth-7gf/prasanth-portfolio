---
objectives: ["Read a vulnerability scan report.", "Explain how to connect a scan to a release decision."]
story: ["Before opening a cooking kit, the manager checks for recalled ingredients. The kit may look fine from outside.", "Without the check, a known faulty ingredient can reach every station."]
diagrams: [{"title": "Check the kit before delivery", "description": "A scanner reports known weaknesses in the packaged files.", "steps": [{"icon": "image", "label": "Exact kit", "caption": "The image contains application files and dependencies."}, {"icon": "api", "label": "Recall list", "caption": "The scanner compares known package versions against a database."}, {"icon": "image", "label": "Scan report", "caption": "The report shows findings and available fixes."}]}, {"title": "Use the report at release time", "description": "Keep the exact tested kit and the decision together.", "steps": [{"icon": "image", "label": "Image digest", "caption": "This fingerprint identifies exact content."}, {"icon": "api", "label": "Release check", "caption": "Set a policy for findings and document any exceptions."}, {"icon": "pod", "label": "Deploy the checked kit", "caption": "Use the digest when picking the image for rollout."}]}]
mapping: ["image", "image-scanner", "vulnerability", "digest"]
mistakes: [{"title": "The build scanned a tag and later pulled newer contents.", "notice": "Record and use the digest that was actually checked."}, {"title": "The report has zero findings, so all safety checks stop.", "notice": "A scanner can miss unknown or unsupported issues. Keep other release checks."}]
mnemonic: "Scan, decide, pin."
rule: "Check the exact image and document the release decision against its digest."
recap: ["A scan matches known issues against visible packages.", "Release policy decides what to do with findings.", "A digest identifies the checked content."]
reference: {"url": "learning-paths/kubernetes-roadmap/security/index.html", "title": "Kubernetes security"}
docs: "https://trivy.dev/latest/docs/references/configuration/cli/trivy_image/"
lab: |
  Install [Trivy](https://trivy.dev/latest/getting-started/installation/). Scan the public practice image. This downloads scan data and reads the image from its registry.

  ```bash
  trivy image --image-src remote --scanners vuln --format json --output pizza-scan.json docker.io/library/busybox:1.37.0
  trivy image --image-src remote --scanners vuln --severity HIGH,CRITICAL --exit-code 1 docker.io/library/busybox:1.37.0
  ```

  The first command writes a report you can open in an editor. It includes fields such as `ArtifactName` and `Results` when results are available.

  ```text
  ArtifactName: docker.io/library/busybox:1.37.0
  Results: package scan results (if present)
  ```

  The second command uses a nonzero exit when its filters match findings. Read the report and scanner errors before deciding why the check failed. Finding counts vary by platform and date.

  ### Clean up

  Delete `pizza-scan.json` from your working folder. The scan created no Pods.
---

## Look for known problems

A packaged kit for a container is an **image**. A tool that checks its contents for known problems is an **image scanner**. A weakness that might cause harm is a **vulnerability**.

A scan depends on what the scanner can see and what its database knows. An empty report can change tomorrow.

<!-- second-diagram -->

## Tie the decision to exact content

A tag can be moved to a different build. A fingerprint for exact content is an image **digest**. Record the digest and scanning time with your release.

Decide how to handle a finding without a fix. Some systems block releases for high-severity findings, then track time-limited exceptions.
