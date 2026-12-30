"""Devark Academy - Git lab. It needs only Python and Git. You do not need to read this file.

python lab.py setup                 see if your computer is ready
python lab.py start 00.02           prepare an exercise
python lab.py event 00.05           something happens in the project
python lab.py check 00.02           correct an exercise
python lab.py report "Your name"    the text for your trainer
"""
import base64
import configparser
import json
import os
import shutil
import stat
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path

LAB = Path(__file__).resolve().parent
WORK, ANSWERS, RESULTS = LAB / "work", LAB / "my-answers", LAB / "work" / ".results.json"
SHOP, OLD, REPAIR = WORK / "shop", WORK / "old_project", WORK / "repair"
GITHUB, ME, EVA = WORK / "github.git", WORK / "team-shop", WORK / ".eva"
BRANCH = "feature/lagos"
NAMES = {
    "00.01": "The words of Git", "00.02": "Your first commits", "00.03": "What stays out", "00.04": "The detective",
    "00.05": "Work in a branch", "00.06": "Which way back", "00.07": "Repair the project", "00.08": "The password",
    "01.01": "The words of the team", "01.02": "Your branch in GitHub", "01.03": "Bring the news", "01.04": "The conflict",
    "01.05": "Review a pull request", "01.06": "Say it well", "01.07": "Your first pull request"}
