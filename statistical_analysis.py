
import pandas as pd
import numpy as np

# Create Student Performance Dataset
data = {
    "Student_ID": [101, 102, 103, 104, 105, 106, 107, 108],
    "Maths": [85, 90, 75, 78, 88, 92, 95, 80],
    "Science": [80, 85, 85, 75, 82, 90, 95, 82],
    "English": [78, 85, 90, 80, 88, 92, 86, 80],
    "Attendance": [95, 88, 92, 85, 85, 90, 98, 87]
}

df = pd.DataFrame(data)

# Statistical Summary
print("\nSTUDENT PERFORMANCE STATISTICAL ANALYSIS")
print("=" * 50)

print("\nDescriptive Statistics:")
print(df.describe().round(2))

# Subject-wise Average
print("\nSubject-wise Average:")
print(df[["Maths", "Science", "English"]].mean().round(2))

# Subject-wise Maximum Marks
print("\nMaximum Marks:")
print(df[["Maths", "Science", "English"]].max())

# Subject-wise Minimum Marks
print("\nMinimum Marks:")
print(df[["Maths", "Science", "English"]].min())

# Calculate Overall Average
df["Overall_Average"] = df[
    ["Maths", "Science", "English"]
].mean(axis=1)

print("\nStudent Overall Performance:")
print(df[["Student_ID", "Overall_Average"]].round(2))

# Correlation Analysis
print("\nCorrelation Analysis:")
print(df[["Maths", "Science", "English", "Attendance"]].corr().round(2))

# Save Statistical Report
df.to_csv("statistical_analysis_result.csv", index=False)

print("\nStatistical analysis completed successfully!")
print("Report saved as statistical_analysis_result.csv")
