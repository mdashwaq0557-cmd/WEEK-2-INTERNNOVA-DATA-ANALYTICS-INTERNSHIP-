import pandas as pd
import numpy as np
df = pd.read_csv("student_performance.csv")
print("========== DATASET ==========")
print(df)
print("\n========== FIRST 5 ROWS ==========")
print(df.head())
print("\n========== DATASET SHAPE ==========")
print(df.shape)
print("\n========== COLUMN NAMES ==========")
print(df.columns)
print("\n========== DATA TYPES ==========")
print(df.dtypes)
print("\n========== DATASET INFORMATION ==========")
df.info()
print("\n========== STATISTICAL SUMMARY ==========")
print(df.describe())
print("\n========== MISSING VALUES ==========")
print(df.isnull().sum())
df["Marks"] = df["Marks"].fillna(df["Marks"].mean())
df["Attendance"] = df["Attendance"].fillna(
    df["Attendance"].mean()
)
print("\n========== STUDENT NAME & MARKS ==========")
print(df[["Name", "Marks"]])
print("\n========== STUDENTS WITH MARKS > 85 ==========")
high_performers = df[df["Marks"] > 85]
print(high_performers)
print("\n========== STUDENTS WITH ATTENDANCE > 90 ==========")
good_attendance = df[df["Attendance"] > 90]
print(good_attendance)
print("\n========== HIGH MARKS + HIGH ATTENDANCE ==========")
top_students = df[
    (df["Marks"] > 85) &
    (df["Attendance"] > 90)
]
print(top_students)
print("\n========== MARKS ASCENDING ==========")
print(
    df.sort_values(
        "Marks"
    )
)
print("\n========== MARKS DESCENDING ==========")
print(
    df.sort_values(
        "Marks",
        ascending=False
    )
)
print("\n========== DEPARTMENT-WISE AVERAGE MARKS ==========")

department_average = df.groupby(
    "Department"
)["Marks"].mean()

print(department_average)
print("\n========== DEPARTMENT-WISE MAXIMUM MARKS ==========")
department_max = df.groupby(
    "Department"
)["Marks"].max()
print(department_max)
print("\n========== DEPARTMENT-WISE STUDENT COUNT ==========")
department_count = df.groupby(
    "Department"
)["Student_ID"].count()
print(department_count)
print("\n========== PIVOT TABLE ==========")
pivot_table = pd.pivot_table(
    df,
    values="Marks",
    index="Department",
    columns="Gender",
    aggfunc="mean"
)
print(pivot_table)
marks_array = np.array(df["Marks"])

print("\n========== NUMPY ANALYSIS ==========")

print("Mean Marks:",
      np.mean(marks_array))

print("Median Marks:",
      np.median(marks_array))

print("Minimum Marks:",
      np.min(marks_array))

print("Maximum Marks:",
      np.max(marks_array))

print("Standard Deviation:",
      np.std(marks_array))

print("Total Marks:",
      np.sum(marks_array))

df["Result"] = np.where(
    df["Marks"] >= 40,
    "Pass",
    "Fail"
)
print("\n========== RESULT ==========")
print(df[["Name", "Marks", "Result"]])

df.to_csv(
    "cleaned_student_performance.csv",
    index=False
)

print("\nCleaned dataset exported successfully!")