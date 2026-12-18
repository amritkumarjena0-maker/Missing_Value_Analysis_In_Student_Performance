
import pandas as pd

# Student Performance Dataset
data = {
    "Student_ID": [101, 102, 103, 104, 105, 106, 107, 108],
    "Name": ["Rahul", "Amit", "Priya", "Sneha", "Rohan", "Anita", "Karan", "Neha"],
    "Maths": [85, 90, 75, 78, 88, 92, 95, 80],
    "Science": [80, 85, 85, 75, 82, 90, 95, 82],
    "English": [78, 85, 90, 80, 88, 92, 86, 80]
}

df = pd.DataFrame(data)

# Calculate Average Marks
df["Average_Marks"] = df[
    ["Maths", "Science", "English"]
].mean(axis=1)

# Classify Student Performance
def classify_performance(average):
    if average >= 90:
        return "Excellent"
    elif average >= 80:
        return "Very Good"
    elif average >= 70:
        return "Good"
    elif average >= 60:
        return "Average"
    else:
        return "Needs Improvement"

df["Performance"] = df["Average_Marks"].apply(
    classify_performance
)

# Display Results
print("\nSTUDENT PERFORMANCE CLASSIFICATION")
print("=" * 55)

print(df[[
    "Student_ID",
    "Name",
    "Average_Marks",
    "Performance"
]].round(2).to_string(index=False))

# Performance Category Count
print("\nPerformance Category Summary:")
print(df["Performance"].value_counts())

# Save Classification Results
df.to_csv("student_performance_classification.csv", index=False)

print("\nClassification completed successfully!")
print("Results saved successfully!")
