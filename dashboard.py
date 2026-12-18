
import streamlit as st
import pandas as pd
import numpy as np
import seaborn as sns
import matplotlib.pyplot as plt

st.set_page_config(
    page_title="Student Performance Analysis",
    page_icon="📊",
    layout="wide"
)

st.title("Student Performance - Missing Value Analysis")
st.markdown("### Data Cleaning and Visualization Dashboard")

# Create Dataset
data = {
    "Student_ID": [101, 102, 103, 104, 105, 106, 107, 108],
    "Name": ["Rahul", "Amit", "Priya", "Sneha", "Rohan", "Anita", "Karan", "Neha"],
    "Maths": [85, 90, np.nan, 78, 88, np.nan, 92, 80],
    "Science": [80, np.nan, 85, 75, np.nan, 90, 95, 82],
    "English": [78, 85, 90, np.nan, 88, 92, np.nan, 80],
    "Attendance": [95, 88, 92, np.nan, 85, 90, 98, np.nan]
}

df = pd.DataFrame(data)

# Dashboard Metrics
total_students = len(df)
total_missing = int(df.isnull().sum().sum())
total_columns = len(df.columns)

col1, col2, col3 = st.columns(3)

col1.metric("Total Students", total_students)
col2.metric("Missing Values", total_missing)
col3.metric("Total Columns", total_columns)

# Original Dataset
st.header("1. Original Student Dataset")
st.dataframe(df)

# Missing Value Report
st.header("2. Missing Value Report")

missing_report = pd.DataFrame({
    "Column": df.columns,
    "Missing Count": df.isnull().sum().values,
    "Missing Percentage": (
        df.isnull().sum().values / len(df) * 100
    ).round(2)
})

st.dataframe(missing_report)

# Missing Value Bar Chart
st.header("3. Missing Value Distribution")

fig, ax = plt.subplots(figsize=(9, 4))

df.isnull().sum().plot(
    kind="bar",
    ax=ax
)

ax.set_xlabel("Columns")
ax.set_ylabel("Missing Values")
ax.set_title("Missing Values by Column")

st.pyplot(fig)
plt.close(fig)

# Missing Value Heatmap
st.header("4. Missing Value Heatmap")

fig, ax = plt.subplots(figsize=(9, 4))

sns.heatmap(
    df.isnull(),
    cmap="viridis",
    cbar=False,
    ax=ax
)

ax.set_title("Missing Value Distribution")

st.pyplot(fig)
plt.close(fig)

# Clean Dataset
st.header("5. Data Cleaning")

cleaned_df = df.copy()

numeric_columns = [
    "Maths", "Science", "English", "Attendance"
]

for column in numeric_columns:
    cleaned_df[column] = cleaned_df[column].fillna(
        cleaned_df[column].mean()
    )

st.dataframe(cleaned_df.round(2))

# Download Cleaned Dataset
st.header("6. Download Cleaned Dataset")

csv = cleaned_df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download CSV",
    data=csv,
    file_name="cleaned_student_performance.csv",
    mime="text/csv"
)

st.success("Student Performance Analysis Completed!")

