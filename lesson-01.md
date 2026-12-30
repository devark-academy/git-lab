# Lesson 01: Git with a Team
Read the slides of Lesson 01 first. Time: about 80 minutes, and 40 minutes more in the real GitHub.

From 01.02 to 01.04, the folder `work/github.git` plays the role of GitHub, and there is a colleague called Eva. So you can make mistakes, and start again. In 01.07, everything is real.

## 01.01 The words of the team
Answer in `my-answers/answers.txt`, in `[01.01]`: `clone`, `push`, `pull`, `pull request`, `review`, `conflict`, `origin`.

- **a** The first time: bring the complete project to your computer
- **b** Send your commits to GitHub
- **c** Bring the new commits of your colleagues
- **d** Propose that your branch enters main
- **e** Read the changes of a colleague, and say if they can enter
- **f** Two people changed the same line
- **g** The name that Git gives to the copy in GitHub

**Check:** `python lab.py check 01.01`

## 01.02 Your branch in GitHub
```
python lab.py start 01.02
```
Your task: *"The shop of Lagos opened. Add it to the project."*

1. In the other terminal, go to the folder `work`, and clone the project:
   ```
   git clone github.git team-shop
   cd team-shop
   ```
   In real life, the address starts with `https://github.com/`. Everything else is the same
2. Create the branch: `git switch -c feature/lagos`
3. Open `config.py` in VS Code, add `'Lagos'` to the list, and save
4. Look at your change with `git diff`. Then commit it, with a good message
5. Send the branch: `git push -u origin feature/lagos`

The `-u` is only for the first time. It connects your branch with the one in GitHub. After that, `git push` is enough.

**Check:** `python lab.py check 01.02`

## 01.03 Bring the news
While you worked, Eva finished her task:
```
python lab.py event 01.03
```
Your branch started from an old main. If you wait a week, the distance grows, and the problems too. The habit: **every morning, bring the news of main to your branch.**

1. Go to main, and update it: `git switch main` and `git pull`
2. Go back to your branch, and bring main into it: `git switch feature/lagos` and `git merge --no-edit main`
3. Send it: `git push`

Look at `git log --oneline --graph`. Can you find the commit of Eva?

**Check:** `python lab.py check 01.03`

## 01.04 The conflict
**Step 1.** You have a new task. Helena, the commercial director, says: *"The discount for big orders is now 10%, and not 5%."* In your branch `feature/lagos`, open `discount.py`, change `0.95` to `0.90`, save, commit and push.

Then:
```
python lab.py event 01.04
```
Carla, from finance, asked Eva for another change **in the same line**.

**Step 2.** Bring main to your branch, as in 01.03. This time, Git stops. Read what it says, and look at `git status`.

**Step 3.** Open `discount.py`. VS Code shows the two versions with colours:

```
<<<<<<< HEAD
    your version
=======
    the version that comes from main
>>>>>>> main
```

Above, there are buttons: *Accept Current Change*, *Accept Incoming Change*, *Accept Both Changes*. **None of the three gives the correct answer here.** Git does not choose, and it is right: this is not a question of code. What does the business want? Helena decided the 10%. Carla decided the 200 euros. The two are true.

Write the correct line, and delete the three marks. Save the file. Then:
```
git add discount.py
git commit -m "Merge main: 10% of discount, above 200 euros"
git push
```
`git add` says to Git: *I solved it*.

*Do you want to go back in the middle? `git merge --abort` leaves everything as it was.*

**Check:** `python lab.py check 01.04`

**The most common error with conflicts** is to press one of the buttons quickly, only to make the message disappear. The work of a colleague disappears too, and nobody receives an error. If you are not sure, call the person.

## 01.05 Review a pull request
Rui opened a pull request, and asks you to review it:

> **Title:** Read the orders from the API
>
> **Description:** Adds the function that reads the orders of the online shop.

```diff
+ API_KEY = "k-7f3a-devark"                                        # a
+
+ def read_orders(day):
+     try:
+         r = requests.get(URL, params={"day": day}, timeout=10)   # b
+         return r.json()["data"]
+     except Exception:
+         pass                                                      # c
+
+ def f2(x):                                                        # d
+     return [o for o in x if o["status"] == "paid"]
+
- VAT = 0.23
+ VAT = 0.13                                                        # e
+
+ def total_with_vat(total):                                        # f
+     return round(total * (1 + VAT), 2)
```

In `[01.05]`, write for each letter:
- `must`: it must change before it enters main
- `suggestion`: it would be better, but it does not block
- `fine`: it is good

In **b**, think about what happens when the API answers 401.

**Check:** `python lab.py check 01.05`

## 01.06 Say it well
Somebody wrote these comments in the pull request of Rui. The content is right. The way is not:

1. *"Password in the code?? Seriously?"*
2. *"This is wrong."* (about the `except: pass`)
3. *"I would never write a function like this."* (about a function that does three things)

Rewrite the three, so that Rui learns something and wants to work with you again. Write in `my-answers/01.06.txt`, with 50 words or more.

**Check:** `python lab.py check 01.06`

## 01.07 Your first pull request, in the real GitHub
Your trainer gives you the address of a shared repository. *If there is no shared repository, create your own in github.com: public, with a README, and invite a colleague in Settings > Collaborators.*

Only invented data goes there: the repository is public.

**Work**
1. In the folder `work`, clone it: `git clone https://github.com/OWNER/REPOSITORY.git`
2. Enter the folder, and create a branch with your name: `git switch -c feature/shop-YOUR-NAME`
3. Create the file `shops/YOUR-NAME.md`, with an invented shop: the city, what it sells, and one sentence about it
4. Commit, and push. The first time, the browser opens, to log in to GitHub

**Propose**

5. On the page of the repository, press **Compare & pull request**. Write a description with 20 words or more: what changes, why, and how to check it
6. In **Reviewers**, choose a colleague. He leaves at least one comment
7. Correct something that he said: a new commit in the same branch, and `git push`. The pull request updates alone
8. Review the pull request of another colleague

**Finish**

9. When it is approved, press **Merge pull request**, and then **Delete branch**
10. On your computer: `git switch main` and `git pull`

**Check:** with the repository, and your user name in GitHub:
```
python lab.py check 01.07 OWNER/REPOSITORY YOUR_USER
```
It asks the API of GitHub what you did.

## Finish
```
python lab.py report "Your Name"
```
Send the text to your trainer, with your questions and the address of your pull request.
