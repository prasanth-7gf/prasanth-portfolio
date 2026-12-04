---
objectives: ["Find out which folder your terminal is in.","Create, read, and remove a practice file without touching other files."]
story: ["A cook walks into the storage room and asks, “Which shelf am I at?” The answer matters before they put away an ingredient.","The terminal also has a place where it looks first. Knowing that place keeps your files easy to find."]
diagrams: [{"title":"Tell the kitchen where to work","description":"A terminal command can check your location or move it.","steps":[{"icon":"node","label":"Current folder","caption":"Start on the shelf you are standing at."},{"icon":"api","label":"Command","caption":"Ask where you are or move to the practice shelf."},{"icon":"image","label":"Files here","caption":"A list shows the files at your current location."}]},{"title":"Create, read, remove","description":"Work with one small practice file and check each change.","steps":[{"icon":"container","label":"Create","caption":"Write the order text into order.txt."},{"icon":"image","label":"Read","caption":"Show the file without changing it."},{"icon":"api","label":"Remove","caption":"Remove only the practice file, then the empty folder."}]}]
mapping: ["terminal","shell","directory","path","command"]
lab: |
  ### Use the commands for your terminal
  
  On macOS or Linux, open Terminal and use the first block. On Windows, open PowerShell and use the second. Run each line separately. If pizza-terminal already exists, use a fresh practice folder name in all steps.
  
  ### macOS or Linux
  
  ```bash
  pwd
  mkdir pizza-terminal
  cd pizza-terminal
  printf 'One margherita\n' > order.txt
  ls
  cat order.txt
  ```
  
  ### Windows PowerShell
  
  ```powershell
  Get-Location
  mkdir pizza-terminal
  Set-Location pizza-terminal
  Set-Content -LiteralPath order.txt -Value 'One margherita'
  Get-ChildItem -Name
  Get-Content -LiteralPath order.txt
  ```
  
  The first line shows your location. The next two make a folder and move you into it. The fourth writes text. The last two list files and read the order.
  
  Example of the last two lines of output:
  
  ```text
  order.txt
  One margherita
  ```
  
  Run `pwd` or `Get-Location` again. Your current path should end with `pizza-terminal`.
  
  ### Clean up
  
  Remove the file, go up one folder, then remove the empty practice folder.
  
  ```bash
  rm order.txt
  cd ..
  rmdir pizza-terminal
  ```
  
  In PowerShell, use:
  
  ```powershell
  Remove-Item -LiteralPath order.txt
  Set-Location ..
  Remove-Item -LiteralPath pizza-terminal
  ```
  
  The commands usually show no output when they work. If the folder contains anything else, inspect it and keep it rather than deleting it.
mistakes: [{"title":"File not found.","notice":"Check your current location, then list files. Make sure you entered pizza-terminal before reading the file."},{"title":"A command name is unknown.","notice":"Verify whether your window runs PowerShell, Bash, or zsh. Use its matching block."}]
mnemonic: "Where, list, then act."
rule: "Check your current folder before you change or remove a file."
recap: ["A terminal is the window. A shell reads the commands you type.","A path names a place or file.","A relative path starts at your current folder."]
reference: {"url":"learning-paths/kubernetes-delivery/linux-and-database/index.html","title":"Linux checks and troubleshooting"}
docs: "https://learn.microsoft.com/en-us/powershell/module/microsoft.powershell.management/get-location"
---

## Why do commands need a location?

The **terminal** is the window you use to type instructions. A **shell** is the program that reads them. PowerShell, Bash, and zsh are shells.

A **directory** is another word for a folder. A **path** names a location. A full path starts at the top of a drive or file system. A relative path starts from where you are.

| Want to… | macOS or Linux | Windows PowerShell |
| --- | --- | --- |
| See where you are | `pwd` | `Get-Location` |
| List files | `ls` | `Get-ChildItem -Name` |
| Enter a folder | `cd pizza-terminal` | `Set-Location pizza-terminal` |
| Read a file | `cat order.txt` | `Get-Content order.txt` |

<!-- second-diagram -->

A **command** is an instruction, such as `cd pizza-terminal`. The command name is followed by the thing it works on.

### What breaks if you skip the location check?

Two shelves can each hold an order card called `order.txt`. The command reaches the card on your current shelf unless you give it a different path.
