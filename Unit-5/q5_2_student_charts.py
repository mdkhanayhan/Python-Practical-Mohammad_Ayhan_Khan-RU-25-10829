# Name: Mohammad Ayhan Khan
# Roll Number: RU-25-10829
# Unit: 5 - Data Manipulation & Visualization using Pandas & Matplotlib
# Question: 5.2 - Multi-Chart Student Performance Report

import os

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd

BASE = os.path.dirname(os.path.abspath(__file__))
subjects = ["Maths", "Physics", "Chemistry", "English", "Computer"]

# ---- Dataset: 24 students x 5 subjects ----
rng = np.random.default_rng(7)
df = pd.DataFrame(rng.integers(35, 100, size=(24, 5)), columns=subjects)
df.insert(0, "Student", [f"Student_{i:02d}" for i in range(1, 25)])
df["Total"] = df[subjects].sum(axis=1)
df["Percentage"] = df["Total"] / (len(subjects) * 100) * 100


def grade(p):
    if p >= 90:
        return "A"
    if p >= 75:
        return "B"
    if p >= 60:
        return "C"
    if p >= 40:
        return "D"
    return "F"


df["Grade"] = df["Percentage"].apply(grade)
df.to_csv(os.path.join(BASE, "student_marks.csv"), index=False)

avg = df[subjects].mean()
print("Subject averages:\n", avg.round(2), "\n")
print(df[["Student", "Total", "Percentage", "Grade"]].head(), "\n")

# ---- (a) Bar chart ----
colors = ["#3498db", "#e67e22", "#2ecc71", "#9b59b6", "#e74c3c"]
fig, ax = plt.subplots(figsize=(8, 5))
for sub, color in zip(subjects, colors):
    bar = ax.bar(sub, avg[sub], color=color, label=sub, edgecolor="black")
    ax.bar_label(bar, fmt="%.1f", padding=3)
ax.set_title("Average Marks per Subject", fontsize=14, fontweight="bold")
ax.set_xlabel("Subject")
ax.set_ylabel("Average Marks")
ax.set_ylim(0, 100)
ax.grid(axis="y", linestyle="--", alpha=0.6)
ax.legend(title="Subjects")
fig.tight_layout()
fig.savefig(os.path.join(BASE, "subject_average_bar.png"), dpi=300)
plt.close(fig)

# ---- (b) Pie chart ----
counts = df["Grade"].value_counts().reindex(["A", "B", "C", "D", "F"], fill_value=0)
counts = counts[counts > 0]
explode = [0.12 if g == counts.idxmax() else 0 for g in counts.index]  # explode top slice
fig, ax = plt.subplots(figsize=(7, 7))
ax.pie(counts, labels=counts.index, autopct="%1.1f%%", explode=explode, shadow=True,
       startangle=90, colors=["#2ecc71", "#3498db", "#f1c40f", "#e67e22", "#e74c3c"][:len(counts)])
ax.set_title("Grade Distribution", fontsize=14, fontweight="bold")
ax.legend(counts.index, title="Grade", loc="lower right")
fig.tight_layout()
fig.savefig(os.path.join(BASE, "grade_distribution_pie.png"), dpi=300)
plt.close(fig)

# ---- (c) Histogram ----
fig, ax = plt.subplots(figsize=(8, 5))
ax.hist(df["Percentage"], bins=8, color="#1abc9c", edgecolor="black", label="Students")
ax.axvline(df["Percentage"].mean(), color="red", linestyle="--", label=f"Mean = {df['Percentage'].mean():.1f}%")
ax.set_title("Distribution of Overall Percentages", fontsize=14, fontweight="bold")
ax.set_xlabel("Percentage")
ax.set_ylabel("Number of Students")
ax.grid(linestyle="--", alpha=0.6)
ax.legend()
fig.tight_layout()
fig.savefig(os.path.join(BASE, "percentage_histogram.png"), dpi=300)
plt.close(fig)

print("Saved: subject_average_bar.png, grade_distribution_pie.png, percentage_histogram.png, student_marks.csv")
