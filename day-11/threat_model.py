# day-11/threat_model.py
# Lists every entry point of the practice app and writes a threat model table to project/THREATS.md

import sys
import pathlib

sys.path.insert(0, "practice-app")
from app import app

risk = {
    "/": "missing headers, debug mode; error messages may reveal internal details",
    "/admin": "anyone can open it; unauthorized users may modify sensitive data",
    "/comments": "stored XSS in comments; users may post spam or harmful links",
    "/login": "SQL injection, guessing passwords; no rate limit may allow repeated attempts",
    "/search": "XSS in search text; search terms may expose private information in URLs"
}

rows = []

for rule in sorted(app.url_map.iter_rules(), key=lambda r: r.rule):
    if rule.endpoint == "static":
        continue

    methods = ",".join(sorted(m for m in rule.methods if m in ("GET", "POST")))
    rows.append(f"| {rule.rule} | {methods} | {risk.get(rule.rule, '')} |")

pathlib.Path("project").mkdir(exist_ok=True)

pathlib.Path("project/THREATS.md").write_text(
    "# Threat model\n\n"
    "| Entry point | Methods | Main risk |\n"
    "|---|---|---|\n"
    + "\n".join(rows) + "\n"
)

print("\n".join(rows))
print("\nEntry points:", len(rows), "| saved project/THREATS.md")
