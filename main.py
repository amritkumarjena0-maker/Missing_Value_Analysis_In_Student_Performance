
import subprocess
import sys

# Project Modules
modules = [
    "missing_value_analysis.py",
    "missing_value_report.py",
    "missing_value_visualization.py",
    "statistical_analysis.py",
    "student_performance_classification.py"
]

print("=" * 60)
print("STUDENT PERFORMANCE - MISSING VALUE ANALYSIS")
print("=" * 60)

# Execute All Modules
for module in modules:
    print(f"\nRunning: {module}")
    try:
        subprocess.run(
            [sys.executable, module],
            check=True
        )
        print(f"{module} completed successfully.")

    except subprocess.CalledProcessError:
        print(f"Error while executing {module}.")
        sys.exit(1)

print("\n" + "=" * 60)
print("PROJECT EXECUTION COMPLETED SUCCESSFULLY!")
print("=" * 60)
