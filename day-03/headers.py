# day-03/headers.py
# Reads HTTP headers from the local practice app and identifies missing protections.

import sys
sys.path.insert(0, "practice-app")
from app import app

GOOD = [
    "Content-Security-Policy",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Strict-Transport-Security",
    "Referrer-Policy"
]

r = app.test_client().get("/")

print("Status:", r.status)

for k, v in r.headers.items():
    print(f"  {k}: {v}")

missing = [h for h in GOOD if h not in r.headers]

print("\nMissing security headers:", len(missing))

for h in missing:
    print("  -", h)
