# Lesson 00: Git on Your Own
Read the slides of Lesson 00 first. Time: about 110 minutes. You can stop after 00.04.

## 00.01 The words of Git
Open `my-answers/answers.txt`, and write one of these after each letter of `[00.01]`: `repository`, `commit`, `staging area`, `branch`, `merge`, `.gitignore`.

- **a** The project folder, with all its history
- **b** A saved photo of the project, with an author, a date and a message
- **c** Here you prepare what goes in the next photo
- **d** A separate line of work, where you can try things
- **e** To join two lines of work
- **f** The list of files that Git must not see

Save the file, and run `python lab.py check 00.01`.

## 00.02 Your first commits
```
python lab.py start 00.02
```
In the other terminal, enter the project: `cd work/shop`. Then:

1. Create the repository: `git init`. Do it first, and inside `work/shop`. If not, Git speaks about another folder
2. Save `extract.py` in a first commit: `git add extract.py`, and then `git commit -m "..."`
3. Save `transform.py` in a second commit

One commit for each idea. A good message completes the sentence *"This commit will..."*. For example: *Read the sales from a CSV file*.

Write `git status` between the steps, as many times as you want. At the end, look at `git log --oneline`.

**Check:** `python lab.py check 00.02`

## 00.03 What stays out
```
python lab.py start 00.03
```
New files appeared. Look at `git status`: the files that Git does not know are under *Untracked files*.

1. In `work/shop`, create a file with the name `.gitignore`, in VS Code. Write one rule in each line. A folder ends with `/`. These must stay out: the password file, the folder with the data, and the folder that Python creates
2. Make a commit with `.gitignore` and `README.md`

Look at `git status` **before** the commit. If you can see `.env` in the list, stop.

**Check:** `python lab.py check 00.03`

## 00.04 The detective
```
python lab.py start 00.04
```
You receive an old project, in `work/old_project`. Since some days ago, the totals with VAT are too high. The code did not give any error. In Portugal, the normal VAT is 23%. Open `transform.py`, and look at the first line.

Your tools, inside `work/old_project`:
- `git log --oneline`: the list of commits
- `git blame transform.py`: who changed each line, and in which commit
- `git show HASH`: what changed in one commit. The hash is the short code at the start of the line
- `git log --oneline -S "0.32"`: only the commits where this text appeared or disappeared

Answer in `my-answers/answers.txt`, in `[00.04]`:
- **a** How many commits does the project have?
- **b** Who changed the VAT? (the name)
- **c** What was the correct value before?
- **d** What was the message of that commit?
- **e** How many files changed in that commit?

**Check:** `python lab.py check 00.04`

## 00.05 Work in a branch
Go back to `work/shop`. You want to add the returns, and you do not know if it will go well. So you do not touch `main`.

**Step 1**
1. Create the branch, and enter it: `git switch -c feature/returns`
2. In VS Code, create the file `returns.py` in `work/shop`, with this function:
   ```python
   def is_return(quantity):
       return quantity < 0
   ```
3. Save it, and commit it

**Now a colleague works in main at the same time:**
```
python lab.py event 00.05
```
Look at the folder in VS Code. Where is `returns.py`? It is not lost: it is in the other branch. When you change branch, Git changes the files in the folder.

**Step 2.** Bring the work to `main`:
1. Be sure that you are in main: `git switch main`
2. Join the branch: `git merge --no-edit feature/returns`
3. Delete the branch, because the work is now in main: `git branch -d feature/returns`
4. See the drawing: `git log --oneline --graph`. The line opens in two, and closes again

**Check:** `python lab.py check 00.05`

## 00.06 Which way back?
Choose one for each situation, in `[00.06]`: `restore`, `restore --staged`, `commit --amend`, `revert`, `reflog`.

- **a** You changed a file and it does not work any more. You did not commit. You want the last saved version
- **b** You did `git add` in the wrong file. You want to keep the changes, but not in this commit
- **c** You made a commit one minute ago, only on your computer, and the message has an error
- **d** A commit of yesterday broke the totals. The team already has it
- **e** You deleted a branch by mistake, and its commits were not in main

**Check:** `python lab.py check 00.06`

## 00.07 Repair the project
```
python lab.py start 00.07
```
In `work/repair`, there are two problems:
1. Somebody saved `transform.py` empty. This is **not** in a commit
2. The commit *"Add the discount for Lagos"* is wrong: it takes 100 euros, and not 10%. The team already has this commit

Bring back the file with `git restore`. Then find the hash of the wrong commit, and undo it with `git revert --no-edit HASH`. The history must keep the wrong commit, and also the correction.

**Check:** `python lab.py check 00.07`

## 00.08 The password
It is Tuesday. You discover that yesterday you made a commit with the password of the client's database, and sent it to GitHub. A colleague says:

> *"No problem. Delete the line, make a new commit, and nobody will see it."*

Is he right? Write what you do, step by step, in `my-answers/00.08.txt`, with 50 words or more.

**Check:** `python lab.py check 00.08`. It shows a suggested answer. Compare it with yours.

## Finish
```
python lab.py report "Your Name"
```
Send the text to your trainer, with your questions.
