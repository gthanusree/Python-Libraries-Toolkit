"""Matplotlib: creating charts and plots.
Use case: visualising trends and comparisons.
Install: pip install matplotlib
"""
import matplotlib.pyplot as plt

months = ["Jan", "Feb", "Mar", "Apr"]
visitors = [120, 150, 135, 190]
plt.plot(months, visitors, marker="o")
plt.title("Monthly Website Visitors")
plt.xlabel("Month")
plt.ylabel("Visitors")
plt.tight_layout()
plt.savefig("monthly_visitors.png")
print("Chart saved as monthly_visitors.png")
