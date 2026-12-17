# Name: Mohammad Ayhan Khan
# Roll Number: RU-25-10829
# Unit: 4 - File Handling & Introduction to NumPy
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

import os
import random
import re
from collections import Counter
from datetime import datetime, timedelta

BASE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(BASE, "server.log")
REPORT = os.path.join(BASE, "report.txt")
AUDIT = os.path.join(BASE, "audit.txt")

# ---- 1. Generate sample log file (write mode 'w') ----
random.seed(42)
messages = {
    "INFO": ["User login successful", "Request served in 120ms", "Cache refreshed successfully",
             "Scheduled backup completed", "Health check passed"],
    "WARNING": ["Disk usage above 80 percent", "Slow database query detected", "Memory usage is high"],
    "ERROR": ["Database connection failed", "Timeout while calling payment service",
              "Unhandled exception in request handler"],
}
start = datetime(2026, 12, 1, 8, 0, 0)
with open(LOG, "w") as f:
    for i in range(24):
        ts = start + timedelta(minutes=7 * i)
        level = random.choices(["INFO", "WARNING", "ERROR"], weights=[6, 3, 2])[0]
        f.write(f"{ts:%Y-%m-%d %H:%M:%S} {level} {random.choice(messages[level])}\n")

# ---- 2. Parse the log (read mode 'r') ----
with open(LOG, "r") as f:
    lines = f.readlines()

total_lines = len(lines)
total_words = sum(len(line.split()) for line in lines)
total_chars = sum(len(line) for line in lines)
levels = Counter(line.split()[2] for line in lines)

text = "".join(lines).lower()
ignore = {"info", "warning", "error"}
words = [w for w in re.findall(r"[a-z]+", text) if w not in ignore]
top5 = Counter(words).most_common(5)

# ---- 3. Write report (write mode 'w') ----
with open(REPORT, "w") as rep:
    rep.write("=" * 40 + "\n")
    rep.write("        SERVER LOG ANALYSIS REPORT\n")
    rep.write("=" * 40 + "\n")
    rep.write(f"Total lines      : {total_lines}\n")
    rep.write(f"Total words      : {total_words}\n")
    rep.write(f"Total characters : {total_chars}\n\n")
    rep.write("Severity counts:\n")
    for lvl in ("INFO", "WARNING", "ERROR"):
        rep.write(f"  {lvl:<8}: {levels.get(lvl, 0)}\n")
    rep.write("\nTop 5 most frequent words:\n")
    for rank, (word, count) in enumerate(top5, start=1):
        rep.write(f"  {rank}. {word:<12} {count}\n")

# ---- 4. Append audit entry (append mode 'a') ----
with open(AUDIT, "a") as aud:
    aud.write(f"{datetime.now():%Y-%m-%d %H:%M:%S} - log analysis executed ({total_lines} lines processed)\n")

print(open(REPORT).read())
print("Files created: server.log, report.txt, audit.txt (appended)")
