import pandas as pd

n = int(input().strip())
records = []

for _ in range(n):
    name, marks, attendance = input().strip().split()
    records.append({
        "Name": name,
        "Marks": float(marks),
        "Attendance": float(attendance)
    })

df = pd.DataFrame(records)
eligible_df = df[(df["Marks"] >= 60) & (df["Attendance"] >= 75)]
sorted_df = eligible_df.sort_values(
    by=["Marks", "Name"],
    ascending=[False, True]
).reset_index(drop=True)

print("Eligible Students:")
if sorted_df.empty:
    print("None")
else:
    print(sorted_df.to_string(index=False))

print(f"\nTotal Eligible Count: {len(sorted_df)}")
