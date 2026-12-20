# Name: Abhishek Kumar
# Roll Number: RU-25-10053
# Unit: 4 - File Handling & Introduction to NumPy
# Question: 4.1 - Multi-File Log Analyzer & Report Generator

import os
import re
import random
from collections import Counter
from datetime import datetime, timedelta

BASE = os.path.dirname(os.path.abspath(__file__))
LOG = os.path.join(BASE, "server.log")
REPORT = os.path.join(BASE, "report.txt")
AUDIT = os.path.join(BASE, "audit.txt")

MESSAGES = {
    "INFO": ["User login successful", "Request served from cache", "Backup completed successfully",
             "Service started on port 8080", "Health check passed"],
    "WARNING": ["Disk usage above 80 percent", "Slow database response detected",
                "Memory usage is high", "Retrying failed connection"],
    "ERROR": ["Database connection failed", "Request timeout occurred",
              "Null pointer exception in module auth", "Payment gateway unreachable"],
}


def generate_log(path, lines=25):
    random.seed(42)
    start = datetime(2026, 12, 19, 8, 0, 0)
    with open(path, "w") as f:                       # write mode
        for i in range(lines):
            level = random.choices(["INFO", "WARNING", "ERROR"], weights=[6, 3, 2])[0]
            stamp = (start + timedelta(minutes=7 * i)).strftime("%Y-%m-%d %H:%M:%S")
            f.write(f"{stamp} {level} {random.choice(MESSAGES[level])}\n")


def analyze(path):
    with open(path, "r") as f:                       # read mode
        text = f.read()
    lines = text.splitlines()
    levels = Counter()
    for line in lines:
        m = re.search(r"\b(INFO|WARNING|ERROR)\b", line)
        if m:
            levels[m.group(1)] += 1
    words = re.findall(r"[A-Za-z]+", text.lower())
    skip = {"info", "warning", "error"}
    word_counts = Counter(w for w in words if w not in skip)
    return {
        "lines": len(lines),
        "words": len(text.split()),
        "chars": len(text),
        "levels": levels,
        "top_words": word_counts.most_common(5),
    }


def write_report(stats, path):
    with open(path, "w") as f:
        f.write("=" * 40 + "\n")
        f.write("       SERVER LOG ANALYSIS REPORT\n")
        f.write("=" * 40 + "\n")
        f.write(f"Total lines      : {stats['lines']}\n")
        f.write(f"Total words      : {stats['words']}\n")
        f.write(f"Total characters : {stats['chars']}\n\n")
        f.write("Severity counts:\n")
        for level in ("INFO", "WARNING", "ERROR"):
            f.write(f"  {level:<8}: {stats['levels'][level]}\n")
        f.write("\nTop 5 most frequent words:\n")
        for rank, (word, count) in enumerate(stats["top_words"], start=1):
            f.write(f"  {rank}. {word:<12} {count}\n")


def append_audit(path):
    with open(path, "a") as f:                       # append mode
        f.write(f"Report generated at {datetime.now():%Y-%m-%d %H:%M:%S}\n")


def main():
    generate_log(LOG)
    stats = analyze(LOG)
    write_report(stats, REPORT)
    append_audit(AUDIT)
    with open(REPORT) as f:
        print(f.read())
    print("Files written: server.log, report.txt, audit.txt")


if __name__ == "__main__":
    main()