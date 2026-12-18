
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Create Student Performance Dataset
data = {
    "Maths": [85, 90, None, 78, 88, None, 94, 80],
    "Science": [80, None, 89, 75, None, 90, 83, 82],
    "English": [78, 85, 90, None, 88, 92, None, 80],
    "Attendance": [95, 88, 92, None, 79, 90, 98, None]
}

df = pd.DataFrame(data)

# Missing Value Count
missing_values = df.isnull().sum()

# Visualization 1: Missing Value Count
plt.figure(figsize=(9, 5))
missing_values.plot(kind="bar")
plt.title("Missing Values in Student Performance")
plt.xlabel("Subjects")
plt.ylabel("Missing Value Count")
plt.xticks(rotation=0)
plt.tight_layout()
plt.savefig("missing_value_count.png")
plt.show()

# Visualization 2: Missing Value Heatmap
plt.figure(figsize=(9, 5))
sns.heatmap(df.isnull(), cmap="viridis", cbar=False)
plt.title("Missing Value Heatmap")
plt.xlabel("Student Records")
plt.ylabel("Subjects")
plt.tight_layout()
plt.savefig("missing_value_heatmap.png")
plt.show()

print("Missing value visualizations generated successfully!")