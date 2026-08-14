import pandas as pd
df = pd.read_csv("students.csv")
df["Result"] = df["Marks"].apply(
    lambda x: "Pass" if x >= 40 else "Fail"
)
df.to_csv(
    "processed_students.csv",
    index=False
)
print("Processed data exported successfully!")
new_df = pd.read_csv("processed_students.csv")
print("\nExported Data:")
print(new_df)