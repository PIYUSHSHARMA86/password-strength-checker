import re

def check_password(pw):
    issues = []

    # length
    if len(pw) < 8:
        issues.append("Too short (min 8)")
    if len(pw) > 128:
        issues.append("Too long (max 128)")

    # basics
    if not re.search(r"[A-Z]", pw):
        issues.append("Need an uppercase letter")
    if not re.search(r"[a-z]", pw):
        issues.append("Need a lowercase letter")
    if not re.search(r"\d", pw):
        issues.append("Need a number")
    if not re.search(r"[!@#$%^&*()_+\-=\[\]{};:'\",.<>?/\\|`~]", pw):
        issues.append("Add a symbol")

    # avoid common patterns
    common = ["password", "123456", "qwerty", "letmein", "admin"]
    if any(c in pw.lower() for c in common):
        issues.append("Avoid common words or sequences")

    ok = len(issues) == 0
    return ok, issues


pw = input("Enter password to check: ")
ok, issues = check_password(pw)

if ok:
    print("Password is strong.")
else:
    print("Password needs improvement:")
    for i in issues:
        print("-", i)
