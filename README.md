# Git Lab
**Devark Academy · Git and CI/CD**

You learn Git here as you will use it in a company: in **VS Code**, with the **terminal**. The folders, the branches and the conflicts are real.

*To read this file well, open it in VS Code and press `Ctrl + Shift + V`.*

## 1. Prepare your computer (once)
1. Install **VS Code**: code.visualstudio.com
2. Install **Git**: git-scm.com. Accept the options that it suggests
3. Install **Python**, 3.9 or newer: python.org. On Windows, turn on *Add python.exe to PATH*
4. Create an account in **github.com**, and turn on the verification in two steps

## 2. Get this lab
Open VS Code. Open the terminal with **Terminal > New Terminal**. Then clone the lab, with the address that your trainer gives you:

```
cd Documents
git clone ADDRESS_OF_THE_LAB
```

Now open the folder of the lab with **File > Open Folder**, and open a new terminal. *If your trainer sent you a zip file, extract it, and open the folder.*

## 3. Tell Git who you are (once)
```
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
git config --global init.defaultBranch main
git config --global core.editor "code --wait"
```
The last line is important. When Git needs a text from you, it opens VS Code, and not an editor that is difficult to close.

## 4. See if everything is ready
```
python lab.py setup
```
If Windows does not find `python`, try `py lab.py setup`, and use `py` always.

## 5. The way of each exercise
Open `lesson-00.md`, and follow it. There are four commands:

| Command | What it does |
|---|---|
| `python lab.py start 00.02` | Prepares the exercise |
| `python lab.py event 00.05` | Something happens in the project, for example a colleague works |
| `python lab.py check 00.02` | Corrects it, and explains what is wrong |
| `python lab.py report "Your Name"` | The text that you send to your trainer |

**Use two terminals.** In VS Code, press `+` in the terminal window. Keep one always in the folder of the lab, for `lab.py`. Use the other for Git, inside `work`.

## The terminal in five lines
VS Code on Windows normally opens **PowerShell**. Some companies use **cmd** or **Git Bash**. The `git` commands are the same in all of them. Only these are different:

| You want to | PowerShell, Git Bash | cmd |
|---|---|---|
| See where you are | `pwd` | `cd` |
| See the files | `ls` | `dir` |
| Enter a folder | `cd shop` | `cd shop` |
| Go one folder up | `cd ..` | `cd ..` |
| Open a file in VS Code | `code transform.py` | `code transform.py` |

- `Tab` completes the names. The up arrow brings the last command
- If `git log` fills the window and does not finish, press `q`
- **Read what Git writes.** It almost always says what you can do next

## Rules
- Stuck for 15 minutes? Write the question down, and continue. Send your questions once a day
- You cannot break anything. To start an exercise from zero, add `--again`: `python lab.py start 00.02 --again`
- First the terminal, and only later the buttons of VS Code. The buttons are good, but you must know what they do
