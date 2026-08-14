import pandas as pd
students = pd.read_csv("students_1.csv")
marks = pd.read_csv("marks_1.csv")
merged = pd.merge(
    students,
    marks,
    on="Student_ID"
)
print("Merged DataFrame:")
print(merged)
df1 = pd.DataFrame({
    "Name": ["Aisha", "John"],
    "Marks": [95, 88]
})
df2 = pd.DataFrame({
    "Name": ["David", "Neha"],
    "Marks": [72, 89]
})
concatenated = pd.concat([df1, df2], ignore_index=True)
print("\nConcatenated DataFrame:")
print(concatenated)
grouped = merged.groupby("Department")["Marks"].mean()
print("\nAverage Marks by Department:")
print(grouped)
grouped_summary = merged.groupby("Department")["Marks"].agg(
    ["sum", "mean", "count", "min", "max"]
)
print("\nGroupBy Summary:")
print(grouped_summary)
pivot = pd.pivot_table(
    merged,
    values="Marks",
    index="Department",
    aggfunc="mean"
)
print("\nPivot Table:")
print(pivot)