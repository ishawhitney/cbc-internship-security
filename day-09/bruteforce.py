# day-09/bruteforce.py
import re
from collections import Counter

LIMIT = 5
log = open("data/auth.log").read()

fails = Counter(re.findall(r"Failed password for (?:invalid user )?\S+ from (\S+)", log))
ok = Counter(re.findall(r"Accepted password for \S+ from (\S+)", log))

print("Log lines:", len(log.splitlines()), "| failed logins:", sum(fails.values()), "| good logins:", sum(ok.values()))
print(f"{'IP':16}{'failed':>7}{'good':>6}")

for ip, n in fails.most_common():
    flag = "  <-- ALERT: possible brute force" if n >= LIMIT and n > ok.get(ip, 0) else ""
    print(f"{ip:16}{n:>7}{ok.get(ip, 0):>6}{flag}")
