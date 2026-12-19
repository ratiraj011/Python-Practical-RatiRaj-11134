# NAME : RATI RAJ
# ERP ID : RU-25-11134
# UNIT : 05
# QUESTION NO : 5.2

import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# STEP 1: Create student dataset

np.random.seed(42)

subjects = [
    "Mathematics", "Physics", "Chemistry",
    "English", "Computer"
]

students = [f"Student_{i:02d}" for i in range(1, 26)]

marks = np.random.randint(35, 100, size=(25, 5))

df = pd.DataFrame(marks, columns=subjects)
df.insert(0, "Student", students)

print("STUDENT DATASET:")
print(df)


# STEP 2: Calculate total scores and percentages

df["Total_Score"] = df[subjects].sum(axis=1)

df["Percentage"] = (
    df["Total_Score"] / (len(subjects) * 100)
) * 100


# STEP 3: Assign grades

def assign_grade(percentage):
    if percentage >= 90:
        return "A"
    elif percentage >= 75:
        return "B"
    elif percentage >= 60:
        return "C"
    elif percentage >= 40:
        return "D"
    else:
        return "F"


df["Grade"] = df["Percentage"].apply(assign_grade)

print("\nFINAL STUDENT RESULT:")
print(df)


# STEP 4: Calculate subject averages

subject_averages = df[subjects].mean()

print("\nSUBJECT AVERAGES:")
print(subject_averages)


# STEP 5: Calculate grade distribution

grade_order = ["A", "B", "C", "D", "F"]

grade_counts = (
    df["Grade"]
    .value_counts()
    .reindex(grade_order, fill_value=0)
)

grade_percentages = (grade_counts / len(df)) * 100

print("\nGRADE DISTRIBUTION:")
print(grade_counts)

print("\nGRADE PERCENTAGES:")
print(grade_percentages)


# ------------------------------------------------
# CHART A: GROUPED/COLORED BAR CHART
# ------------------------------------------------

plt.figure(figsize=(10, 6))

bars = plt.bar(
    subject_averages.index,
    subject_averages.values,
    color=["blue", "orange", "green", "purple", "red"],
    edgecolor="black",
    label="Average Marks"
)

plt.title("Average Marks per Subject")
plt.xlabel("Subjects")
plt.ylabel("Average Marks")
plt.ylim(0, 110)

plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()

# Add value labels
for bar in bars:
    height = bar.get_height()

    plt.text(
        bar.get_x() + bar.get_width() / 2,
        height + 1,
        f"{height:.2f}",
        ha="center",
        fontweight="bold"
    )

plt.tight_layout()

plt.savefig(
    "subject_average_bar_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# ------------------------------------------------
# CHART B: PIE CHART
# ------------------------------------------------

# Remove zero-count grades from the pie chart
nonzero_grades = grade_counts[grade_counts > 0]

# Explode the largest slice
explode = [
    0.12 if count == nonzero_grades.max() else 0
    for count in nonzero_grades.values
]

plt.figure(figsize=(8, 7))

wedges, texts, autotexts = plt.pie(
    nonzero_grades.values,
    labels=nonzero_grades.index,
    autopct="%1.1f%%",
    startangle=90,
    explode=explode,
    shadow=True,
    wedgeprops={"edgecolor": "white"}
)

plt.title("Student Grade Distribution")

plt.legend(
    wedges,
    [
        f"Grade {grade}: {count} students"
        for grade, count in zip(
            nonzero_grades.index,
            nonzero_grades.values
        )
    ],
    title="Grades"
)

plt.tight_layout()

plt.savefig(
    "grade_distribution_pie_chart.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# ------------------------------------------------
# CHART C: HISTOGRAM
# ------------------------------------------------

plt.figure(figsize=(10, 6))

plt.hist(
    df["Percentage"],
    bins=8,
    color="skyblue",
    edgecolor="black",
    alpha=0.8,
    label="Students"
)

plt.title("Distribution of Overall Student Percentages")
plt.xlabel("Overall Percentage")
plt.ylabel("Number of Students")

plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.legend()

plt.tight_layout()

plt.savefig(
    "overall_percentage_histogram.png",
    dpi=300,
    bbox_inches="tight"
)

plt.show()
plt.close()


# STEP 6: Save student dataset

df.to_csv("student_performance.csv", index=False)

print("\nAll three charts saved successfully!")
print("Student dataset saved successfully!")