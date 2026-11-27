"""Pandas: working with structured/tabular data.
Use case: cleaning and analysing datasets.
Install: pip install pandas
"""
import pandas as pd

data = {"Name": ["Asha", "Ravi", "Meera"], "Score": [85, 92, 78]}
df = pd.DataFrame(data)
print(df)
print("\nAverage score:", df["Score"].mean())
