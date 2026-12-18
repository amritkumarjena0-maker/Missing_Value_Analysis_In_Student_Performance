
import pandas as pd
import numpy as np

# Create Student Performance Dataset
data = {
    "Student_ID": [101, 102, 103, 104, 105, 106, 107, 108],
    "Name": ["Rahul", "Amit", "Priya", "Sneha", "Rohan", "Anita", "Karan", "Neha"],
    "Maths": [85, 90, np.nan, 78, 88, np.nan, 92, 80],
    "Science": [80, np.nan, 85, 75, np.nan, 90, 95, 82],
    "English": [78, 85, 90, np.nan, 88, 92, np.nan, 80],
    "Attendance": [95, 88, 92, np.nan, 85, 90, 98, np.nan]
}

df = pd.DataFrame(data)

print("STUDENT PERFORMANCE DATASET")
print(df)

# 1. Check Missing Values
print("\nMISSING VALUE ANALYSIS")
print(df.isnull().sum())

# 2. Calculate Missing Value Percentage
print("\nMISSING VALUE PERCENTAGE")
missing_percentage = (df.isnull().sum() / len(df)) * 100
print(missing_percentage)

# 3. Total Missing Values
total_missing = df.isnull().sum().sum()
print("\nTotal Missing Values:", total_missing)

# 4. Fill Missing Numerical Values with Mean
df["Maths"] = df["Maths"].fillna(df["Maths"].mean())
df["Science"] = df["Science"].fillna(df["Science"].mean())
df["English"] = df["English"].fillna(df["English"].mean())
df["Attendance"] = df["Attendance"].fillna(df["Attendance"].mean())

# 5. Display Cleaned Dataset
print("\nCLEANED STUDENT PERFORMANCE DATASET")
print(df.round(2))

# 6. Verify Missing Values
print("\nMISSING VALUES AFTER CLEANING")
print(df.isnull().sum())

# 7. Save Cleaned Dataset
df.to_csv("cleaned_student_performance.csv", index=False)

print("\nCleaned dataset saved successfully!")