KEY = json.loads(base64.b64decode("""
eyIwMC4wMSI6IHsiYSI6IFsicmVwb3NpdG9yeSIsICJUaGUgcHJvamVjdCBmb2xkZXIsIHdpdGggaXRzIGNvbXBsZXRlIGhpc3RvcnkuIE1hbn
kgcGVvcGxlIHNheSByZXBvLiJdLCAiYiI6IFsiY29tbWl0IiwgIkEgc2F2ZWQgcGhvdG8gb2YgdGhlIHByb2plY3QsIHdpdGggYW4gYXV0aG9y
LCBhIGRhdGUgYW5kIGEgbWVzc2FnZS4iXSwgImMiOiBbInN0YWdpbmcgYXJlYSIsICJUaGUgcGxhY2Ugd2hlcmUgeW91IHByZXBhcmUgdGhlIG
5leHQgY29tbWl0LiBnaXQgYWRkIHB1dHMgY2hhbmdlcyB0aGVyZS4iXSwgImQiOiBbImJyYW5jaCIsICJBIHNlcGFyYXRlIGxpbmUgb2Ygd29y
ay4gWW91IGNhbiB0cnkgdGhpbmdzLCBhbmQgbWFpbiBkb2VzIG5vdCBjaGFuZ2UuIl0sICJlIjogWyJtZXJnZSIsICJUbyBqb2luIHRoZSB3b3
JrIG9mIG9uZSBicmFuY2ggaW50byBhbm90aGVyLiJdLCAiZiI6IFsiLmdpdGlnbm9yZSIsICJUaGUgbGlzdCBvZiBmaWxlcyB0aGF0IEdpdCBt
dXN0IG5vdCBzZWUuIl19LCAiMDAuMDQiOiB7ImEiOiBbIjgiLCAiZ2l0IGxvZyAtLW9uZWxpbmUgc2hvd3Mgb25lIGxpbmUgZm9yIGVhY2ggY2
9tbWl0LiBDb3VudCB0aGVtLiJdLCAiYiI6IFsibHVpcyIsICJnaXQgYmxhbWUgdHJhbnNmb3JtLnB5IHNob3dzIHRoZSBhdXRob3Igb2YgZWFj
aCBsaW5lLiBMb29rIGF0IHRoZSBsaW5lIG9mIFZBVC4iXSwgImMiOiBbIjAuMjMiLCAiZ2l0IHNob3cgd2l0aCB0aGUgaGFzaCBvZiB0aGF0IG
NvbW1pdCBzaG93cyB0aGUgb2xkIHZhbHVlIHdpdGggYSBtaW51cywgYW5kIHRoZSBuZXcgb25lIHdpdGggYSBwbHVzLiJdLCAiZCI6IFsic21h
bGwgZml4ZXMiLCAiVGhpcyBtZXNzYWdlIHNheXMgbm90aGluZywgYW5kIGhpZGVzIHRoZSBtb3N0IGltcG9ydGFudCBjaGFuZ2Ugb2YgdGhlIH
Byb2plY3QuIl0sICJlIjogWyIyIiwgIkhlIGNoYW5nZWQgdGhlIFJFQURNRSBhbmQgdHJhbnNmb3JtLnB5IGluIHRoZSBzYW1lIGNvbW1pdC4g
VHdvIGRpZmZlcmVudCBpZGVhcyBzaG91bGQgYmUgdHdvIGNvbW1pdHMuIl19LCAiMDAuMDYiOiB7ImEiOiBbInJlc3RvcmUiLCAiZ2l0IHJlc3
RvcmUgRklMRSBicmluZ3MgYmFjayB0aGUgbGFzdCBzYXZlZCB2ZXJzaW9uLiBDYXJlZnVsOiB0aGUgY2hhbmdlcyB0aGF0IHlvdSBkaWQgbm90
IGNvbW1pdCBhcmUgbG9zdC4iXSwgImIiOiBbInJlc3RvcmUgLS1zdGFnZWQiLCAiSXQgdGFrZXMgdGhlIGZpbGUgb3V0IG9mIHRoZSBzdGFnaW
5nIGFyZWEuIFlvdXIgY2hhbmdlcyBpbiB0aGUgZmlsZSBzdGF5LiJdLCAiYyI6IFsiY29tbWl0IC0tYW1lbmQiLCAiSXQgcmVwbGFjZXMgdGhl
IGxhc3QgY29tbWl0LiBPbmx5IHdoZW4gbm9ib2R5IGVsc2UgaGFzIGl0IHlldC4iXSwgImQiOiBbInJldmVydCIsICJPdGhlciBwZW9wbGUgYW
xyZWFkeSBoYXZlIHRoaXMgY29tbWl0LiByZXZlcnQgbWFrZXMgYSBuZXcgY29tbWl0IHRoYXQgZG9lcyB0aGUgb3Bwb3NpdGUsIGFuZCB0aGUg
aGlzdG9yeSBzdGF5cy4iXSwgImUiOiBbInJlZmxvZyIsICJHaXQgcmVtZW1iZXJzIHdoZXJlIHlvdSB3ZXJlIGluIHRoZSBsYXN0IHdlZWtzLi
BGaW5kIHRoZSBoYXNoIHRoZXJlLCBhbmQgbWFrZSBhIGJyYW5jaCBmcm9tIGl0LiJdfSwgIjAwLjA4IjogIlNVR0dFU1RFRCBBTlNXRVIgKHlv
dXJzIGNhbiBiZSBkaWZmZXJlbnQgYW5kIGFsc28gYmUgZ29vZClcblxuMS4gSSB0ZWxsIG15IG1hbmFnZXIgb3IgdGhlIHBlcnNvbiByZXNwb2
5zaWJsZSBmb3IgdGhlIGRhdGFiYXNlIG5vdy4gTm90IGFmdGVyIEkgdHJ5IHRvIHNvbHZlIGl0IGFsb25lLlxuMi4gVGhlIHBhc3N3b3JkIG11
c3QgYmUgY2hhbmdlZCBpbW1lZGlhdGVseS4gRnJvbSB0aGUgbW9tZW50IHRoYXQgaXQgd2FzIGluIEdpdEh1Yiwgd2UgY29uc2lkZXIgdGhhdC
Bzb21lYm9keSBzYXcgaXQuXG4zLiBXZSBsb29rIGF0IHRoZSBhY2Nlc3MgdG8gdGhlIGRhdGFiYXNlIHNpbmNlIHllc3RlcmRheSwgdG8gc2Vl
IGlmIHNvbWVib2R5IHVzZWQgaXQuXG40LiBEZWxldGluZyB0aGUgbGluZSBpbiBhIG5ldyBjb21taXQgZG9lcyBub3Qgc29sdmUgaXQ6IHRoZS
BwYXNzd29yZCBpcyBzdGlsbCBpbiB0aGUgb2xkIGNvbW1pdCwgYW5kIGV2ZXJ5Ym9keSBjYW4gc2VlIGl0LlxuICAgQ2xlYW5pbmcgdGhlIGhp
c3RvcnkgaXMgcG9zc2libGUsIGJ1dCBpdCBpcyBkaWZmaWN1bHQsIGFuZCBjb3BpZXMgY2FuIGV4aXN0LiBJdCBpcyBhbiBleHRyYSwgYW5kIG
5vdCB0aGUgc29sdXRpb24uXG41LiBTbyB0aGF0IGl0IGRvZXMgbm90IGhhcHBlbiBhZ2FpbjogcGFzc3dvcmRzIGdvIHRvIGEgc2VjcmV0IHN0
b3JlIG9yIHRvIGEgZmlsZSBpbiAuZ2l0aWdub3JlLCBhbmQgdGhlIHJlcG9zaXRvcnlcbiAgIGdldHMgYSB0b29sIHRoYXQgbG9va3MgZm9yIH
Bhc3N3b3JkcyBiZWZvcmUgZWFjaCBwdXNoLlxuXG5DSEVDSyBZT1VSIEFOU1dFUlxuWyBdIERpZCB5b3UgdGVsbCBzb21lYm9keSBpbW1lZGlh
dGVseT9cblsgXSBJcyBjaGFuZ2luZyB0aGUgcGFzc3dvcmQgb25lIG9mIHRoZSBmaXJzdCBzdGVwcz9cblsgXSBEaWQgeW91IGV4cGxhaW4gd2
h5IGEgbmV3IGNvbW1pdCBpcyBub3QgZW5vdWdoP1xuWyBdIERpZCB5b3Ugc2F5IGhvdyB0byBhdm9pZCBpdCBuZXh0IHRpbWU/IiwgIjAxLjAx
IjogeyJhIjogWyJjbG9uZSIsICJZb3UgZG8gaXQgb25jZTogaXQgYnJpbmdzIHRoZSBjb21wbGV0ZSByZXBvc2l0b3J5IHRvIHlvdXIgY29tcH
V0ZXIuIl0sICJiIjogWyJwdXNoIiwgIllvdXIgY29tbWl0cyBnbyBmcm9tIHlvdXIgY29tcHV0ZXIgdG8gR2l0SHViLiJdLCAiYyI6IFsicHVs
bCIsICJUaGUgbmV3IGNvbW1pdHMgb2YgdGhlIG90aGVycyBjb21lIGZyb20gR2l0SHViIHRvIHlvdXIgY29tcHV0ZXIuIl0sICJkIjogWyJwdW
xsIHJlcXVlc3QiLCAiWW91IHByb3Bvc2UgeW91ciBicmFuY2gsIGFuZCBhc2sgdGhlIHRlYW0gdG8gbG9vayBhdCBpdCBiZWZvcmUgaXQgZW50
ZXJzIG1haW4uIl0sICJlIjogWyJyZXZpZXciLCAiQSBjb2xsZWFndWUgcmVhZHMgdGhlIGNoYW5nZXMsIGFza3MsIGFuZCBhcHByb3ZlcyBvci
Bub3QuIl0sICJmIjogWyJjb25mbGljdCIsICJUd28gcGVvcGxlIGNoYW5nZWQgdGhlIHNhbWUgbGluZXMsIGFuZCBHaXQgY2Fubm90IGRlY2lk
ZS4gQSBwZXJzb24gbXVzdC4iXSwgImciOiBbIm9yaWdpbiIsICJUaGUgbmFtZSB0aGF0IEdpdCBnaXZlcyB0byB0aGUgcmVwb3NpdG9yeSBpbi
BHaXRIdWIuIl19LCAiMDEuMDUiOiB7ImEiOiBbIm11c3QiLCAiQSBwYXNzd29yZCBpbiB0aGUgY29kZS4gSXQgbXVzdCBjb21lIG91dCwgYW5k
IGl0IG11c3QgYWxzbyBiZSBjaGFuZ2VkLCBiZWNhdXNlIGl0IGlzIGFscmVhZHkgaW4gR2l0SHViLiJdLCAiYiI6IFsibXVzdCIsICJXaXRob3
V0IGEgY2hlY2sgb2YgdGhlIHN0YXR1cywgYW4gZXJyb3Igb2YgdGhlIEFQSSBlbnRlcnMgaW4gdGhlIGRhdGEgYXMgaWYgaXQgd2FzIGEgbm9y
bWFsIGFuc3dlci4iXSwgImMiOiBbIm11c3QiLCAiVGhlIGVycm9yIGRpc2FwcGVhcnMsIGFuZCBub2JvZHkga25vd3MgdGhhdCB0aGUgbG9hZC
BmYWlsZWQuIFRoaXMgaXMgdGhlIG1vc3QgZGFuZ2Vyb3VzIGxpbmUuIl0sICJkIjogWyJzdWdnZXN0aW9uIiwgIkl0IHdvcmtzLiBBIGNsZWFy
ZXIgbmFtZSBoZWxwcyB0aGUgbmV4dCBwZXJzb24sIGJ1dCBpdCBpcyBub3QgYSByZWFzb24gdG8gYmxvY2sgdGhlIHdvcmsuIl0sICJlIjogWy
JtdXN0IiwgIlRoZSBub3JtYWwgVkFUIGlzIDIzJSwgYW5kIHRoZSBkZXNjcmlwdGlvbiBkb2VzIG5vdCBzcGVhayBhYm91dCBWQVQuIEFzayB3
aHkgaXQgY2hhbmdlZC4iXSwgImYiOiBbImZpbmUiLCAiQSBjbGVhciBuYW1lIGFuZCBhIHNob3J0IGZ1bmN0aW9uLiBZb3UgY2FuIGFsc28gc2
F5IHdoYXQgaXMgZ29vZC4iXX0sICIwMS4wNiI6ICJTVUdHRVNURUQgQU5TV0VSICh5b3VycyBjYW4gYmUgZGlmZmVyZW50IGFuZCBhbHNvIGJl
IGdvb2QpXG5cbjEuIFwiVGhpcyBwYXNzd29yZCBpcyBpbiBHaXRIdWIgbm93LCBzbyBJIHRoaW5rIHRoYXQgd2UgbXVzdCBjaGFuZ2UgaXQgdG
9kYXkuIENhbiB5b3UgbW92ZSBpdCB0byBhbiBlbnZpcm9ubWVudCB2YXJpYWJsZT9cbiAgIEkgY2FuIHNob3cgeW91IGhvdyB3ZSBkbyBpdCBp
biB0aGUgb3RoZXIgcHJvamVjdC5cIlxuMi4gXCJJZiB0aGUgcmVxdWVzdCBmYWlscyBoZXJlLCB0aGUgZXhjZXB0IGhpZGVzIGl0LCBhbmQgdG
hlIHJlcG9ydCBzaG93cyB6ZXJvLiBXaGF0IGRvIHlvdSB0aGluayBhYm91dCBsZXR0aW5nIHRoZSBlcnJvclxuICAgc3RvcCB0aGUgam9iP1wi
XG4zLiBcIlRoaXMgZnVuY3Rpb24gZG9lcyB0aHJlZSB0aGluZ3M6IGl0IHJlYWRzLCBjbGVhbnMgYW5kIHNhdmVzLiBJZiB3ZSBkaXZpZGUgaX
QsIGl0IGlzIGVhc2llciB0byB0ZXN0LiBJdCBpcyBhIHN1Z2dlc3Rpb246XG4gICBpdCBjYW4gYWxzbyBiZSBpbiBhbm90aGVyIHB1bGwgcmVx
dWVzdC5cIlxuXG5DSEVDSyBZT1VSIEFOU1dFUlxuWyBdIERvIHlvdSBzcGVhayBhYm91dCB0aGUgY29kZSwgYW5kIG5vdCBhYm91dCB0aGUgcG
Vyc29uP1xuWyBdIERvIHlvdSBleHBsYWluIHdoeSBpdCBpcyBhIHByb2JsZW0/XG5bIF0gRG8geW91IHByb3Bvc2UgYSBzb2x1dGlvbiwgb3Ig
YXNrIGEgcXVlc3Rpb24/XG5bIF0gSXMgaXQgY2xlYXIgd2hhdCBpcyBuZWNlc3NhcnksIGFuZCB3aGF0IGlzIG9ubHkgYSBzdWdnZXN0aW9uPy
J9
""").decode("utf-8"))


