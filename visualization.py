import pandas as pd
import matplotlib.pyplot as plt

print("========== DATA VISUALIZATION ==========\n")

# Read CSV File
df = pd.read_csv("students.csv")

# 1. Marks Distribution Chart
plt.figure(figsize=(8, 5))
plt.bar(df["Name"], df["Marks"])
plt.xlabel("Student Name")
plt.ylabel("Marks")
plt.title("Student Marks Analysis")
plt.xticks(rotation=45)
plt.show()


# 2. Course Wise Average Marks
course_avg = df.groupby("Course")["Marks"].mean()

plt.figure(figsize=(7, 5))
plt.bar(course_avg.index, course_avg.values)
plt.xlabel("Course")
plt.ylabel("Average Marks")
plt.title("Course Wise Average Marks")
plt.show()


# 3. Top 3 Students Chart
top_students = df.sort_values(by="Marks", ascending=False).head(3)

plt.figure(figsize=(7, 5))
plt.bar(top_students["Name"], top_students["Marks"])
plt.xlabel("Student Name")
plt.ylabel("Marks")
plt.title("Top 3 Students Performance")
plt.show()


print("========== VISUALIZATION COMPLETED ==========")