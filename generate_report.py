import pandas as pd

# Load cleaned dataset
df = pd.read_csv('data/cleaned_sales_data.csv')

# Generate statistical summary
summary = df.describe(include='all')

# Save report
summary.to_csv('reports/data_summary_report.csv')

print("Automated report generated successfully!")