# ---------- helpers ----------
def git(folder, *words, **extra):
    done = subprocess.run(["git", *words], cwd=str(folder), capture_output=True, encoding="utf-8", errors="replace",
                          env={**os.environ, "GIT_PAGER": "cat", "GIT_EDITOR": "true", **extra})
    return done.stdout.strip()


def person(name, day=None):
    who = {}
    for role in ("AUTHOR", "COMMITTER"):
        who[f"GIT_{role}_NAME"] = name
        who[f"GIT_{role}_EMAIL"] = f"{name.split()[0].lower()}@devarkmarket.example"
        if day:
            who[f"GIT_{role}_DATE"] = f"2026-03-{day:02}T10:00:00"
    return who


def commit(folder, message, who):
    git(folder, "add", "-A")
    git(folder, "-c", "commit.gpgsign=false", "commit", "-m", message, **who)


def write(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as file:
        file.write(text.strip() + "\n")


def empty_folder(folder):
    """Delete what is inside. The folder stays, because a terminal can be open in it."""
    def unlock(function, path, _):
        os.chmod(path, stat.S_IWRITE)
        function(path)
    folder.mkdir(parents=True, exist_ok=True)
    try:
        _empty(folder, unlock)
    except PermissionError as error:
        sys.exit(f"A file of work/{folder.name} is in use. Close it in VS Code, and try again\n{error}")


def _empty(folder, unlock):
    for item in folder.iterdir():
        if item.is_dir() and not item.is_symlink():
            if sys.version_info >= (3, 12):
                shutil.rmtree(item, onexc=unlock)
            else:
                shutil.rmtree(item, onerror=unlock)
        else:
            os.chmod(item, stat.S_IWRITE)
            item.unlink()


def has_repo(folder):
    return (folder / ".git").is_dir()


def commits(folder, *more):
    return git(folder, "log", "--format=%H", *more).split() if has_repo(folder) else []


def protect(folder, again):
    """Do not destroy the work of the student without asking."""
    if has_repo(folder) and not again:
        sys.exit(f"The folder work/{folder.name} already has your work.\nTo delete it and start from zero, add --again to the command")


# ---------- results ----------
def load_results():
    return json.loads(RESULTS.read_text(encoding="utf-8")) if RESULTS.exists() else {}


def record(exercise, correct, total):
    results = load_results()
    old = results.get(exercise, {"first": correct, "best": 0, "tries": 0})
    results[exercise] = {"first": old["first"], "best": max(old["best"], correct), "tries": old["tries"] + 1, "total": total}
    WORK.mkdir(exist_ok=True)
    RESULTS.write_text(json.dumps(results), encoding="utf-8")
    print(f"\n{exercise} {NAMES[exercise]}: {correct} of {total}", "- Well done!" if correct == total else "- Read the explanations and try again")


def check_that(exercise, tests):
    correct = 0
    for passed, help_text in tests:
        if passed:
            correct += 1
        else:
            print("WRONG", help_text)
    record(exercise, correct, len(tests))


def check_words(exercise):
    """Questions with one word: my-answers/answers.txt"""
    parser = configparser.ConfigParser(interpolation=None)
    try:
        parser.read(ANSWERS / "answers.txt", encoding="utf-8-sig")
    except configparser.Error as error:
        sys.exit(f"I cannot read my-answers/answers.txt. Each line must be like:  a = commit\n{error}")
    given = dict(parser[exercise]) if parser.has_section(exercise) else {}
    given = {k: v.strip().strip("\"'").lower() for k, v in given.items()}
    missing = [q for q in KEY[exercise] if not given.get(q)]
    if missing:
        sys.exit(f"Open my-answers/answers.txt, and answer {exercise}. Missing: {', '.join(missing)}. Did you save the file?")
    correct = 0
    for question, (right, why) in KEY[exercise].items():
        if given[question] == right.lower():
            correct += 1
            print("OK   ", question)
        else:
            print("WRONG", f"{question}\n      {why}")
    record(exercise, correct, len(KEY[exercise]))


def check_text(exercise, minimum):
    """Written answers: my-answers/00.08.txt"""
    path = ANSWERS / f"{exercise}.txt"
    text = path.read_text(encoding="utf-8-sig") if path.exists() else ""
    words = len(text.split("-----", 1)[-1].split())
    if words < minimum:
        sys.exit(f"Write your answer in my-answers/{exercise}.txt first: {words} words, minimum {minimum}. Did you save the file?")
    print(KEY[exercise])
    record(exercise, 1, 1)


# ---------- lesson 00 ----------
def new_project(folder, history):
    empty_folder(folder)
    git(folder, "init", "-b", "main")
    for day, (author, message, files) in enumerate(history, 1):
        for name, text in files.items():
            write(folder / name, text)
        commit(folder, message, person(author, day))


def start_0002(again):
    protect(SHOP, again)
    empty_folder(SHOP)
    write(SHOP / "extract.py", "import csv\n\ndef read_sales(path):\n    with open(path) as file:\n        return list(csv.DictReader(file))")
    write(SHOP / "transform.py", "def total(quantity, unit_price):\n    return round(quantity * unit_price, 2)")
    print("Ready. The folder is work/shop, with two files. Git does not know them yet")


def start_0003(again):
    if not has_repo(SHOP):
        sys.exit("Do 00.02 first")
    write(SHOP / ".env", "DATABASE_PASSWORD=Sardinha2026")
    write(SHOP / "data" / "customers.csv", "name,phone\nAna Silva,912000001")
    write(SHOP / "data" / "sales.csv", "sale_id,total\n1,29.80")
    write(SHOP / "__pycache__" / "extract.cpython-312.pyc", "python makes this file alone")
    if not (SHOP / "README.md").exists():
        write(SHOP / "README.md", "# Shop pipeline\nReads the sales, and calculates the totals.")
    print("Ready. There are new files in work/shop. Look at git status")


def start_0004(again):
    code = "VAT = {vat}\n\ndef clean(sales):\n    return {clean}\n\ndef total(quantity, unit_price):\n    return {total}"
    simple, customer = "sales", "[s for s in sales if s['customer_id']]"
    plain, rounded = "quantity * unit_price * (1 + VAT)", "round(quantity * unit_price * (1 + VAT), 2)"
    new_project(OLD, [
        ("rui", "Read the sales file", {"extract.py": "import csv\n\ndef read_sales(path):\n    return list(csv.DictReader(open(path)))"}),
        ("rui", "Calculate the total of each sale with VAT", {"transform.py": code.format(vat="0.23", clean=simple, total=plain)}),
        ("ana", "Explain the project in the README", {"README.md": "# Sales\nDaily sales of the shpos."}),
        ("eva", "Remove the sales without a customer", {"transform.py": code.format(vat="0.23", clean=customer, total=plain)}),
        ("luis", "small fixes", {"README.md": "# Sales\nDaily sales of the shops.", "transform.py": code.format(vat="0.32", clean=customer, total=plain)}),
        ("ana", "Add the shop of Lagos", {"config.py": "SHOPS = ['Beja', 'Faro', 'Lagos']"}),
        ("rui", "Write the daily totals to a CSV file", {"load.py": "def write_totals(rows, path):\n    ..."}),
        ("eva", "Round the total to two decimals", {"transform.py": code.format(vat="0.32", clean=customer, total=rounded)})])
    print("Ready. The project is in work/old_project. Investigate with git, and do not change anything")


def event_0005():
    if not has_repo(SHOP) or not git(SHOP, "branch", "--list", "feature/returns"):
        sys.exit("Do step 1 first: create the branch feature/returns, and commit returns.py")
    if "load.py" in git(SHOP, "ls-tree", "--name-only", "main").split():
        sys.exit("The colleague already did the work. Continue with step 2")
    if git(SHOP, "status", "--short"):
        sys.exit("You have changes without a commit. Look at git status, and commit them first")
    git(SHOP, "switch", "main")
    write(SHOP / "load.py", "def write_totals(rows, path):\n    ...")
    commit(SHOP, "Write the totals to a file", person("Rui Costa"))
    print("A colleague made a commit in main. You are now in the branch main.\nLook at the folder: where is returns.py?")


def start_0007(again):
    protect(REPAIR, again)
    new_project(REPAIR, [
        ("rui", "Calculate the total of each sale", {"transform.py": "def total(quantity, unit_price):\n    return round(quantity * unit_price, 2)"}),
        ("eva", "Add the discount for Lagos", {"discount.py": "def discount(total, city):\n    return total - 100 if city == 'Lagos' else total"}),
        ("ana", "Add the list of shops", {"config.py": "SHOPS = ['Beja', 'Faro', 'Lagos']"})])
    (REPAIR / "transform.py").write_text("", encoding="utf-8")
    print("Ready. The project with two problems is in work/repair")


def check_0002():
    every = commits(SHOP)
    messages = git(SHOP, "log", "--format=%s").splitlines() if every else []
    single = all(len(git(SHOP, "show", "--format=", "--name-only", c).split()) == 1 for c in every[-2:])
    check_that("00.02", [
        (has_repo(SHOP), "There is no repository in work/shop. Run git init INSIDE this folder"),
        (len(every) >= 2, f"You need two commits. Found: {len(every)}"),
        (len(every) >= 2 and single, "Each of the two commits should have only one file. Add one, commit, and then the other"),
        (len(messages) >= 2 and all(len(m.split()) >= 3 for m in messages), "Write messages with 3 words or more, that say what the commit does"),
        (has_repo(SHOP) and git(SHOP, "status", "--short", "--", "extract.py", "transform.py") == "", "There are changes that are not in a commit. Look at git status")])


def check_0003():
    tracked = git(SHOP, "ls-files").splitlines() if has_repo(SHOP) else []

    def ignored(name):
        return has_repo(SHOP) and git(SHOP, "check-ignore", name) == name
    check_that("00.03", [
        (ignored(".env"), "The file .env has a password. It must be in .gitignore"),
        (ignored("data/customers.csv") and ignored("data/sales.csv"), "The folder data/ has personal data. Ignore the complete folder"),
        (ignored("__pycache__/extract.cpython-312.pyc"), "__pycache__/ is created by Python in each computer. Nobody needs it in the history"),
        ("README.md" in tracked and ".gitignore" in tracked, "README.md and .gitignore must be in a commit. Is the name exactly .gitignore, and not .gitignore.txt?"),
        ("README.md" in tracked and ".env" not in tracked and not any(f.startswith("data/") for f in tracked),
         "A file that should stay out is in the repository. .gitignore does not remove it: use git rm --cached FILE, and commit")])


def check_0005():
    in_main = git(SHOP, "ls-tree", "--name-only", "main").split() if has_repo(SHOP) else []
    merges = commits(SHOP, "--merges", "main") if "load.py" in in_main else []
    check_that("00.05", [
        ("returns.py" in in_main, "returns.py is not in main. Did you commit it in the branch, and then merge?"),
        ("load.py" in in_main, "The work of the colleague is not in main. Run: python lab.py event 00.05"),
        (len(merges) == 1, "There should be one merge commit: the two lines of work join there"),
        (len(merges) == 1 and not git(SHOP, "branch", "--list", "feature/returns"), "Delete the branch at the end, with git branch -d"),
        ("returns.py" in in_main and git(SHOP, "branch", "--show-current") == "main", "Finish in the branch main")])


def check_0007():
    if not has_repo(REPAIR):
        sys.exit("Run first: python lab.py start 00.07")
    subjects = git(REPAIR, "log", "--format=%s").splitlines()
    text = (REPAIR / "transform.py").read_text(encoding="utf-8") if (REPAIR / "transform.py").exists() else ""
    check_that("00.07", [
        ("return round" in text, "transform.py is still empty. Use git restore transform.py"),
        (not (REPAIR / "discount.py").exists(), "The wrong discount is still there. Use git revert with the hash of the commit"),
        ((REPAIR / "config.py").exists() and len(subjects) >= 4, "The list of shops must stay, and the correction must be a new commit"),
        (len(subjects) >= 4 and "Add the discount for Lagos" in subjects, "The wrong commit must stay in the history. Did you use reset? Start again with --again, and use revert"),
        (git(REPAIR, "status", "--short") == "" and len(subjects) == 4, "At the end you should have 4 commits, and nothing waiting")])


# ---------- lesson 01 ----------
def eva(message, files):
    who = person("Eva Dias")
    git(EVA, "-c", "commit.gpgsign=false", "pull", "--no-rebase", "--no-edit", "origin", "main", **who)
    for name, text in files.items():
        write(EVA / name, text)
    commit(EVA, message, who)
    git(EVA, "push", "origin", "main")


def show(branch, file):
    return git(GITHUB, "show", f"{branch}:{file}")


def in_github(branch=BRANCH):
    return GITHUB.is_dir() and git(GITHUB, "branch", "--list", branch) != ""


def start_0102(again):
    if ME.exists() and any(ME.iterdir()) and not again:
        sys.exit("The folder work/team-shop already has your work.\nTo delete it and start from zero, add --again to the command")
    for folder in (GITHUB, EVA, ME):
        empty_folder(folder)
    try:
        ME.rmdir()
    except OSError:
        print("A terminal is open in work/team-shop. The folder stays there, and it is empty")
    git(WORK, "init", "--bare", "-b", "main", "github.git")
    git(WORK, "clone", str(GITHUB), str(EVA))
    git(EVA, "switch", "-c", "main")
    for name, text in {"README.md": "# Shop pipeline", "config.py": "SHOPS = ['Beja', 'Faro']",
                       "discount.py": "def discount(total):\n    return total * 0.95 if total > 100 else total"}.items():
        write(EVA / name, text)
    commit(EVA, "Start the project", person("Eva Dias"))
    git(EVA, "push", "-u", "origin", "main")
    print("Ready. The folder work/github.git plays the role of GitHub" if in_github("main") else "Something failed. Send the message above to your trainer")


def event_0103():
    if not in_github():
        sys.exit("Do 01.02 first")
    if "load.py" in git(GITHUB, "ls-tree", "--name-only", "main").split():
        sys.exit("Eva already did it. Continue with the exercise")
    eva("Write the totals to a file", {"load.py": "def write_totals(rows, path):\n    ..."})
    print("Eva finished her task, and it is already in main, in GitHub")


def event_0104():
    if not in_github() or "0.90" not in show(BRANCH, "discount.py"):
        sys.exit("First change the discount to 0.90 in your branch, commit it, and push")
    if "200" in show("main", "discount.py"):
        sys.exit("Eva already did it. Continue with step 2")
    eva("Give the discount only above 200 euros", {"discount.py": "def discount(total):\n    return total * 0.95 if total > 200 else total"})
    print("Carla, from finance, asked Eva for a change in the same file. It is already in main, in GitHub")


def check_0102():
    there = in_github()
    check_that("01.02", [
        (has_repo(ME), "There is no clone in work/team-shop. Inside work, run: git clone github.git team-shop"),
        (there, "The branch feature/lagos is not in GitHub. Did you do git push -u origin feature/lagos ?"),
        (there and "Lagos" in show(BRANCH, "config.py"), "The branch is there, but without your change. Did you save the file, and commit, before the push?"),
        (there and "Lagos" not in show("main", "config.py"), "Your change is in main. In a team, you do not write directly in main. Start again with --again")])


def check_0103():
    there = in_github()
    files = git(GITHUB, "ls-tree", "--name-only", BRANCH).split() if there else []
    mine = git(ME, "ls-tree", "--name-only", "main").split() if has_repo(ME) else []
    check_that("01.03", [
        ("load.py" in mine, "Your main does not have the work of Eva. Go to main, and do git pull"),
        ("load.py" in files, "Your branch in GitHub does not have the work of Eva. Merge main into it, and push"),
        ("load.py" in files and "Lagos" in show(BRANCH, "config.py"), "Your own change must still be there"),
        ("load.py" in files and "Lagos" not in show("main", "config.py"), "The change of Lagos should not be in main yet. You merged in the wrong direction. Start again with --again")])


def check_0104():
    text = show(BRANCH, "discount.py") if in_github() else ""
    space = {}
    try:
        exec(text, space)
        values = [round(space["discount"](n), 2) for n in (100, 150, 200, 300)]
    except Exception as error:
        values = f"the file has an error: {type(error).__name__}"
    joined = bool(text) and git(GITHUB, "merge-base", "main", BRANCH) == git(GITHUB, "rev-parse", "main")
    happened = "200" in (show("main", "discount.py") if in_github("main") else "")
    check_that("01.04", [
        (happened, "Eva did not make her change yet. Run: python lab.py event 01.04"),
        (bool(text) and not any(m in text for m in ("<<<<", "====", ">>>>")), "The marks of the conflict are still in the file"),
        (isinstance(values, list) and values[3] == 270, f"An order of 300 euros should pay 270: this is the 10% of Helena. Found: {values}"),
        (isinstance(values, list) and values[:3] == [100, 150, 200], f"Until 200 euros, there is no discount: this is the rule of Carla. Found: {values}"),
        (joined and happened and "0.90" in text or joined and happened and "0.9 " in text, "Your branch in GitHub does not have all of main. Finish the merge with a commit, and push")])


def ask_github(path):
    request = urllib.request.Request(f"https://api.github.com/repos/{path}", headers={"User-Agent": "devark-git-lab"})
    try:
        with urllib.request.urlopen(request, timeout=20) as answer:
            return json.loads(answer.read().decode("utf-8"))
    except urllib.error.HTTPError as error:
        if error.code == 404:
            return None
        if error.code in (403, 429):
            sys.exit("GitHub received too many requests from your network. Try again in one hour")
        raise
    except urllib.error.URLError as error:
        sys.exit(f"I cannot reach GitHub: {error.reason}")


def check_0107(words):
    if len(words) != 2 or "/" not in words[0]:
        sys.exit("Write the repository and your user name, for example:\npython lab.py check 01.07 devark-academy/shop-pipeline ana-silva")
    place, user = words[0].strip("/"), words[1].lower()
    if ask_github(place) is None:
        sys.exit(f"I cannot find {place}. Is the name correct? Is the repository public?")
    pulls = [p for p in ask_github(f"{place}/pulls?state=closed&per_page=100") if p["merged_at"] and p["user"]["login"].lower() == user]
    best = max(pulls, key=lambda p: len((p["body"] or "").split()), default=None)
    others = 0
    if best:
        for kind in (f"issues/{best['number']}/comments", f"pulls/{best['number']}/reviews", f"pulls/{best['number']}/comments"):
            others += sum(c["user"]["login"].lower() != user for c in ask_github(f"{place}/{kind}") if c.get("user"))
    branches = [b["name"] for b in ask_github(f"{place}/branches?per_page=100")]
    check_that("01.07", [
        (best is not None, f"No pull request of {user} entered main yet"),
        (best is not None and len((best["body"] or "").split()) >= 20, "The description needs 20 words or more: what changes, why, and how to check it"),
        (others > 0, "A colleague must leave a comment or a review"),
        (best is not None and best["head"]["ref"] not in branches, "Delete the branch after the merge")])


# ---------- commands ----------
def setup():
    """Is the computer ready?"""
    def ask(*words):
        try:
            return subprocess.run(words, capture_output=True, encoding="utf-8", errors="replace").stdout.strip()
        except OSError:
            return ""
    version, name, mail = ask("git", "--version"), ask("git", "config", "--global", "user.name"), ask("git", "config", "--global", "user.email")
    numbers = [int(n) for n in version.replace("git version ", "").split(".")[:2] if n.isdigit()]
    tests = [
        (sys.version_info >= (3, 9), f"Python {sys.version.split()[0]}", "Install Python 3.9 or newer"),
        (numbers >= [2, 28], version or "git", "Install Git from git-scm.com, close VS Code, and open it again"),
        (bool(name), f"Your name: {name}", 'git config --global user.name "Your Name"'),
        (bool(mail), f"Your email: {mail}", 'git config --global user.email "you@example.com"')]
    for passed, good, bad in tests:
        print("OK     " + good if passed else "MISSING " + bad)
    print("\nYour computer is ready" if all(t[0] for t in tests) else "\nCorrect what is missing, and run it again")


def report(name):
    results = load_results()
    print(f"GIT LAB | {name}")
    for exercise, title in NAMES.items():
        label = f"  {exercise} {title:26}"
        r = results.get(exercise)
        print(f"{label} first try {r['first']}/{r['total']}   best {r['best']}/{r['total']}   tries {r['tries']}" if r else f"{label} NOT DONE")
    for lesson in ("00", "01"):
        mine = [e for e in NAMES if e.startswith(lesson)]
        done = sum(e in results and results[e]["best"] == results[e]["total"] for e in mine)
        print(f"  Lesson {lesson}: {done} of {len(mine)} complete")


START = {"00.02": start_0002, "00.03": start_0003, "00.04": start_0004, "00.07": start_0007, "01.02": start_0102}
EVENT = {"00.05": event_0005, "01.03": event_0103, "01.04": event_0104}
CHECK = {"00.02": check_0002, "00.03": check_0003, "00.05": check_0005, "00.07": check_0007,
         "01.02": check_0102, "01.03": check_0103, "01.04": check_0104}
TEXT = {"00.08": 50, "01.06": 50}


def main():
    words = sys.argv[1:]
    again = "--again" in words
    words = [w for w in words if w != "--again"]
    command, exercise, rest = (words + [None, None])[0], (words + [None, None])[1], words[2:]
    if not shutil.which("git"):
        sys.exit("Git is not installed, or VS Code does not see it. Install it from git-scm.com, close VS Code, and open it again")
    WORK.mkdir(exist_ok=True)
    if command == "setup":
        setup()
    elif command == "report" and exercise:
        report(" ".join(words[1:]))
    elif command == "start" and exercise in START:
        START[exercise](again)
    elif command == "event" and exercise in EVENT:
        EVENT[exercise]()
    elif command == "check" and exercise == "01.07":
        check_0107(rest)
    elif command == "check" and exercise in TEXT:
        check_text(exercise, TEXT[exercise])
    elif command == "check" and exercise in CHECK:
        CHECK[exercise]()
    elif command == "check" and exercise in KEY:
        check_words(exercise)
    elif command == "start" and exercise in NAMES:
        print(f"{exercise} does not need preparation. Read the exercise, and start")
    else:
        print(__doc__)


if __name__ == "__main__":
    for stream in (sys.stdout, sys.stderr):
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="replace")
    main()
