import subprocess
import sys
import pathlib
import datetime

def run(folder):
    out = subprocess.run(
        [sys.executable, "day-12/find_issues.py", folder],
        capture_output=True,
        text=True
    ).stdout
    return {
        line[7:]: line.startswith("FOUND")
        for line in out.splitlines()
        if line.startswith(("FOUND", "fixed"))
    }

before = run("practice-app")
after = run("practice-app-fixed")

risk = {
    "SQL injection on /login": "High",
    "XSS on /search": "Medium",
    "Stored XSS on /comments": "High",
    "/admin opens without login": "High",
    "Debug on or secret in code": "Medium",
    "Security headers missing": "Low",
    "Plain-text passwords in the database": "High"
}

lines = [
    "# Security report: Campus Shop",
    f"Date: {datetime.date.today()}",
    "",
    "## Summary for a manager",
    f"We found {sum(before.values())} weak spots and fixed "
    f"{sum(1 for k in before if before[k] and not after[k])}. "
    "Customers' passwords and the admin panel are now protected.",
    "",
    "## Detail for a developer",
    "| Issue | Risk | Before | After |",
    "|---|---|---|---|"
]

for k in before:
    lines.append(
        f"| {k} | {risk.get(k, '')} | "
        f"{'found' if before[k] else 'ok'} | "
        f"{'still open' if after[k] else 'fixed'} |"
    )

lines += [
    "",
    "## Explanation of each security fix",
    "",
    "1. **SQL Injection:** Parameterised SQL queries prevent attackers from changing database queries through login input.",
    "2. **Reflected XSS:** HTML escaping prevents search input from being interpreted as executable browser code.",
    "3. **Stored XSS:** Escaping comments prevents harmful scripts from executing when other users view them.",
    "4. **Unprotected Admin Page:** Session-based access checks prevent unauthorised users from opening the admin page.",
    "5. **Debug Mode and Secret:** Debug mode is disabled by default, and the application secret is no longer hardcoded.",
    "6. **Missing Security Headers:** Security headers add browser-side protections against common web attacks.",
    "7. **Plain-text Passwords:** Password hashing protects stored passwords instead of saving them in readable form."
]

pathlib.Path("project").mkdir(exist_ok=True)
pathlib.Path("project/REPORT.md").write_text("\\n".join(lines) + "\\n")

print("\n".join(lines))
