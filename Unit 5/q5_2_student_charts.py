# Name: Abhishek Kumar
# Roll Number: RU-25-10053
# Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.2 - Multi-Chart Student Performance Report

import numpy as np
import pandas as pd
import matplotlib
matplotlib.use("Agg")                  # save to file without needing a display
import matplotlib.pyplot as plt

rng = np.random.default_rng(7)
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]
n = 25
ability = rng.normal(66, 17, size=(n, 1))              # each student's overall level
scores = np.clip(ability + rng.normal(0, 7, size=(n, 5)), 15, 100).round().astype(int)
df = pd.DataFrame(scores, columns=subjects)
df.insert(0, "Student", [f"Student_{i:02d}" for i in range(1, n + 1)])

df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100


def grade(p):
    if p >= 85: return "A"
    if p >= 70: return "B"
    if p >= 55: return "C"
    if p >= 40: return "D"
    return "F"


df["Grade"] = df["Percentage"].apply(grade)
df.to_csv("student_scores.csv", index=False)

averages = df[subjects].mean()
grade_counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"]).fillna(0).astype(int)
grade_counts = grade_counts[grade_counts > 0]          # pie chart skips empty grades
print(df.head(), "\n")
print("Subject averages:\n", averages.round(2), "\n")
print("Grade distribution:\n", grade_counts)

# (a) Bar chart
colors = ["#4c78a8", "#f58518", "#54a24b", "#e45756", "#72b7b2"]
fig, ax = plt.subplots(figsize=(8, 5))
bars = ax.bar(averages.index, averages.values, color=colors, label="Average marks")
for b in bars:
    ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.8, f"{b.get_height():.1f}",
            ha="center", fontweight="bold")
ax.set_title("Average Marks per Subject")
ax.set_xlabel("Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig("bar_chart.png", dpi=300)
plt.close(fig)

# (b) Pie chart with exploded top slice
explode = [0.1 if v == grade_counts.max() else 0 for v in grade_counts]
fig, ax = plt.subplots(figsize=(6, 6))
wedges, *_ = ax.pie(grade_counts, labels=grade_counts.index, autopct="%1.1f%%",
                    explode=explode, startangle=90, shadow=True)
ax.set_title("Grade Distribution")
ax.legend(wedges, grade_counts.index, title="Grade", loc="lower right")
fig.tight_layout()
fig.savefig("pie_chart.png", dpi=300)
plt.close(fig)

# (c) Histogram
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#4c78a8", edgecolor="black", label="Students")
ax.set_title("Distribution of Overall Percentages")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(True, linestyle="--", alpha=0.5)
ax.legend()
fig.tight_layout()
fig.savefig("histogram.png", dpi=300)
plt.close(fig)

print("\nSaved: bar_chart.png, pie_chart.png, histogram.png")
