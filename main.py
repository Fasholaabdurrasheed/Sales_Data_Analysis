import pandas as pd
import matplotlib.pyplot as plt
from data_cleaning import clean_data
from sales_analysis import analyze_sales
from data_visualization import plot_sales


# Load and clean data
df = clean_data('sales_data.csv')


# Perform analysis
analyze_sales(df)

# Generate visualizations
plot_sales(df)

# Line graph 
plt.figure(figsize=(8,5))
plt.plot(df['Sales Amount'], df['Month'], marker = 'o', linestyle = '-', color = 'blue')
plt.title("line graph")
plt.show()
