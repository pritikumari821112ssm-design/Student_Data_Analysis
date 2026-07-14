import pandas as pd

print("========== STUDENT DATA ANALYSIS ==========\n")

# Read CSV File
df = pd.read_csv("students.csv")

print("Complete Student Data:")
print(df)

# Total Students
print("\nTotal Students:")
print(len(df))

# Average Marks
print("\nAverage Marks:")
print(df["Marks"].mean())

# Highest Marks
print("\nHighest Marks:")
print(df["Marks"].max())

# Lowest Marks
print("\nLowest Marks:")
print(df["Marks"].min())

# Top 3 Students
print("\nTop 3 Students:")
top_students = df.sort_values(by="Marks", ascending=False).head(3)
print(top_students)

# Students with Marks above 80
print("\nStudents with Marks > 80:")
print(df[df["Marks"] > 80])

# Pass Students
print("\nPass Students:")
print(df[df["Marks"] >= 40])

# Course Wise Average
print("\nCourse Wise Average Marks:")
print(df.groupby("Course")["Marks"].mean())

# Sorted Data
print("\nStudents Sorted by Marks:")
print(df.sort_values(by="Marks", ascending=False))

print("\n========== PROJECT COMPLETED ==========")