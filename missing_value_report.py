
import pandas as pd

# Load Student Dataset
df = pd.read_csv("cleaned_student_performance.csv")

# Generate Missing Value Report
report = pd.DataFrame({
    "Column_Name": df.columns,
    "Missing_Count": df.isnull().sum().values,
    "Missing_Percentage": (
        df.isnull().sum().values / len(df)
    ) * 100,
    "Data_Type": df.dtypes.astype(str).values
})

# Display Report
print("\nSTUDENT PERFORMANCE MISSING VALUE REPORT")
print("=" * 55)
print(report.to_string(index=False))

# Save Report
report.to_csv("missing_value_report.csv", index=False)

print("\nReport saved as missing_value_report.csv")
