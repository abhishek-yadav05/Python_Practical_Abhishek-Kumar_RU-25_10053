# Name: Abhishek Kumar
# Roll Number: RU-25-10053
# Unit: 4 - File Handling & Introduction to NumPy
# Question: 4.2 - Structured Data ETL Pipeline (CSV -> JSON, XML, HTML)

import os
import csv
import json
import xml.etree.ElementTree as ET
from collections import defaultdict
from html import escape

BASE = os.path.dirname(os.path.abspath(__file__))
CSV_FILE = os.path.join(BASE, "students.csv")

SAMPLE = [
    (1, "Aarav", "CSE", 88, "Pass"),
    (2, "Diya", "ECE", 92, "Pass"),
    (3, "Kabir", "CSE", 45, "Fail"),
    (4, "Meera", "ME", 76, "Pass"),
    (5, "Rohan", "ECE", 67, "Pass"),
    (6, "Sana", "ME", 38, "Fail"),
    (7, "Tara", "CSE", 81, "Pass"),
    (8, "Vivaan", "ECE", 59, "Pass"),
    (9, "Isha", "CSE", 95, "Pass"),
    (10, "Neel", "ME", 72, "Pass"),
    (11, "Zoya", "ECE", 84, "Pass"),
    (12, "Arjun", "ME", 55, "Pass"),
]
THRESHOLD = 60


def create_csv():
    with open(CSV_FILE, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ID", "Name", "Branch", "Score", "Status"])
        w.writerows(SAMPLE)


def read_csv():
    with open(CSV_FILE, newline="") as f:
        rows = list(csv.DictReader(f))
    for r in rows:
        r["ID"] = int(r["ID"])
        r["Score"] = float(r["Score"])
    return rows


def summarize(rows):
    scores = [r["Score"] for r in rows]
    groups = defaultdict(list)
    for r in rows:
        groups[r["Branch"]].append(r["Score"])
    return {
        "mean": round(sum(scores) / len(scores), 2),
        "min": min(scores),
        "max": max(scores),
        "count": len(scores),
        "per_branch": {b: {"count": len(v), "mean": round(sum(v) / len(v), 2)}
                       for b, v in sorted(groups.items())},
    }


def export_json(rows, summary):
    with open(os.path.join(BASE, "output.json"), "w") as f:
        json.dump({"summary": summary, "students": rows}, f, indent=4)


def export_xml(rows):
    root = ET.Element("students")
    for r in rows:
        s = ET.SubElement(root, "student", id=str(r["ID"]))
        for key in ("Name", "Branch", "Score", "Status"):
            ET.SubElement(s, key.lower()).text = str(r[key])
    ET.indent(ET.ElementTree(root), space="    ")
    ET.ElementTree(root).write(os.path.join(BASE, "output.xml"), encoding="utf-8", xml_declaration=True)


def export_html(rows, summary):
    head = ["ID", "Name", "Branch", "Score", "Status"]
    html = ["<!DOCTYPE html><html><head><meta charset='utf-8'><title>Student Report</title><style>",
            "body{font-family:Arial,sans-serif;margin:30px}",
            "table{border-collapse:collapse;width:70%}",
            "th{background:#2c5282;color:#fff;padding:8px}",
            "td{border:1px solid #ccc;padding:8px;text-align:center}",
            "tr:nth-child(even){background:#edf2f7}",
            "</style></head><body><h2>Students scoring >= %d</h2>" % THRESHOLD,
            "<p>Overall mean: %s | Min: %s | Max: %s | Count: %s</p>" %
            (summary["mean"], summary["min"], summary["max"], summary["count"]),
            "<table><tr>" + "".join(f"<th>{h}</th>" for h in head) + "</tr>"]
    for r in rows:
        html.append("<tr>" + "".join(f"<td>{escape(str(r[h]))}</td>" for h in head) + "</tr>")
    html.append("</table></body></html>")
    with open(os.path.join(BASE, "output.html"), "w") as f:
        f.write("\n".join(html))


def main():
    create_csv()
    rows = read_csv()
    summary = summarize(rows)
    print("Summary statistics")
    print(json.dumps(summary, indent=2))
    filtered = [r for r in rows if r["Score"] >= THRESHOLD]
    print(f"\n{len(filtered)} of {len(rows)} records have Score >= {THRESHOLD}")
    export_json(filtered, summary)
    export_xml(filtered)
    export_html(filtered, summary)
    print("Exported: output.json, output.xml, output.html")


if __name__ == "__main__":
    main()
