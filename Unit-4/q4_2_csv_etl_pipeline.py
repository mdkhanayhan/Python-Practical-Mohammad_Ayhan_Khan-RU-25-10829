# Name: Mohammad Ayhan Khan
# Roll Number: RU-25-10829
# Unit: 4 - File Handling & Introduction to NumPy
# Question: 4.2 - Structured Data ETL Pipeline (CSV -> JSON, XML & HTML)

import csv
import html
import json
import os
import xml.etree.ElementTree as ET
from statistics import mean

BASE = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE, "students.csv")
THRESHOLD = 60

# ---- Create the input CSV ----
rows = [
    (1, "Aarav Sharma", "CSE", 78), (2, "Diya Patel", "ECE", 45), (3, "Rohan Gupta", "CSE", 88),
    (4, "Sneha Iyer", "CSE", 92), (5, "Kabir Singh", "ME", 55), (6, "Ananya Das", "ECE", 67),
    (7, "Vivaan Nair", "ME", 73), (8, "Ishita Roy", "ECE", 38), (9, "Arjun Reddy", "CSE", 81),
    (10, "Meera Joshi", "ME", 59), (11, "Dev Malhotra", "ECE", 64), (12, "Tara Bose", "CSE", 90),
]
with open(CSV_FILE, "w", newline="") as f:
    writer = csv.writer(f)
    writer.writerow(["ID", "Name", "Branch", "Score", "Status"])
    for rid, name, branch, score in rows:
        writer.writerow([rid, name, branch, score, "Pass" if score >= 40 else "Fail"])

# ---- Read the CSV ----
with open(CSV_FILE, newline="") as f:
    records = list(csv.DictReader(f))
for r in records:
    r["Score"] = int(r["Score"])

# ---- Summary statistics ----
scores = [r["Score"] for r in records]
print(f"Records: {len(records)} | Mean: {mean(scores):.2f} | Min: {min(scores)} | Max: {max(scores)}")
groups = {}
for r in records:
    groups.setdefault(r["Branch"], []).append(r["Score"])
print("\nPer-branch statistics:")
for branch, vals in sorted(groups.items()):
    print(f"  {branch:<4} count={len(vals)} mean={mean(vals):.2f} min={min(vals)} max={max(vals)}")

# ---- Filter by threshold ----
filtered = [r for r in records if r["Score"] >= THRESHOLD]
print(f"\nRecords with Score >= {THRESHOLD}: {len(filtered)}")

# ---- Export JSON ----
with open(os.path.join(BASE, "students_filtered.json"), "w") as f:
    json.dump(filtered, f, indent=4)

# ---- Export XML ----
root = ET.Element("students", threshold=str(THRESHOLD))
for r in filtered:
    s = ET.SubElement(root, "student", id=r["ID"])
    for key in ("Name", "Branch", "Score", "Status"):
        ET.SubElement(s, key.lower()).text = str(r[key])
ET.indent(root)
ET.ElementTree(root).write(os.path.join(BASE, "students_filtered.xml"), encoding="utf-8", xml_declaration=True)

# ---- Export styled HTML ----
head = "".join(f"<th>{h}</th>" for h in ("ID", "Name", "Branch", "Score", "Status"))
body = "".join(
    "<tr>" + "".join(f"<td>{html.escape(str(r[k]))}</td>" for k in ("ID", "Name", "Branch", "Score", "Status")) + "</tr>\n"
    for r in filtered
)
page = f"""<!DOCTYPE html>
<html>
<head>
<meta charset="utf-8">
<title>Student Report</title>
<style>
  body {{ font-family: Arial, sans-serif; margin: 30px; background: #f4f6f8; }}
  h2 {{ color: #2c3e50; }}
  table {{ border-collapse: collapse; width: 70%; background: white; }}
  th {{ background: #2c3e50; color: white; padding: 10px; text-align: left; }}
  td {{ padding: 8px 10px; border-bottom: 1px solid #ddd; }}
  tr:nth-child(even) {{ background: #f2f2f2; }}
</style>
</head>
<body>
<h2>Students with Score &gt;= {THRESHOLD}</h2>
<table>
<tr>{head}</tr>
{body}</table>
</body>
</html>
"""
with open(os.path.join(BASE, "students_report.html"), "w", encoding="utf-8") as f:
    f.write(page)

print("\nCreated: students.csv, students_filtered.json, students_filtered.xml, students_report.html")
